# **descargarVideos.py**

wrapper script to yt-dlp, to apply certain settings for downloading videos and music.

## Installation

<!-- Use the package manager [pip](https://pip.pypa.io/en/stable/) to install foobar. -->

no disponible para instalacion.
<!---->
<!-- ```bash -->
<!-- pip install foobar -->
<!-- ``` -->
<!---->

## Usage

usage: descargarVideos [-p DESTINO_GLOBAL] [-c {v,m,video,musica}] [OPCIONES] url [[OPCIONES] url ...]

descargar videos o musica de las urls dadas, formatear por medio de opciones individuales.

las opciones globales aceptadas son:

options:
  -p DESTINO_GLOBAL     ruta global para guardar todos los archivos. por defecto carpeta de descarga de windows.
  -c {v,m,video,musica}, --config {v,m,video,musica}
                        abrir archivo de configuracion asociado.

el bloque de [OPCIONES] permite las siguientes opciones:

[-h] [--meta METADATA METADATA] [-m] [-n NOMBRE]

options:
  -h, --help            show this help message and exit
  --meta METADATA METADATA
                        Agregar metadata al archivo, ya sea reemplazando existentes o creando nuevos campos. los
                        valores permitidos de campos son: title, artist, album, genre, date, album_artist
  -m                    indica que se descargue la url solo como musica, extrayendo unicamente el audio.
  -n NOMBRE, --nombre NOMBRE
                        nombre que va a recibir el archivo. por defecto, es el contenido de la tag de metadada
                        'title'.


## Contributing

No se acpetan contribuciones en el momento. 

## License

[MIT](https://choosealicense.com/licenses/mit/)
