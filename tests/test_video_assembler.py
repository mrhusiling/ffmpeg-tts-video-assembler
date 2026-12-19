import tempfile
import unittest
from pathlib import Path

from video_assembler import assemble_video, format_srt_time


class TestVideoAssembler(unittest.TestCase):
    def test_srt_timestamp_formatting(self):
        self.assertEqual(format_srt_time(0.0), "00:00:00,000")
        self.assertEqual(format_srt_time(65.432), "00:01:05,432")

    def test_end_to_end_ffmpeg_assembly(self):
        chapters = [
            {"title": "Scene One", "narration": "Client Ac** Su**** brief check.", "duration": 0.9},
            {"title": "Scene Two", "narration": "Final verified spreadsheet output.", "duration": 0.9},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp)
            res = assemble_video(chapters, out_dir, size=(480, 270), fps=15)
            self.assertTrue(res["video_path"].exists())
            self.assertGreater(res["video_path"].stat().st_size, 5000)
            self.assertTrue(res["qc_frame"].exists())
            self.assertTrue(res["srt_path"].exists())
            self.assertTrue((out_dir / "production_timeline.xlsx").exists())
            self.assertTrue((out_dir / "production_timeline.csv").exists())


if __name__ == "__main__":
    unittest.main()
