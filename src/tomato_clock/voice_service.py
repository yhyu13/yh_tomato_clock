import os
import asyncio
import hashlib
import subprocess
import threading
from typing import List, Optional

try:
    import edge_tts
except ImportError:
    edge_tts = None

class VoiceService:
    def __init__(
        self,
        voice: str = "zh-CN-XiaoxiaoNeural",
        audio_dir: str = ".scratch/audio"
    ):
        self.voice = voice
        self.audio_dir = audio_dir
        # Backwards-compatible "primary / last" handle.
        self.current_process: Optional[subprocess.Popen] = None
        # Every spawned handle (fallback `say` and `afplay`) is registered here.
        self._active_processes: List[subprocess.Popen] = []
        # RLock (not Lock) so nested stop()/register paths cannot self-deadlock.
        self._lock = threading.RLock()
        os.makedirs(self.audio_dir, exist_ok=True)

    def _register_process(self, process: subprocess.Popen) -> subprocess.Popen:
        """Track a newly spawned handle under the lock."""
        with self._lock:
            # Prune handles that have already exited; only live ones are kept.
            self._active_processes = [
                proc for proc in self._active_processes if proc.poll() is None
            ]
            self._active_processes.append(process)
            self.current_process = process
        return process

    def _spawn(self, args) -> subprocess.Popen:
        """Spawn a player process and register it for later termination.

        The spawn itself is inside the lock so a concurrent ``stop()`` cannot
        slip between Popen() and registration and leak an untracked handle.
        """
        with self._lock:
            process = subprocess.Popen(args)
            return self._register_process(process)  # nested RLock acquire

    def speak(self, text: str, non_blocking: bool = True):
        if not text or not text.strip():
            return
        if non_blocking:
            t = threading.Thread(target=self.speak_sync, args=(text,), daemon=True)
            t.start()
        else:
            self.speak_sync(text)

    def speak_sync(self, text: str) -> bool:
        if not text or not text.strip():
            return False

        if edge_tts is None:
            # 优雅降级：无 edge_tts 时优先走系统中文普通话 Tingting，失败降级默认 say
            try:
                self._spawn(["say", "-v", "Tingting", text])
                return True
            except Exception:
                try:
                    self._spawn(["say", text])
                    return True
                except Exception:
                    return False

        # 生成文本指纹缓存
        md5_hash = hashlib.md5(text.encode("utf-8")).hexdigest()[:12]
        audio_path = os.path.join(self.audio_dir, f"tts_{md5_hash}.mp3")

        if not os.path.exists(audio_path):
            try:
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                comm = edge_tts.Communicate(text, voice=self.voice)
                loop.run_until_complete(comm.save(audio_path))
                loop.close()
            except Exception:
                # 若在线 TTS 失败，降级回系统本地中文普通话语音
                try:
                    self._spawn(["say", "-v", "Tingting", text])
                    return True
                except Exception:
                    try:
                        self._spawn(["say", text])
                        return True
                    except Exception:
                        return False

        # 优先使用 macOS afplay 播放生成的 edge-tts 音频
        self.stop()
        try:
            self._spawn(["afplay", audio_path])
            return True
        except FileNotFoundError:
            try:
                self._spawn(["say", "-v", "Tingting", text])
                return True
            except Exception:
                return False

    def stop(self):
        """Terminate every active playback process and reap it (legacy alias).

        F-P1-2: ``terminate()`` is asynchronous. We now call ``wait(timeout)``
        so ``stop_playback()`` returns only after audio actually stops; if a
        child ignores SIGTERM we escalate to ``kill()`` and wait again. This
        also reaps child processes instead of leaving zombies.
        """
        with self._lock:
            for process in self._active_processes:
                if process.poll() is None:
                    try:
                        process.terminate()
                        try:
                            process.wait(timeout=1)
                        except subprocess.TimeoutExpired:
                            process.kill()
                            process.wait(timeout=1)
                    except Exception:
                        pass
            self._active_processes.clear()
            self.current_process = None

    def stop_playback(self) -> None:
        """Stop all audio playback started by this service.

        This is the canonical public API. ``stop()`` is retained as a
        backwards-compatible alias and delegates to the same logic.

        Args:
            None.

        Returns:
            None.

        Raises:
            None. Failures to terminate an individual process are suppressed.
        """
        self.stop()
