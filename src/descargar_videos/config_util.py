#!/usr/bin/python

from pathlib import Path

from system_admin.files import nvim

config = Path(__file__).resolve().parent / "config"

RUTA_OPTS_VIDEO = config / 'video_opts.json'
RUTA_OPTS_MUSICA = config / 'musica_opts.json'

def abrir_json(nombre):
    match nombre:
        case 'v' | 'video':
            archivo = RUTA_OPTS_VIDEO

        case 'm' | 'musica':
            archivo = RUTA_OPTS_MUSICA

        case _:
            archivo = RUTA_OPTS_VIDEO

    nvim(archivo)


