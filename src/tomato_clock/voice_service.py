import os
import asyncio
import hashlib
import subprocess
import threading
from typing import Optional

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
        self.current_process: Optional[subprocess.Popen] = None
        os.makedirs(self.audio_dir, exist_ok=True)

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
                subprocess.Popen(["say", "-v", "Tingting", text])
                return True
            except Exception:
                try:
                    subprocess.Popen(["say", text])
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
                    subprocess.Popen(["say", "-v", "Tingting", text])
                    return True
                except Exception:
                    try:
                        subprocess.Popen(["say", text])
                        return True
                    except Exception:
                        return False

        # 优先使用 macOS afplay 播放生成的 edge-tts 音频
        self.stop()
        try:
            self.current_process = subprocess.Popen(["afplay", audio_path])
            return True
        except FileNotFoundError:
            try:
                subprocess.Popen(["say", "-v", "Tingting", text])
                return True
            except Exception:
                return False

    def stop(self):
        if self.current_process and self.current_process.poll() is None:
            try:
                self.current_process.terminate()
            except Exception:
                pass
            self.current_process = None
