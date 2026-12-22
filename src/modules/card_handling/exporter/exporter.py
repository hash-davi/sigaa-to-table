import json
import pathlib
import shutil
import tempfile

from modules.core.card.card import Card

current_path = pathlib.Path(__file__).parent


def card_to_json(table: Card, path: str = str(current_path)):
    with open(f"{path}/{table.title}.json", "w") as table_json:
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


def cardcollection_to_zip(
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


# cardcollection_to_zip(
#     [[Card({"title": "t", "shift": "s", "days_week": ["a", "b"], "times": ["a", "b"]})]]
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
