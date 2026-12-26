import logging
import pathlib

terminal_handler = logging.StreamHandler()
terminal_formatter = logging.Formatter(
    "[{asctime}] - [{levelname}] {message}", style="{", datefmt="%Y-%m-%d %H:%M:%S"
)
terminal_handler.setFormatter(terminal_formatter)

ROOT_PATH = pathlib.Path(__name__).parent.parent.parent
DATA_PATH = ROOT_PATH / "data/"
