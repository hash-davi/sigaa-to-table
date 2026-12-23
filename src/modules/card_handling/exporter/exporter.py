import json
import pathlib
import shutil
import tempfile
import logging
import itertools

from modules.core.card.card import Card
from modules.card_handling.converter import converter

current_path = pathlib.Path(__file__).parent

exp_logger = logging.getLogger(__name__)
exp_logger.setLevel(logging.DEBUG)

terminal_handler = logging.StreamHandler()
terminal_formatter = logging.Formatter(
    "{asctime} - {levelname}: {message}", style="{", datefmt="%d-%m-%Y %H:%M:%S"
)
terminal_handler.setFormatter(terminal_formatter)

exp_logger.addHandler(terminal_handler)

exp_logger.info("Imported exporter module")


def card_to_json(table: Card, path: str = str(current_path)):
    filename = table.title
    output_dir = pathlib.Path(path)

    if output_dir.is_dir():
        files = list(map(lambda x: x.name, output_dir.iterdir()))

        if filename + ".json" in files:
            filename += f" ({files.count(filename + '.json')})"

    with open(f"{path}/{filename}.json", "w") as table_json:
        json.dump(table.__dict__, table_json, indent="\t")


def cardlist_to_zip(cardlist: list[Card], output_path: str = str(current_path)):
    workpath = pathlib.Path(output_path) / "cards"

    with tempfile.TemporaryDirectory() as tmp_dir:
        for card in cardlist:
            card_to_json(card, tmp_dir)

        shutil.make_archive(str(workpath), "zip", tmp_dir)


# cardlist_to_zip(
#     [Card({"title": "t", "shift": "s", "days_week": ["a", "b"], "times": ["a", "b"]})]
# )


def cardtable_to_zip(
    cardcollecion: list[list[Card]], output_path: str = str(current_path)
):
    folder_name = "cards"
    workpath = pathlib.Path(output_path) / folder_name

    with tempfile.TemporaryDirectory() as tmp_dir:
        for cardlist in cardcollecion:
            for card in cardlist:
                print("card:", card)
                card_to_json(card, tmp_dir)

        shutil.make_archive(str(workpath), "zip", tmp_dir)


def cardtable_to_jsontable(
    cardcollecion: list[list[Card]], output_path: str = str(current_path)
):
    filename = "cards"
    workpath = output_path + f"{filename}.json"

    dictcollection = converter.cardtable_to_dictcollection(cardcollecion)
    dictlist = list(itertools.chain.from_iterable(dictcollection))

    with open(workpath, "w") as jsontable:
        json.dump(dictlist, jsontable)


# cardtable_to_zip(
#     [
#         [
#             Card(
#                 {
#                     "title": "t",
#                     "shift": "s",
#                     "days_week": ["a", "b"],
#                     "times": ["a", "b"],
#                 }
#             ),
#             Card(
#                 {
#                     "title": "t",
#                     "shift": "n",
#                     "days_week": ["c", "d"],
#                     "times": ["c", "d"],
#                 }
#             ),
#         ]
#     ]
# )

# cardlist_to_zip(
#     [
#         {
#             "titulo": "a",
#             "turno": "m",
#             "dias da semana": ["1", "2"],
#             "horarios": ["1", "2"],
#         },
#         {
#             "titulo": "b",
#             "turno": "n",
#             "dias da semana": ["1", "2"],
#             "horarios": ["1", "2"],
#         },
#     ],
#     "../../../../time_tables/teste",
# )
