from modules.card_handling.converter import converter
from modules.card_handling.extractor import extractor
from modules.card_handling.colorizer import colorizer
from modules.card_handling.exporter import exporter

from modules.pdf_extracting.table_extractor import table_extractor

output = "../time_tables/"


def main():
    # discipline_title = input("Digite o nome da disciplina: ")
    # code = input("Digite o código de horário da disciplina Ex. 45N23: ").upper()
    #
    # class_info = extractor.to_dict(code, discipline_title)
    # class_info = colorizer.dict_to_dict(class_info)
    # print(converter.dict_to_jsonstr(class_info))

    raw_cardlist = table_extractor.from_sigaa_atestado_de_matricula(
        "./modules/pdf_extracting/table_extractor/sigaa.pdf"
    )
    f_cardcollection = extractor.from_cardlist(raw_cardlist)
    exporter.cardcollection_to_zip(f_cardcollection, "./")
    # print()
    # for c in f_cardcollection:
    #     print("c: ", c)
    #     exporter.cardlist_to_zip(c, "./")


if __name__ == "__main__":
    main()
