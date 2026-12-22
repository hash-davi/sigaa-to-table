import re
import pathlib
import zipfile
import random
import json

from modules.core.card.card import Card

current_path = pathlib.Path(__file__).parent
colors_path = current_path / "colors.json"

if not colors_path.exists():
    raise FileNotFoundError("Colors file was not found")


def generate_color_pair(
    colors: dict[str, str], used_backs: set[str] = set()
) -> tuple[str, str]:
    rand = random.Random()
    color_names = list(colors.keys())

    random_color = color_names[rand.randint(0, len(color_names) - 1)]

    color_pair = colors[random_color][0], colors[random_color][1]

    wait_cnt = 0
    while color_pair[0] in used_backs or wait_cnt == len(color_names):
        color_pair = colors[random_color][0], colors[random_color][1]
        wait_cnt += 1

    return color_pair


def colorize(table: Card, color_pair: tuple[str, str] = ("#f37553", "#dff9f3")) -> Card:

    # table["fundo"], table["conteudo"] = color_pair
    table.bg, table.fg = color_pair

    return table


def json_to_dict(
    filepath: str, color_pair: tuple[str, str] = ("#f37553", "#dff9f3")
) -> dict:
    with open(filepath, "r") as table:
        colorized_table: dict = json.load(table)

        colorized_table["fundo"], colorized_table["conteudo"] = color_pair

    return colorized_table


def zip_to_list(path_to_zip: str) -> list[dict]:
    colored_tables: list[dict] = []
    used_backgrounds: set[str] = set()

    with open(colors_path) as colors_file:
        colors: dict = json.load(colors_file)

    with zipfile.ZipFile(path_to_zip, "r") as zip:
        json_list = zip.namelist()

        for t_json in json_list:
            with zip.open(t_json, "r") as current_json:
                current_table: dict = json.load(current_json)

                color_pair = generate_color_pair(colors, used_backgrounds)

                colorized = colorize(current_table, color_pair)

                colored_tables.append(colorized)

    return colored_tables


def get_filename(abspath: str) -> str:
    return list(filter(lambda x: x != "", re.split(r"(\w+|/+)/(\w+).(\w+)", abspath)))[
        -2
    ]
