import logging
import pathlib
import pdfplumber
import pandas as pd

from modules.util.definitions import terminal_handler

current_path = pathlib.Path(__file__).parent

tabex_logger = logging.getLogger(__name__)
tabex_logger.setLevel(logging.DEBUG)
tabex_logger.addHandler(terminal_handler)

tabex_logger.info("Imported table_extractor module\n")


def from_sigaa_atestado_de_matricula(path: str) -> list[dict]:
    tititups: list[dict] = []

    titlelist: list[str] = []
    codelist: list[list[str]] = []

    tabex_logger.info("Opening PDF file...")
    with pdfplumber.open(path) as pdf:
        page = pdf.pages[0]
        tabex_logger.info("Page 1 loaded successfully")
        tabex_logger.info(f"Page object: {page}\n")

        tabex_logger.info("Extracting tables from loaded page...")
        table = page.find_tables()[0].extract()
        tabex_logger.info("Table 1 extracted successfully")
        tabex_logger.info(f"Table 1: {table}\n")

        tabex_logger.info("Closing PDF file...")
    tabex_logger.info("PDF file closed successfully")
    tabex_logger.info(f"{'-' * 10}\n")

    tabex_logger.info("Creating DataFrame from extracted table...")
    tabledf = pd.DataFrame(
        table[1:], columns=table[0]
    )  # Create DataFrame out of extracted table

    tabex_logger.info("Droping unnecessary columns...")
    tabledf = tabledf.drop(
        ["Cód.", "Turma", "Status"], axis=1
    )  # Drop unnecessary columns from DataFrame

    tabex_logger.info("Extracting discipline titles from DataFrame...")
    for i, title in enumerate(tabledf["Componentes Curriculares/Docentes"]):
        ftitle = "".join(title.split("\n")[:-2])
        tabex_logger.info(f"Title {i}: {ftitle}")

        titlelist.append(ftitle)
    tabex_logger.info(f"{'-' * 10}\n")

    tabex_logger.info("Extracting time codes from DataFrame...")
    for i, t in enumerate(tabledf["Horário"]):
        codes = t.split(" ")[:-2]
        tabex_logger.info(f"Time codes {i}: {codes}")

        codelist.append(codes)
    tabex_logger.info(f"{'-' * 10}\n")

    tabex_logger.info("Converting extracted info to list of dicts...")
    for i in range(len(titlelist)):
        curr_dict = {"title": titlelist[i], "codes": codelist[i]}
        tititups.append(curr_dict)
        tabex_logger.info(f"Dict {i}: {curr_dict}")
    tabex_logger.info(f"{'-' * 10}\n")

    tabex_logger.info("Info loaded successfully")
    tabex_logger.info(f"List obtained: {tititups}")
    tabex_logger.info(f"{'-' * 20}\n")

    return tititups


# from_sigaa_atestado_de_matricula(str(current_path / "sigaa.pdf"))
