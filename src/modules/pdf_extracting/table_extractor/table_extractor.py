import pathlib
import pdfplumber
import pandas as pd

current_path = pathlib.Path(__file__).parent

print("Imported table_extractor module\n")


def from_sigaa_atestado_de_matricula(path: str) -> list[dict]:
    tititups: list[dict] = []

    titlelist: list[str] = []
    codelist: list[list[str]] = []

    print("Opening PDF file...")
    with pdfplumber.open(path) as pdf:
        page = pdf.pages[0]
        print("Page 1 loaded successfully")
        print("Page object:", page, "\n")

        print("Extracting tables from loaded page...")
        table = page.find_tables()[0].extract()
        print("Table 1 extracted successfully")
        print("Table 1:", table)
        print()

        print("Closing PDF file...")
    print("PDF file closed successfully")
    print("-" * 10)
    print()

    print("Creating DataFrame from extracted table...")
    tabledf = pd.DataFrame(
        table[1:], columns=table[0]
    )  # Create DataFrame out of extracted table

    print("Droping unnecessary columns...")
    tabledf = tabledf.drop(
        ["Cód.", "Turma", "Status"], axis=1
    )  # Drop unnecessary columns from DataFrame
    print()

    print("Extracting discipline titles from DataFrame...")
    for i, title in enumerate(tabledf["Componentes Curriculares/Docentes"]):
        ftitle = "".join(title.split("\n")[:-2])
        print("Title", i, ":", ftitle)

        titlelist.append(ftitle)
    print("-" * 10)
    print()

    print("Extracting time codes from DataFrame...")
    for i, t in enumerate(tabledf["Horário"]):
        codes = t.split(" ")[:-2]
        print("Time codes", i, ":", codes)

        codelist.append(codes)
    print("-" * 10)
    print()

    print("Converting extracted info to list of dicts...")
    for i in range(len(titlelist)):
        curr_dict = {"title": titlelist[i], "codes": codelist[i]}
        tititups.append(curr_dict)
        print("Dict", i, ":", curr_dict)
    print("-" * 10)
    print()

    print("Info loaded successfully")
    print("List obtained:", tititups)
    print("-" * 20)
    print()

    return tititups


# from_sigaa_atestado_de_matricula(str(current_path / "sigaa.pdf"))
