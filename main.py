from modules.card_handling.colorizer import colorizer
from modules.card_handling.exporter import exporter
from modules.card_handling.extractor import extractor

from modules.pdf_extracting.table_extractor import table_extractor
from modules.util import utils

import typst

root_path = utils.get_root_path()
output_path = root_path / "out/"
data_path = root_path / "data/"


def main():
    infolist = table_extractor.from_sigaa_atestado_de_matricula(
        str(data_path / "sigaa.pdf")
    )
    cardtable = extractor.dict_to_cardtable(infolist)
    colorized_cardtable = colorizer.colorize_cardtable(cardtable)

    exporter.cardtable_to_jsontable(
        colorized_cardtable, str(root_path / "time_tables/")
    )

    typst.compile(str(root_path / "main.typ"), str(output_path / "main.pdf"))


if __name__ == "__main__":
    main()
