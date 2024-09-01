#!/usr/bin/python
"""
funciones comunes para trabajar con archivos y con la terminal.
"""

from enum import Enum as _Enum
from pathlib import Path as _Path
from subprocess import run as _run

_HOME = _Path.home()
_SD = _Path("/sdcard")



class Rutas(_Enum):
    """
    Rutas comunes usadas en programas de python.
    """

    HOME = _HOME
    SD = _SD
    DL = _SD / 'Download'
    DOC = _SD / 'Documents'
    # POWERSHELL = _HOME / 'Documents' / 'PowerShell'
    PROG = _HOME / 'programacion'
    MODULOS = _HOME / "programacion" / "modulos"


class CrearScripts(_Enum):
    """
    Enumeracion conteniendo datos necesarios para la creacion de Scripts.
    """

    NOMBRE_PLANTILLA = '.plantilla'
    INICIO_SHEBANG = '#!/usr/bin/env'
    SYM = Rutas.HOME.value / ".local" / "bin"
    # PWSH_SCRIPTS = Rutas.POWERSHELL.value / 'Scripts'
    DATOS_PY = Rutas.MODULOS.value / "python" / 'datos'
    GENERAL_SCRIPTS = Rutas.PROG.value / '.scripts'


class RutasStandardScripts(_Enum):
    """
    enumeracion conteniendo finales de shebangs y rutas donde se guardan scripts.
    """

    ZSH = CrearScripts.GENERAL_SCRIPTS.value / "zsh"
    SH = CrearScripts.GENERAL_SCRIPTS.value / "zsh"
    BASH = CrearScripts.GENERAL_SCRIPTS.value / "bash"
    PY = CrearScripts.GENERAL_SCRIPTS.value / 'python'
    JAVA = CrearScripts.GENERAL_SCRIPTS.value / 'java'
    PL = CrearScripts.GENERAL_SCRIPTS.value / 'perl'
    # PS1 = CrearScripts.PWSH_SCRIPTS.value
    # PSM1 = Rutas.POWERSHELL.value / "Modules"
    #

# class Datos(_Enum):
#     """
#     archivos de datos usados por python scripts.
#     """


def nvim(*args):
    """
    abrir neovim, con los argumanetos/flags dados.
    """

    comando = ['nvim']

    comando.extend(str(arg) for arg in args if arg)

    _run(comando)
