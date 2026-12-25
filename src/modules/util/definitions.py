import logging

terminal_handler = logging.StreamHandler()
terminal_formatter = logging.Formatter(
    "[{asctime}] - [{levelname}] {message}", style="{", datefmt="%Y-%m-%d %H:%M:%S"
)
terminal_handler.setFormatter(terminal_formatter)
