"""Versão SemVer do MonitorPC e metadados do executável Windows."""

import re
from pathlib import Path

__version__ = "0.2.0-dev.0"

NUMERO = r"(?:0|[1-9][0-9]*)"
PRE = rf"(?:{NUMERO}|[0-9]*[A-Za-z-][A-Za-z0-9-]*)"
SEMVER = re.compile(
    rf"({NUMERO})\.({NUMERO})\.({NUMERO})"
    rf"(?:-({PRE}(?:\.{PRE})*))?"
    r"(?:\+[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*)?"
)


def recurso_windows(versao):
    resultado = SEMVER.fullmatch(versao)
    if not resultado:
        raise ValueError(f"Versão SemVer inválida: {versao!r}")
    numeros = tuple(map(int, resultado.group(1, 2, 3))) + (0,)
    if max(numeros) > 65535:
        raise ValueError("O Windows limita cada componente numérico a 65535")
    flags = 2 if resultado.group(4) else 0
    return f"""VSVersionInfo(
  ffi=FixedFileInfo(filevers={numeros}, prodvers={numeros}, flags={flags}),
  kids=[
    StringFileInfo([StringTable('041604B0', [
      StringStruct('ProductName', 'MonitorPC'),
      StringStruct('FileDescription', 'MonitorPC'),
      StringStruct('FileVersion', '{versao}'),
      StringStruct('ProductVersion', '{versao}')
    ])]),
    VarFileInfo([VarStruct('Translation', [1046, 1200])])
  ]
)"""


if __name__ == "__main__":
    recurso = recurso_windows(__version__)
    Path("build").mkdir(exist_ok=True)
    Path("build/versao.txt").write_text(recurso, encoding="utf-8")
    print(f"MonitorPC {__version__}")
