import pathlib
import pdfplumber
import pandas as pd

current_path = pathlib.Path(__file__).parent


def from_sigaa_atestado_de_matricula(path: str) -> list[dict]:
    tititups: list[dict] = []

    titlelist: list[str] = []
    codelist: list[list[str]] = []

    with pdfplumber.open(path) as pdf:
        page = pdf.pages[0]

        table = page.find_tables()[0].extract()

    tabledf = pd.DataFrame(table[1:], columns=table[0])

    tabledf = tabledf.drop("Cód.", axis=1)
    tabledf = tabledf.drop("Turma", axis=1)
    tabledf = tabledf.drop("Status", axis=1)

    for title in tabledf["Componentes Curriculares/Docentes"]:
        ftitle = "".join(title.split("\n")[:-2])

        titlelist.append(ftitle)

    for t in tabledf["Horário"]:
        codes = t.split(" ")[:-2]

        codelist.append(codes)

    for i in range(len(titlelist)):
        tititups.append({"title": titlelist[i], "codes": codelist[i]})

    print(tititups, end="\n-------------\n")
    return tititups


# from_sigaa_atestado_de_matricula(str(current_path / "sigaa.pdf"))
