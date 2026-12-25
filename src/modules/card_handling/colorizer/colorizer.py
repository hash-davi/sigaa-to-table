import json
import logging
import pathlib
import random
import zipfile

from modules.core.card.card import Card
from modules.card_handling.converter import converter
from modules.util.definitions import terminal_handler

current_path = pathlib.Path(__file__).parent
colors_path = current_path / "colors.json"

col_logger = logging.getLogger(__name__)
col_logger.setLevel(logging.DEBUG)
col_logger.addHandler(terminal_handler)

col_logger.info("colorizer module imported")

if not colors_path.exists():
    col_logger.error("Default colors file was not found")
    raise FileNotFoundError("Default colors file was not found")

try:
    col_logger.info("Loading default colors json...")
    with open(colors_path) as colors_file:
        default_colors: dict = json.load(colors_file)
    col_logger.info("Loading succeded")
    col_logger.info(f"Default colors: {default_colors}")
except Exception:
    col_logger.exception(
        "Default colors json could not be loaded\nError message follows:"
    )


def generate_color_pair(
    colors: dict[str, list[str]] = default_colors, used_backs: set[str] | None = None
) -> tuple[str, str]:
    if used_backs is None:
        used_backs = set()

    col_logger.info(f"{'-' * 20}")
    col_logger.info("Generating color pair...\n")

    col_logger.info("Listing color names...")
    color_names = list(colors.keys())
    col_logger.info(f"Color names: {color_names}\n")

    col_logger.info("Getting first color pair...")
    random_color = get_random_color(color_names)
    color_pair = colors[random_color][0], colors[random_color][1]
    col_logger.info(f"Color pair: {color_pair}\n")

    col_logger.info("Checking if background color was not already used...")
    wait_cnt = 0
    while color_pair[0] in used_backs and wait_cnt < len(color_names):
        col_logger.info("Getting new color pair...")
        random_color = get_random_color(color_names)
        color_pair = colors[random_color][0], colors[random_color][1]
        col_logger.info(f"New color pair: {color_pair}\n")

        wait_cnt += 1

    used_backs.add(color_pair[0])

    col_logger.info("Color pair generation succeded")
    col_logger.info(f"Set of used backgrounds: {used_backs}")
    col_logger.info(f"{'-' * 20}\n")

    return color_pair


def get_random_color(color_names: list[str]) -> str:
    rand = random.Random()

    col_logger.info("Getting random color from color list...")
    return color_names[rand.randint(0, len(color_names) - 1)]


def colorize_card(
    card: Card, color_pair: tuple[str, str] = ("#f37553", "#dff9f3")
) -> Card:

    card.bg, card.fg = color_pair

    return card


def colorize_dict(
    classdict: dict, color_pair: tuple[str, str] = ("#f37553", "#dff9f3")
) -> dict:

    classdict["bg"], classdict["fg"] = color_pair

    return classdict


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
    cardtable: list[list[Card]], colors: dict[str, list[str]] = default_colors
) -> list[list[Card]]:
    colorized_cardtable = cardtable.copy()
    used_backgrounds: set[str] = set()

    col_logger.info(f"{'-' * 20}")
    col_logger.info("Colorizing cardtable...")

    for i, cardlist in enumerate(cardtable):
        color_pair = generate_color_pair(colors, used_backgrounds)

        colorized_cardtable[i] = colorize_cardlist(cardlist, color_pair)

    col_logger.info("Colorizing succeded")
    col_logger.info(f"Colorized cardtable: {colorized_cardtable}")

    col_logger.info(f"{'-' * 20}\n")

    return colorized_cardtable


def zip_to_dictlist(
    path_to_zip: str, colors: dict[str, list[str]] = default_colors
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
