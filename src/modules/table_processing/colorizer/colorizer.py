import re
import pathlib
import zipfile
import random
import json

current_path = pathlib.Path(__file__).parent
colors_path = current_path / "colors.json"


def from_dict(table: dict, color_pair: tuple[str, str]) -> dict:
    if "fundo" in table or "conteudo" in table:
        raise Exception("Table already colored")

    table["fundo"], table["conteudo"] = color_pair

    return table


def from_json(filepath: str, color_pair: tuple[str, str]) -> dict:
    with open(filepath, "r") as table:
        colorized_table: dict = json.load(table)

        if "fundo" in colorized_table or "conteudo" in colorized_table:
            raise Exception("Table already colored")

        colorized_table["fundo"], colorized_table["conteudo"] = color_pair

    return colorized_table


def from_zip(path_to_zip: str) -> list[dict]:
    # dir_name = get_filename(path_to_zip) + "_tables"

    colored_tables: list[dict] = []
    used_backgrounds: set[str] = set()
    # output_dir = current_path / dir_name

    # if output_dir.exists():
    #     output_dir = current_path / (
    #         dir_name
    #         + (
    #             f"({len([x for x in current_path.iterdir() if x.is_dir() and x.name.startswith(output_dir.name)])})"
    #         )
    #     )
    #
    # output_dir.mkdir()

    with open(colors_path) as colors_file:
        colors: dict = json.load(colors_file)

    with zipfile.ZipFile(path_to_zip, "r") as zip:
        json_list = zip.namelist()

        for t_json in json_list:
            with zip.open(t_json, "r") as current_json:
                current_table: dict = json.load(current_json)

                color_pair = generate_color_pair(colors, used_backgrounds)

                colorized = from_dict(current_table, color_pair)

                colored_tables.append(colorized)
                # exporter.to_json(colorized, str(output_dir))

    return colored_tables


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


def get_filename(path: str) -> str:
    name: str = list(
        filter(lambda x: x != "", re.split(r"(\w+|/+)/(\w+).(\w+)", path))
    )[-2]

    return name


print(from_zip(str(current_path / "economia.zip")))
