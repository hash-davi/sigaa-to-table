import re
import json
import pathlib

current_path = pathlib.Path(__file__).parent


def to_dict(time_code: str, title: str) -> dict:
    card = {"titulo": title, "dias da semana": [], "turno": "", "horarios": []}

    code_info = list(
        filter(lambda x: x != "", re.split(r"([1-7]+)([A-Z])([0-9]+)", time_code))
    )

    with open(f"{current_path / 'days_of_the_week.json'}", "r") as days_file:
        days_of_the_week = json.loads(days_file.read())

        for day in code_info[0]:
            card["dias da semana"].append(days_of_the_week[day])

    with open(f"{current_path / 'shifts.json'}", "r") as shifts_file:
        shifts = json.loads(shifts_file.read())

        card["turno"] = shifts[code_info[1]]

    with open(f"{current_path / 'class_times.json'}", "r") as class_times_file:
        class_times = json.loads(class_times_file.read())

        for tm in code_info[2]:
            card["horarios"].append(class_times[code_info[1]][int(tm) - 1])

    return card


def from_list(time_codes: list[str], title: str) -> list[dict]:
    if not time_codes:
        raise ValueError("List of time codes must have at least one value")

    card: list[dict] = []

    for code in time_codes:
        card.append(to_dict(code, title))

    return card


def from_cardlist(card_list: list[dict]) -> list[list[dict]]:
    if not card_list:
        raise ValueError("List of cards must have at least one value")

    formatted_cards: list[list[dict]] = []

    for card in card_list:
        fcard = from_list(card["codes"], card["title"])
        print("fcard: ", fcard)
        formatted_cards.append(fcard)

    print("\nformatted_cards: ", formatted_cards)
    return formatted_cards


# print(
#     from_cardlist(
#         [
#             {"title": "n", "codes": ["45N23", "23M23"]},
#             {"title": "m", "codes": ["23M23", "45N23"]},
#         ]
#     )
# )
