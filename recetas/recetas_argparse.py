#!/usr/bin/env python

import argparse as _argparse
from collections.abc import Sequence
from re import compile as _compile
import sys as _sys
from typing import Any


class ParserArgumentosSeguidores(_argparse.ArgumentParser):
    class Empaquetado(_argparse.Namespace):
        def limpiar(self):

            self.__dict__ = dict()

        def empaquetar(self, otras_opciones: list[Any]):

            otras_opciones.append(dict() | self.__dict__)

    re_opt = _compile(r'^-{1,2}')

    def es_opcion(self, arg: str):

        return bool(self.re_opt.search(arg))

    def __init__(
        self,
        prog: str | None = None,
        usage: str | None = None,
        description: str | None = None,
        epilog: str | None = None,
        parents: Sequence[_argparse.ArgumentParser] = [],
        formatter_class=_argparse.HelpFormatter,
        prefix_chars: str = '-',
        fromfile_prefix_chars: str | None = None,
        argument_default: Any = None,
        conflict_handler: str = 'error',
        add_help: bool = True,
        allow_abbrev: bool = True,
        exit_on_error: bool = True,
        nombre_posicionales='arg',
        parser_general=True,
    ) -> None:

        self.hacer_parser_general = parser_general

        self.nombre_posicionales = nombre_posicionales

        if parser_general:

            self.parser_general = _argparse.ArgumentParser(add_help=False)

        # self.ind_parser = super().__init__(prog="", add_help=False)

        self.parser_posicionales = _argparse.ArgumentParser(add_help=False)

        self.parser_posicionales.add_argument(
            nombre_posicionales, default=_argparse.SUPPRESS, nargs='?'
        )

        super().__init__(
            prog,
            usage,
            description,
            epilog,
            parents,
            formatter_class,
            prefix_chars,
            fromfile_prefix_chars,
            argument_default,
            conflict_handler,
            add_help,
            allow_abbrev,
            exit_on_error,
        )

    def add_argument(
        self, *args, general=False, **kwargs: Any  # type: ignore
    ):

        if (not self.hacer_parser_general) and general:

            raise ValueError(
                "la opcion 'general' no se permite sin parser general"
            )

        if general:

            self.parser_general.add_argument(*args, **kwargs)

        else:

            return super().add_argument(*args, **kwargs)

    def parse_known_args(self, args=None, namespace=None):  # type: ignore

        if args is None:
            # args default to the system args
            args = _sys.argv[1:]
        else:
            # make sure that args are mutable
            args = list(args)

        if namespace is None:

            namespace = _argparse.Namespace()

        if (('-h' in args) or ('--help' in args)) and self.add_help:

            self._actions[0](self, namespace, None)

        if self.hacer_parser_general:

            namespace, args = self.parser_general.parse_known_args(
                args, namespace
            )

        args_partidos = []

        agregar_opciones = True

        args_parcial = []

        for arg in args:

            if self.es_opcion(arg):

                if agregar_opciones:

                    args_parcial.append(arg)

                else:
                    args_partidos.append(args_parcial)

                    args_parcial = [arg]

                    agregar_opciones = True
            else:

                args_parcial.append(arg)

                agregar_opciones = False

        args_partidos.append(args_parcial)

        # print(f"{args_partidos=}")

        opciones_individuales = self.Empaquetado()

        opciones_default, _ = super().parse_known_args([], self.Empaquetado())

        args_procesados = []

        args_no_reconocidos = []

        for conjunto_args in args_partidos:

            _, extra_args = super().parse_known_args(
                conjunto_args, opciones_individuales
            )

            if extra_args:

                it_arg = iter(extra_args)

                (
                    _,
                    otros_extra_args,
                ) = self.parser_posicionales.parse_known_args(
                    [next(it_arg)], opciones_individuales
                )

                try:

                    while otros_extra_args:

                        args_no_reconocidos.extend(otros_extra_args)

                        (
                            _,
                            otros_extra_args,
                        ) = self.parser_posicionales.parse_known_args(
                            [next(it_arg)], opciones_individuales
                        )

                except StopIteration:

                    continue

                else:

                    opciones_individuales.empaquetar(args_procesados)

                    opciones_individuales.limpiar()

                for arg in it_arg:

                    (
                        _,
                        otros_extra_args,
                    ) = self.parser_posicionales.parse_known_args(
                        [arg], opciones_default
                    )


                    if otros_extra_args:

                        args_no_reconocidos.append(otros_extra_args)

                        continue

                    opciones_default.empaquetar(args_procesados)

        if opciones_individuales.__dict__:

            args_no_reconocidos.extend(conjunto_args)   # type: ignore

        setattr(namespace, self.nombre_posicionales, args_procesados)

        return namespace, args_no_reconocidos

    def set_defaults_from_general(self, **kwargs: Any) -> None:

        super().set_defaults(
            **{
                arg_individual: self.parser_general.get_default(arg_general)
                for arg_individual, arg_general in kwargs.items()
            }
        )

    def format_help(self):
        formatter = self._get_formatter()

        uso = f'[OPCIONES] {self.nombre_posicionales}'

        uso = f'{uso} [{uso} ...]'

        hacer_ayuda_globales = (
            self.hacer_parser_general and self.parser_general._actions
        )

        if hacer_ayuda_globales:

            uso = (
                formatter._format_usage(
                    None,
                    self.parser_general._actions,
                    self.parser_general._mutually_exclusive_groups,
                    None,
                ).strip()
                + ' '
                + uso
            )

        formatter.add_usage(
            uso, self._actions, self._mutually_exclusive_groups, ''
        )

        # description
        formatter.add_text(self.description)

        if hacer_ayuda_globales:

            formatter.add_text('las opciones globales aceptadas son:')

            for action_group in self.parser_general._action_groups:
                formatter.start_section(action_group.title)
                formatter.add_text(action_group.description)
                formatter.add_arguments(action_group._group_actions)
                formatter.end_section()

        formatter.add_text(
            'el bloque de [OPCIONES] permite las siguientes opciones:'
        )

        formatter._prog = ''

        formatter.add_usage(
            self.usage, self._actions, self._mutually_exclusive_groups, ''
        )

        # positionals, optionals and user-defined groups
        for action_group in self._action_groups:
            formatter.start_section(action_group.title)
            formatter.add_text(action_group.description)
            formatter.add_arguments(action_group._group_actions)
            formatter.end_section()

        # epilog
        formatter.add_text(self.epilog)

        # determine help from format above
        return formatter.format_help()


if __name__ == '__main__':


    ind_parser = ParserArgumentosSeguidores(nombre_posicionales="sup")
    #
    # ind_parser.add_argument("-p", general=True, default="no")
    #
    # ind_parser.add_argument("-i", "--interes", general=True)
    #
    # ind_parser.add_argument("-n", dest="nombre", default=None)
    #
    # ind_parser.add_argument("-s", dest="switch", action="store_true")
    #
    # ind_parser.add_argument("-c", dest="coordenadas", default=None, nargs=2)
    #
    # ind_parser.add_argument("-t", dest="tiempo", default=None)
    #
    # ind_opts, extra = ind_parser.parse_known_args()
    #
    # print(ind_opts, extra)
    #

