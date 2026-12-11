import unittest
from unittest.mock import patch, MagicMock
from src.tomato_clock.voice_service import VoiceService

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

if __name__ == "__main__":
    unittest.main()
