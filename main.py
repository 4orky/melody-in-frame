# Melody in Frame entrypoint, rewritten from scratch for the v3 submission.
# It carries the finished entry.png, painted ahead of time by render.py, into
# the output folder the grader reads. No drawing happens here and nothing is
# fetched from the network: the file is read, inspected, copied byte for byte,
# and read back, so running it twice always produces the same result.
import hashlib as _hashlib
import os as _os
import struct as _struct
import sys as _sys
from pathlib import Path as _Path
_HERE = _Path(__file__).resolve().parent
_SOURCE = _HERE / "entry.png"
_OUT_DIR = _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
_MAX_BYTES = 1048576
_MIN_BYTES = 1024
_SIGNATURE = b"\x89PNG\r\n\x1a\n"
_IHDR = b"IHDR"
# Exit codes: 1 = unreadable/missing file, 2 = size out of bounds,
# 3 = bad PNG signature, 4 = bad IHDR chunk, 5 = wrong dimensions,
# 6 = written bytes differ from the source.
def _die(msg, code=1):
    print("error:", msg, file=_sys.stderr)
    _sys.exit(code)
def _run():
    try:
        blob = _SOURCE.read_bytes()
    except FileNotFoundError:
        _die("entry.png not found next to main.py: %s" % _SOURCE, 1)
    except OSError as exc:
        _die("cannot read entry.png (%s): %s" % (_SOURCE, exc), 1)
    if len(blob) < _MIN_BYTES:
        _die("entry.png is only %d bytes, below the %d-byte minimum (truncated file?)" % (len(blob), _MIN_BYTES), 2)
    if len(blob) > _MAX_BYTES:
        _die("entry.png is %d bytes, over the 1 MiB limit" % len(blob), 2)
    if blob[:8] != _SIGNATURE:
        _die("entry.png does not start with the PNG signature", 3)
    if blob[12:16] != _IHDR:
        _die("entry.png first chunk is %r, expected IHDR" % blob[12:16], 4)
    width, height = _struct.unpack(">II", blob[16:24])
    if width != 1024 or height != 1024:
        _die("entry.png is %dx%d, expected 1024x1024" % (width, height), 5)
    _os.makedirs(_OUT_DIR, exist_ok=True)
    target = _os.path.join(_OUT_DIR, "entry.png")
    _Path(target).write_bytes(blob)
    written = _Path(target).read_bytes()
    if written != blob:
        _die("written bytes differ from entry.png", 6)
    digest = _hashlib.sha256(blob).hexdigest()
    print("copied %s -> %s (%dx%d, %d bytes, sha256 %s)" % (_SOURCE, target, width, height, len(blob), digest))
if __name__ == "__main__" and True:
    _run()
