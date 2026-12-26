import itertools
import json
import logging
import pathlib
import shutil
import tempfile

from core.card import Card
from card_handling import converter
from util.definitions import terminal_handler

current_path = pathlib.Path(__file__).parent

exp_logger = logging.getLogger(__name__)
exp_logger.setLevel(logging.DEBUG)
exp_logger.addHandler(terminal_handler)

exp_logger.info("Imported exporter module")


def card_to_json(table: Card, path: str = str(current_path)) -> str:
    filename = table.title
    output_dir = pathlib.Path(path)

    if output_dir.is_dir():
        files = [x.name for x in output_dir.iterdir()]

        if filename + ".json" in files:
            filename += f" ({files.count(filename + '.json')})"

    output_path = f"{output_dir / filename}.json"

    with open(output_path, "w") as table_json:
        json.dump(table.__dict__, table_json, indent="\t")

    return output_path


def cardlist_to_zip(cardlist: list[Card], output_path: str = str(current_path)) -> str:
    workpath = pathlib.Path(output_path) / "cards"

    with tempfile.TemporaryDirectory() as tmp_dir:
        for card in cardlist:
            card_to_json(card, tmp_dir)

        shutil.make_archive(str(workpath), "zip", tmp_dir)

    return str(workpath) + ".zip"


def cardtable_to_zip(
    cardtable: list[list[Card]], output_path: str = str(current_path)
) -> str:
    folder_name = "cards"
    workpath = pathlib.Path(output_path) / folder_name

    with tempfile.TemporaryDirectory() as tmp_dir:
        for cardlist in cardtable:
            for card in cardlist:
                print("card:", card)
                card_to_json(card, tmp_dir)

        shutil.make_archive(str(workpath), "zip", tmp_dir)

    return str(workpath) + ".zip"


def cardtable_to_jsontable(
    cardtable: list[list[Card]], output_path: str = str(current_path)
) -> str | None:
    filename = "cards"
    workpath = output_path + f"/{filename}.json"

    exp_logger.info(f"{'-' * 20}")
    exp_logger.info(f"Output path is set to {workpath}")

    exp_logger.info("Converting cardtable to dicttable...")
    dictcollection = converter.cardtable_to_dictcollection(cardtable)
    exp_logger.info("Convertion succeded")
    exp_logger.info(f"dicttable obtained: {dictcollection}\n")

    exp_logger.info("Flattening dicttable...")
    dictlist = list(itertools.chain.from_iterable(dictcollection))
    exp_logger.info("Flattening succeded")

    try:
        exp_logger.info("Creating jsontable...")
        with open(workpath, "w") as jsontable:
            json.dump(dictlist, jsontable)
        exp_logger.info("jsontable creation succeded")

        return workpath
    except Exception:
        exp_logger.exception("jsontable was not created\nError message follows:")
    exp_logger.info(f"{'-' * 20}\n")
