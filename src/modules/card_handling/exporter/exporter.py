import json
import pathlib
import shutil

current_path = pathlib.Path(__file__).parent


def to_json(table: dict, path: str = str(current_path)):
    with open(f"{path}/{table['titulo']}.json", "w") as table_json:
        json.dump(table, table_json, indent="\t")


def cardlist_to_zip(
    cardlist: list[dict], output_path: str = str(current_path / "cards")
):
    workpath = pathlib.Path(output_path) / "cards"

    if not workpath.exists():
        workpath.mkdir()

    for card in cardlist:
        to_json(card, str(workpath))

    shutil.make_archive(str(workpath), "zip", str(workpath))

    # DANGEROUS
    shutil.rmtree(str(workpath), ignore_errors=False)


def cardcollection_to_zip(
    cardcollecion: list[list[dict]], output_path: str = str(current_path / "cards")
):
    workpath = pathlib.Path(output_path) / "cards"

    if not workpath.exists():
        workpath.mkdir()

    print()
    for cardlist in cardcollecion:
        for card in cardlist:
            print("card:", card)
            to_json(card, str(workpath))

    shutil.make_archive(str(workpath), "zip", str(workpath))

    # DANGEROUS
    # shutil.rmtree(str(workpath), ignore_errors=False)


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
