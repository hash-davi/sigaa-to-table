from modules.card_handling.extractor import extractor
from modules.card_handling.colorizer import colorizer
from modules.card_handling.exporter import exporter

from modules.pdf_extracting.table_extractor import table_extractor


def main():
    infolist = table_extractor.from_sigaa_atestado_de_matricula("./sigaa.pdf")
    table = extractor.dict_to_cardcollection(infolist)
    colorized_table = colorizer.colorize_cardcollection(table)

    exporter.cardcollection_to_jsontable(colorized_table, "../time_tables/")
    # exporter.cardcollection_to_zip(colorized_table, "./")


if __name__ == "__main__":
    main()
