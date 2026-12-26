from card_handling import colorizer
from card_handling import exporter
from card_handling import extractor

from pdf_extracting import table_extractor
from util.definitions import ROOT_PATH, DATA_PATH

import typst

output_path = ROOT_PATH / "out/"


def main():
    infolist = table_extractor.from_sigaa_atestado_de_matricula(
        str(DATA_PATH / "sigaa.pdf")
    )
    cardtable = extractor.dict_to_cardtable(infolist)
    colorized_cardtable = colorizer.colorize_cardtable(cardtable)

    exporter.cardtable_to_jsontable(
        colorized_cardtable, str(ROOT_PATH / "time_tables/")
    )

    typst.compile(str(ROOT_PATH / "main.typ"), str(output_path / "main.pdf"))


if __name__ == "__main__":
    main()
