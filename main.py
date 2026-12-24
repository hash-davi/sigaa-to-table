from modules.card_handling.colorizer import colorizer
from modules.card_handling.exporter import exporter
from modules.card_handling.extractor import extractor

from modules.pdf_extracting.table_extractor import table_extractor

import pathlib
import typst

output_path = pathlib.Path("./out/")


def main():
    infolist = table_extractor.from_sigaa_atestado_de_matricula("./data/sigaa.pdf")
    cardtable = extractor.dict_to_cardtable(infolist)
    colorized_cardtable = colorizer.colorize_cardtable(cardtable)

    exporter.cardtable_to_jsontable(colorized_cardtable, "./time_tables/")

    typst.compile("./main.typ", str(output_path / "main.pdf"))


if __name__ == "__main__":
    main()
