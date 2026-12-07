from modules.card_handling.converter import converter
from modules.card_handling.extractor import extractor
from modules.card_handling.colorizer import colorizer

output = "../time_tables/"


def main():
    discipline_title = input("Digite o nome da disciplina: ")
    code = input("Digite o código de horário da disciplina Ex. 45N23: ").upper()

    class_info = extractor.to_dict(code, discipline_title)
    class_info = colorizer.dict_to_dict(class_info)
    print(converter.dict_to_jsonstr(class_info))


if __name__ == "__main__":
    main()
