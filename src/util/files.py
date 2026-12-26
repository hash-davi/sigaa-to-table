import re


def get_filename(abspath: str) -> str:
    return list(filter(lambda x: x != "", re.split(r"(\w+|/+)/(\w+).(\w+)", abspath)))[
        -2
    ]
