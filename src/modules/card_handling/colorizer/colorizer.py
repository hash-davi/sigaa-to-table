from modules.core.card.card import Card
from modules.card_handling.converter import converter

import json
import pathlib
import random
import re
import zipfile


current_path = pathlib.Path(__file__).parent
colors_path = current_path / "colors.json"

with open(colors_path) as colors_file:
    default_colors: dict = json.load(colors_file)


print("Imported exporter module\n")

if not colors_path.exists():
    raise FileNotFoundError("Colors file was not found")


def generate_color_pair(
    colors: dict[str, str] = default_colors, used_backs: set[str] | None = None
) -> tuple[str, str]:
    if used_backs is None:
        used_backs = set()

    rand = random.Random()
    color_names = list(colors.keys())

    random_color = color_names[rand.randint(0, len(color_names) - 1)]

    color_pair = colors[random_color][0], colors[random_color][1]

    wait_cnt = 0
    while color_pair[0] in used_backs and wait_cnt < len(color_names):
        color_pair = colors[random_color][0], colors[random_color][1]
        wait_cnt += 1

    used_backs.add(color_pair[0])

    return color_pair


def colorize_card(
    table: Card, color_pair: tuple[str, str] = ("#f37553", "#dff9f3")
) -> Card:

    table.bg, table.fg = color_pair

    return table


def colorize_dict(
    table: dict, color_pair: tuple[str, str] = ("#f37553", "#dff9f3")
) -> dict:

    table["bg"], table["fg"] = color_pair

    return table


def colorize_json(
    filepath: str, color_pair: tuple[str, str] = ("#f37553", "#dff9f3")
) -> dict:
    with open(filepath, "r") as class_json:
        colorized_dict: dict = json.load(class_json)

        colorized_dict["bg"], colorized_dict["fg"] = color_pair

    return colorized_dict


def colorize_cardlist(cardlist: list[Card], color_pair: tuple[str, str]) -> list[Card]:
    colorized_cardlist = cardlist.copy()

    for i, card in enumerate(colorized_cardlist):
        colorized_cardlist[i] = colorize_card(card, color_pair)

    return colorized_cardlist


def colorize_cardtable(
    cardtable: list[list[Card]], colors: dict[str, str] = default_colors
) -> list[list[Card]]:
    colorized_cardtable = cardtable.copy()
    used_backgrounds: set[str] = set()

    for i, cardlist in enumerate(cardtable):
        color_pair = generate_color_pair(colors, used_backgrounds)

        colorized_cardtable[i] = colorize_cardlist(cardlist, color_pair)

    return colorized_cardtable


def zip_to_dictlist(
    path_to_zip: str, colors: dict[str, str] = default_colors
) -> list[dict]:
    colored_tables: list[dict] = []
    used_backgrounds: set[str] = set()

    with zipfile.ZipFile(path_to_zip, "r") as zip:
        json_list = zip.namelist()

        for t_json in json_list:
            with zip.open(t_json, "r") as current_json:
                curr_card: dict = json.load(current_json)

                color_pair = generate_color_pair(colors, used_backgrounds)

                colorized = colorize_dict(curr_card, color_pair)

                colored_tables.append(colorized)

    return colored_tables


def zip_to_cardlist(path_to_zip: str) -> list[Card]:
    colored_dicts = zip_to_dictlist(path_to_zip)
    colored_cards = converter.dictlist_to_cardlist(colored_dicts)

    return colored_cards


def get_filename(abspath: str) -> str:
    return list(filter(lambda x: x != "", re.split(r"(\w+|/+)/(\w+).(\w+)", abspath)))[
        -2
    ]
