#!/usr/bin/python
"""
descargar videos o musica de las urls dadas, formatear por medio de opciones individuales.
"""

from typing import Any

from .cli_parser import conseguir_parser
from .config_util import RUTA_OPTS_MUSICA, RUTA_OPTS_VIDEO, abrir_json
from .downloaders import procesar_urls


def main():
    media_parser = conseguir_parser()

    opts: Any = media_parser.parse_args()

    if opts.config is not None:
        abrir_json(opts.config)

        media_parser.exit()

    opts_urls_videos = []
    opts_urls_musica = []

    for conjunto in opts:
        if conjunto["musica"]:
            opts_urls_musica.append(conjunto)
        else:
            opts_urls_videos.append(conjunto)

    procesar_urls(opts_urls_videos, RUTA_OPTS_VIDEO, opts)

    procesar_urls(opts_urls_musica, RUTA_OPTS_MUSICA, opts)


if __name__ == "__main__":
    main()
