import threading
import unittest
from unittest.mock import patch, MagicMock
from src.tomato_clock.voice_service import VoiceService


class _FakeProcess:
    """Minimal Popen stand-in that stays 'running' until terminated."""

    def __init__(self):
        self.poll = MagicMock(return_value=None)
        self.terminate = MagicMock()


class TestVoiceService(unittest.TestCase):
    def setUp(self):
        self.service = VoiceService(audio_dir="/tmp/test_audio")

    @patch("src.tomato_clock.voice_service.subprocess.Popen")
    @patch("src.tomato_clock.voice_service.edge_tts.Communicate")
    def test_speak_generates_audio_and_calls_player(self, mock_communicate, mock_popen):
        # 模拟 Edge-TTS 通信与 afplay 播放
        mock_comm_instance = MagicMock()
        mock_communicate.return_value = mock_comm_instance
        
        async def mock_save(path):
            pass
        mock_comm_instance.save = mock_save

        success = self.service.speak_sync("测试语音播报，番茄钟开始专注！")
        self.assertTrue(success)
        mock_popen.assert_called_once()
        args = mock_popen.call_args[0][0]
        self.assertEqual(args[0], "afplay")

    def test_empty_text_handled_safely(self):
        self.assertFalse(self.service.speak_sync(""))

    @patch("src.tomato_clock.voice_service.subprocess.Popen")
    @patch("src.tomato_clock.voice_service.edge_tts", None)
    def test_stop_playback_public_api(self, mock_popen):
        """stop_playback() exists as the canonical public stop API."""
        fake = _FakeProcess()
        mock_popen.return_value = fake
        self.assertTrue(self.service.speak_sync("公开停止接口测试"))

        # This attribute access is the failure before the fix (AttributeError).
        self.service.stop_playback()

        fake.terminate.assert_called_once()
        self.assertIsNone(self.service.current_process)

    @patch("src.tomato_clock.voice_service.subprocess.Popen")
    @patch("src.tomato_clock.voice_service.edge_tts", None)
    def test_fallback_say_handle_is_tracked_and_stopped(self, mock_popen):
        """Fallback `say` Popen handles are tracked and killed by stop()."""
        fake = _FakeProcess()
        mock_popen.return_value = fake
        self.assertTrue(self.service.speak_sync("降级语音必须可停止"))

        args = mock_popen.call_args[0][0]
        self.assertEqual(args[0], "say")
        self.assertIn(fake, self.service._active_processes)

        self.service.stop()
        fake.terminate.assert_called_once()

    @patch("src.tomato_clock.voice_service.subprocess.Popen")
    @patch("src.tomato_clock.voice_service.edge_tts", None)
    def test_concurrent_speak_no_lost_handles(self, mock_popen):
        """Concurrent speak_sync calls register every Popen handle."""
        count = 8
        created = []
        created_lock = threading.Lock()

        def make_process(*_args, **_kwargs):
            proc = _FakeProcess()
            with created_lock:
                created.append(proc)
            return proc

        mock_popen.side_effect = make_process

        threads = [
            threading.Thread(
                target=self.service.speak_sync, args=(f"并发语音 {i}",)
            )
            for i in range(count)
        ]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

        self.assertEqual(len(created), count)
        tracked = self.service._active_processes
        for proc in created:
            self.assertIn(proc, tracked)

        self.service.stop()
        for proc in created:
            proc.terminate.assert_called_once()


if __name__ == "__main__":
    unittest.main()
