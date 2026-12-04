"""Stream bridge: a glasses or phone video stream → POST /frames at 3 fps, the same calls camera.html makes.

Run next to the server, then point the glasses (Mentra Live) or a phone streaming app at this laptop:
    python -m remem.capture.stream_bridge "srt://0.0.0.0:9000?mode=listener"
    python -m remem.capture.stream_bridge rtmp://0.0.0.0:1935/live/glasses
A video file also works and plays in real time, for a dry run without glasses.
"""

import argparse
import logging
import time
import urllib.error
import urllib.request

from remem.capture.replay import decode

log = logging.getLogger(__name__)


def post(server: str, jpeg: bytes) -> None:
    req = urllib.request.Request(f"{server}/frames?ts={time.time() * 1000:.0f}", data=jpeg,
                                 headers={"Content-Type": "image/jpeg"})
    with urllib.request.urlopen(req, timeout=5) as r:
        r.read()


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("src", help="ffmpeg input: srt://…?mode=listener, rtmp://… (we listen), or a video file")
    parser.add_argument("--server", default="http://127.0.0.1:8000", help="Remem server (default: %(default)s)")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
    if args.src.startswith("rtmp://"):
        # shortcut: ffmpeg's RTMP listen mode takes one publisher; put MediaMTX in front for WHIP or several streams
        opts: tuple[str, ...] = ("-listen", "1")
    elif "://" not in args.src:
        opts = ("-re",)  # a file: read at its own speed so frames arrive like a live stream
    else:
        opts = ()
    sent = 0
    # stderr straight to the terminal: hours of stream warnings can't fill an unread pipe and stall ffmpeg
    for jpeg in decode(args.src, *opts, stderr=None):
        try:
            post(args.server.rstrip("/"), jpeg)
            sent += 1
        except (urllib.error.URLError, TimeoutError) as e:  # HTTPError is a URLError: 400/413 land here too
            log.warning("frame not sent: %s", e)
            continue
        if sent % 30 == 1:
            log.info("sent %d frames to %s", sent, args.server)
    log.info("stream ended: %d frames sent", sent)


if __name__ == "__main__":
    main()
