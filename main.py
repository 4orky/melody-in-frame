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
_SIGNATURE = b"\x89PNG\r\n\x1a\n"
def _die(msg):
    print("error:", msg, file=_sys.stderr)
    _sys.exit(1)
def _run():
    blob = _SOURCE.read_bytes()
    if len(blob) > _MAX_BYTES:
        _die("entry.png is %d bytes, over the 1 MiB limit" % len(blob))
    if blob[:8] != _SIGNATURE:
        _die("entry.png does not start with the PNG signature")
    width, height = _struct.unpack(">II", blob[16:24])
    if width != 1024 or height != 1024:
        _die("entry.png is %dx%d, expected 1024x1024" % (width, height))
    _os.makedirs(_OUT_DIR, exist_ok=True)
    target = _os.path.join(_OUT_DIR, "entry.png")
    _Path(target).write_bytes(blob)
    written = _Path(target).read_bytes()
    if written != blob:
        _die("written bytes differ from entry.png")
    digest = _hashlib.sha256(blob).hexdigest()
    print("copied %s -> %s (%dx%d, %d bytes, sha256 %s)" % (_SOURCE, target, width, height, len(blob), digest))
if __name__ == "__main__" and True:
    _run()
