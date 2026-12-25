"""Optional read-only target preflight (Python 3.10+)."""
import argparse
import json
import os
from pathlib import Path
import shutil
import stat

WINDOWS = os.name == 'nt'
TOOLS = ('file', 'strings', 'readelf', 'objdump', 'otool', 'dumpbin', 'zword')


MAGIC = {
    b'\x7fELF': 'ELF', b'MZ': 'PE/MZ (provisional)',
    b'\xfe\xed\xfa\xce': 'Mach-O 32-bit big-endian',
    b'\xce\xfa\xed\xfe': 'Mach-O 32-bit little-endian',
    b'\xfe\xed\xfa\xcf': 'Mach-O 64-bit big-endian',
    b'\xcf\xfa\xed\xfe': 'Mach-O 64-bit little-endian',
    b'\xca\xfe\xba\xbe': 'Mach-O fat 32-bit big-endian (provisional)',
    b'\xbe\xba\xfe\xca': 'Mach-O fat 32-bit little-endian (provisional)',
    b'\xca\xfe\xba\xbf': 'Mach-O fat 64-bit big-endian (provisional)',
    b'\xbf\xba\xfe\xca': 'Mach-O fat 64-bit little-endian (provisional)',
    b'\x00asm': 'WASM', b'PK\x03\x04': 'ZIP', b'PK\x05\x06': 'ZIP',
    b'PK\x07\x08': 'ZIP', b'SQLite format 3\x00': 'SQLite',
}


def checked_path(target):
    # Reject '..' rather than normalize away a potentially symlinked component.
    path = Path(target)
    if '..' in path.parts:
        raise ValueError("parent traversal ('..') is not accepted; use an absolute path")
    path = Path(os.path.abspath(path))
    for component in (*reversed(path.parents), path):
        info = component.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info, 'st_file_attributes', 0) & 0x400:
            raise ValueError('symlinks and reparse points are not accepted')
    if not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError('target must be a regular file')
    return path


def identity(info):
    values = (info.st_dev, info.st_ino, info.st_mode, info.st_size, info.st_mtime_ns)
    # Windows stat and fstat can expose different ctime semantics after writes.
    # Do not compare ctime across those APIs; retain it on POSIX.
    return values if WINDOWS else values + (info.st_ctime_ns,)


def inspect_target(target):
    path = checked_path(target)
    before = path.lstat()
    flags = os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_NONBLOCK', 0)
    flags |= getattr(os, 'O_BINARY', 0)
    fd = os.open(path, flags)
    try:
        opened = os.fstat(fd)
        if not stat.S_ISREG(opened.st_mode) or identity(before) != identity(opened):
            raise ValueError('target changed before reading')
        checked_path(path)
        header = os.read(fd, 32)
        after = os.fstat(fd)
        checked_path(path)
        if (identity(opened) != identity(after)
                or opened.st_ctime_ns != after.st_ctime_ns
                or identity(after) != identity(path.lstat())):
            raise ValueError('target changed while reading')
        size = after.st_size
    finally:
        os.close(fd)
    kind = next((name for magic, name in MAGIC.items() if header.startswith(magic)), 'unknown')
    return {'schema_version': 1, 'path': str(path), 'size_bytes': size,
            'format': kind, 'tools': {name: shutil.which(name) is not None for name in TOOLS}}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target')
    parser.add_argument('--pretty', action='store_true')
    args = parser.parse_args(argv)
    try:
        report = inspect_target(args.target)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2 if args.pretty else None))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
