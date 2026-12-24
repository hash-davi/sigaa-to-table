import pathlib
import re


def get_root_path():
    return pathlib.Path(__file__).parent.parent


def get_filename(abspath: str) -> str:
    return list(filter(lambda x: x != "", re.split(r"(\w+|/+)/(\w+).(\w+)", abspath)))[
        -2
    ]
