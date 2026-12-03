import random
import json

from table_processing.exporter import exporter

current_path = "/home/daviicastro/Documentos/Programação/Python/regex-tests/src/modules/table_processing/colorizer/"


def colorize_single(filepath: str):
    rand = random.Random()

    with open(f"{current_path}colors.json", "r") as colors_json:
        colors: dict = json.load(colors_json)

    color_names = list(colors.keys())

    with open(filepath, "r") as table:
        colorized_table = json.load(table)

        random_color = color_names[rand.randint(0, len(color_names) - 1)]

        colorized_table["fundo"] = colors[random_color][0]
        colorized_table["conteudo"] = colors[random_color][1]

    exporter.to_json(colorized_table)


colorize_single(
    "/home/daviicastro/Documentos/Programação/Python/regex-tests/time_tables/economia.json"
)
