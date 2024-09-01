#!/usr/bin/env python
"""
funciones generwles para facilitar el scrapeo de paginas web en python
"""
from requests import get as _get, Response as _Response
from pathlib import Path as _Path
from re import compile as _compile
from tqdm import tqdm as _tqdm
from typing import Any as _Any, Optional as _Optional

# clases principales para descargar imagenes y procesar el html
class Descargador:
    HEADERS = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/93.0.4577.63 Safari/537.36"
    }

    FILENAME_RE = _compile(r'filename="(.+)"')
    CARACTERES_PROHIBIDOS = _compile(r"\[|\\|\/|\*|\?|\:|\"|\'|<|>|\||\]")

    def __init__(self, headers=None):
        self.headers = self.HEADERS if headers is None else headers

    def get(self, url: str, opciones: _Optional[dict[str, _Any]] = None):
        resp = _get(url, headers=self.headers, params=opciones)

        resp.raise_for_status()

        return resp

    def definir_nombre(
        self, url: str, resp: _Response, ruta: _Optional[_Path] = None
    ):
        try:
            content_d = resp.headers["Content-Disposition"]

            content_match = self.FILENAME_RE.search(content_d)

            assert content_match is not None

            ruta_provisional = _Path(content_match[1])

        except (KeyError, AssertionError):
            ruta_provisional = _Path(url)

            ext = ruta_provisional.suffix

            if not ext:
                try:
                    ext = resp.headers["Content-Type"]

                    ext = "." + ext.split("/")[1]

                except KeyError:
                    raise ValueError(
                        f"el link {url} no pudo ser conseguido: no tiene header de disposicion, contenido, o url con extension valida."
                    )

                else:
                    ruta_provisional = ruta_provisional.with_suffix(ext)

        if ruta is None:
            return ruta_provisional.with_stem(
                self.CARACTERES_PROHIBIDOS.sub("", ruta_provisional.stem)
            )

        else:
            if ruta.is_dir():
                return ruta / ruta_provisional

            ruta = ruta.with_stem(self.CARACTERES_PROHIBIDOS.sub("", ruta.stem))

            return ruta.with_suffix(ruta_provisional.suffix)

    # @background
    def __call__(
        self,
        url: str,
        ruta: _Optional[_Path] = None,
        chunk_size: _Optional[int] = 1024,
        barra_progreso=True,
    ) -> None:
        with _get(url, headers=self.headers, stream=True) as resp:
            resp.raise_for_status()

            ruta = self.definir_nombre(url, resp, ruta)

            with ruta.open("wb") as wfile:
                if barra_progreso:

                    total = int(resp.headers.get("content-length", 0))

                    tqdm_params = {
                        "desc": f"{ruta.stem:.30s}",
                        "total": total,
                        "miniters": 1,
                        "unit": "B",
                        "unit_scale": True,
                        "unit_divisor": chunk_size,
                    }

                    with _tqdm(**tqdm_params) as barra:
                        for chunk in resp.iter_content(chunk_size=chunk_size):
                            wfile.write(chunk)
                            barra.update(len(chunk))
                else:
                    for chunk in resp.iter_content(chunk_size=chunk_size):
                        wfile.write(chunk)


def main():
    pass


if __name__ == "__main__":
    main()
