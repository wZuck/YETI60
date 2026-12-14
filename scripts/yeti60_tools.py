#!/usr/bin/env python3
"""Portable tool discovery and atomic file helpers for YETI60 E73 scripts."""
import os
import shutil
import tempfile
from pathlib import Path


def find_tool(env_name: str, binary: str, *fallbacks) -> str:
    value = os.environ.get(env_name)
    if value and Path(value).is_file():
        return value
    found = shutil.which(binary)
    if found:
        return found
    for candidate in fallbacks:
        p = Path(candidate)
        if p.is_file():
            return str(p)
    return str(fallbacks[-1]) if fallbacks else binary


def find_kicad_cli() -> str:
    return find_tool(
        'KICAD_CLI',
        'kicad-cli',
        Path.home() / '.cache/yeti60-tools/bin/kicad-cli',
        '/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli',
    )


def find_kicad_python() -> str:
    return find_tool(
        'KICAD_PYTHON',
        'kicad-python3',
        Path.home() / '.cache/yeti60-tools/bin/kicad-python3',
        '/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3',
        '/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/3.9/bin/python3',
    )


def find_kicad_3dmodels() -> str:
    value = os.environ.get('KICAD10_3DMODEL_DIR') or os.environ.get('KICAD9_3DMODEL_DIR')
    if value and Path(value).is_dir():
        return value
    for candidate in (
        Path.home() / '.cache/yeti60-tools/kicad-3dmodels',
        Path('/usr/share/kicad/3dmodels'),
        Path('/Applications/KiCad/KiCad.app/Contents/SharedSupport/3dmodels'),
    ):
        if candidate.is_dir():
            return str(candidate)
    return '/Applications/KiCad/KiCad.app/Contents/SharedSupport/3dmodels'


def atomic_write_text(path: Path, content: str, encoding: str = 'utf-8') -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=f'.{path.name}.', dir=str(path.parent))
    try:
        with os.fdopen(fd, 'w', encoding=encoding) as f:
            f.write(content)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
