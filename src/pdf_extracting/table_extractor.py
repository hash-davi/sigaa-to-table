import pathlib
import pdfplumber
import polars as pl

from util import generators

current_path = pathlib.Path(__file__).parent

tabex_logger = generators.terminal_logger(__name__)

tabex_logger.info("Imported table_extractor module\n")


def from_sigaa_atestado_de_matricula(path: str) -> list[dict]:
    table = _loadtable(path)
    tabex_logger.info(f"{'-' * 10}\n")

    tabex_logger.info("Creating DataFrame from extracted table...")
    tabledf = pl.DataFrame(table[1:], list(map(str, table[0])), orient="row")
    tabex_logger.info(f"DataFrame: {tabledf}\n")

    tabex_logger.info("Droping unnecessary columns...")
    for column in ["Cód.", "Turma", "Status"]:
        dropped = tabledf.drop_in_place(column)
        tabex_logger.info(f"Dropped column: {dropped}")

    tabex_logger.info("Extracting discipline titles from DataFrame...")
    titlelist = _get_titlelist(tabledf["Componentes Curriculares/Docentes"])
    tabex_logger.info(f"{'-' * 10}\n")

    tabex_logger.info("Extracting time codes from DataFrame...")
    codelist = _get_codelist(tabledf["Horário"])
    tabex_logger.info(f"{'-' * 10}\n")

    tabex_logger.info("Converting extracted info to list of dicts...")
    tititups = _get_tititups(titlelist, codelist)
    tabex_logger.info(f"{'-' * 10}\n")

    tabex_logger.info("Info loaded successfully")
    tabex_logger.info(f"Info list obtained: {tititups}")
    tabex_logger.info(f"{'-' * 20}\n")

    return tititups


def _format_title(title: str) -> str:
    tabex_logger.info("Formatting extracted title...")
    tabex_logger.info(f"Extracted title: {title!r}")

    formatted = title.split("\n")[:-2]
    formatted = " ".join(formatted).strip().replace("  ", " ")

    tabex_logger.info("Title formatting succeded")

    return formatted


def _loadtable(path: str) -> list[list[str | None]]:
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

    return table


def _get_titlelist(classtitles: pl.Series) -> list[str]:
    titles: list[str] = []
    for i, title in enumerate(classtitles):
        ftitle: str = _format_title(title)
        tabex_logger.info(f"Title {i}: {ftitle}")

        titles.append(ftitle)

    return titles


def _get_codelist(classcodes: pl.Series) -> list[list[str]]:
    codelist: list[list[str]] = []
    for i, t in enumerate(classcodes):
        codes = t.split(" ")[:-2]
        tabex_logger.info(f"Time codes {i}: {codes}")

        codelist.append(codes)

    return codelist


def _get_tititups(titlelist: list[str], codelist: list[list[str]]) -> list[dict]:
    tititups: list[dict] = []
    for i in range(len(titlelist)):
        curr_dict = {"title": titlelist[i], "codes": codelist[i]}
        tititups.append(curr_dict)
        tabex_logger.info(f"Dict {i}: {curr_dict}")

    return tititups


if __name__ == "__main__":
    from_sigaa_atestado_de_matricula(str(current_path / "sigaa.pdf"))
