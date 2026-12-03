from modules.table_processing.exporter import exporter
from modules.table_processing.extractor import extractor

output = "../time_tables/"


def main():
    # discipline_title = input("Digite o nome da disciplina: ")
    # code = input("Digite o código de horário da disciplina Ex. 45N23: ").upper()
    #
    # class_info = extractor.extract(code, discipline_title)
    #
    # exporter.to_json(path=output, table=class_info)

    more_info = extractor.extract_from_list(["45N23", "23M45"], "teste")

    for info in more_info:
        print(info)


if __name__ == "__main__":
    main()
