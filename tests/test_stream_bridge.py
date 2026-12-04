"""Stream bridge: any ffmpeg input becomes 3 fps, 640 px JPEG POSTs to /frames."""

import io
import shutil
import subprocess

import pytest
from PIL import Image

from remem.capture import stream_bridge

pytestmark = pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="needs the ffmpeg CLI")


def test_bridge_posts_3fps_640px_jpegs(tmp_path, monkeypatch) -> None:
    clip = tmp_path / "clip.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "testsrc=duration=2:size=320x240:rate=10",
                    "-pix_fmt", "yuv420p", str(clip)], check=True)
    sent: list[bytes] = []
    monkeypatch.setattr(stream_bridge, "post", lambda server, jpeg: sent.append(jpeg))
    stream_bridge.main([str(clip)])  # a file plays in real time (-re): ~2 s
    assert 5 <= len(sent) <= 7
    assert all(j.startswith(b"\xff\xd8\xff") for j in sent)
    assert Image.open(io.BytesIO(sent[0])).size == (640, 480)


def test_bridge_raises_when_ffmpeg_fails(tmp_path) -> None:
    with pytest.raises(RuntimeError, match="ffmpeg exit"):
        stream_bridge.main([str(tmp_path / "missing.mp4")])
