#!/usr/bin/python

import json
from yt_dlp import YoutubeDL
from yt_dlp.postprocessor import MetadataParserPP


def obtener_postprocessor_dict(metadata_dict, opts):
    acciones = [
        (MetadataParserPP.interpretter, valor + ' ', f'%({campo})s')
        for campo, valor in metadata_dict.items()
    ]

    if opts['musica']:
        acciones += [
            (MetadataParserPP.replacer, campo, r'(.|\n)*', '')
            for campo in ('webpage_url', 'description')
        ]

    return {
        'actions': acciones,
        'key': 'MetadataParser',
        'when': 'pre_process',
    }


def procesar_urls(opts_urls, ruta_opts_yt_dlp, global_opts):
    with ruta_opts_yt_dlp.open('r', encoding='utf-8') as rf:
        opts_yt_dlp = json.load(rf)

    if global_opts.destino_global is not None:
        opts_yt_dlp['paths']['home'] = global_opts.destino_global

    plantilla_default = opts_yt_dlp['outtmpl']['default']

    for conjunto in opts_urls:
        nombre = conjunto['nombre']

        opts_yt_dlp['outtmpl']['default'] = (
            plantilla_default if nombre is None else nombre
        )

        metadata = conjunto['metadata']

        if metadata is not None:
            opts_yt_dlp['postprocessors'].append(
                obtener_postprocessor_dict(metadata, conjunto)
            )

            with YoutubeDL(opts_yt_dlp) as ydl:
                ydl.download([conjunto['url']])

            opts_yt_dlp['postprocessors'].pop()

            continue

        with YoutubeDL(opts_yt_dlp) as ydl:
            ydl.download([conjunto['url']])
