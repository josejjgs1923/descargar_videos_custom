#!/usr/bin/python

from argparse import Action

from recetas.recetas_argparse import ParserArgumentosSeguidores

class validar_metadata(Action):
    campos_validos = (
        'title',
        'artist',
        'album',
        'genre',
        'date',
        'album_artist',
    )

    def __call__(self, parser, namespace, values: list[str], option_string=None):  # type: ignore
        campo, valor = values

        if values[0] in self.campos_validos:
            if (
                hasattr(namespace, self.dest)
                and getattr(namespace, self.dest) is not None
            ):
                setattr(
                    namespace,
                    self.dest,
                    getattr(namespace, self.dest) | {campo: valor},
                )
            else:
                setattr(namespace, self.dest, {campo: valor})
        else:
            print(
                f'no se reconoce el campo: {campo}, no se agregara a la metadata.'
            )


def crear_formato(nombre):
    return f'{nombre}.%(ext)s'


def conseguir_parser():
    media_parser = ParserArgumentosSeguidores(
        nombre_posicionales='url', description=__doc__, fromfile_prefix_chars="@",
    )

    # opciones generales
    media_parser.add_argument(
        '-p',
        dest='destino_global',
        general=True,
        help='ruta global para guardar todos los archivos. por defecto carpeta de descarga de windows.',
    )

    media_parser.add_argument(
        '-c',
        '--config',
        dest='config',
        general=True,
        choices=('v', 'm', 'video', 'musica'),
        default=None,
        help='abrir archivo de configuracion asociado.',
    )

    # opciones individuales
    media_parser.add_argument(
        '--meta',
        dest='metadata',
        nargs=2,
        action=validar_metadata,
        default=None,
        help=f"Agregar metadata al archivo, ya sea reemplazando existentes o creando nuevos campos. los valores permitidos de campos son: {', '.join(validar_metadata.campos_validos)}",
    )

    media_parser.add_argument(
        '-m',
        action='store_true',
        dest='musica',
        help='indica que se descargue la url solo como musica, extrayendo unicamente el audio.',
    )

    media_parser.add_argument(
        '-n',
        '--nombre',
        type=crear_formato,
        dest='nombre',
        help="nombre que va a recibir el archivo. por defecto, es el contenido de la tag de metadada 'title'.",
    )

    return media_parser

