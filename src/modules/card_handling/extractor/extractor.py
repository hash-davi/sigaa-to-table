import re
import json
import pathlib

from modules.core.card.card import Card

current_path = pathlib.Path(__file__).parent


def to_card(time_code: str, title: str) -> Card:
    card_info = {"title": title, "days_week": [], "shift": "", "times": []}

    code_info = list(
        filter(lambda x: x != "", re.split(r"([1-7]+)([A-Z])([0-9]+)", time_code))
    )

    with open(f"{current_path / 'days_of_the_week.json'}", "r") as days_file:
        days_of_the_week = json.loads(days_file.read())

        for day in code_info[0]:
            card_info["days_week"].append(days_of_the_week[day])

    with open(f"{current_path / 'shifts.json'}", "r") as shifts_file:
        shifts = json.loads(shifts_file.read())

        card_info["shift"] = shifts[code_info[1]]

    with open(f"{current_path / 'class_times.json'}", "r") as class_times_file:
        class_times = json.loads(class_times_file.read())

        for tm in code_info[2]:
            card_info["times"].append(class_times[code_info[1]][int(tm) - 1])

    class_card = Card(card_info)

    return class_card


def list_to_classcards(time_codes: list[str], title: str) -> list[Card]:
    if not time_codes:
        raise ValueError("List of time codes must have at least one value")

    classcards: list[Card] = []

    for code in time_codes:
        classcards.append(to_card(code, title))

    return classcards


def dict_to_cardcollection(info_list: list[dict]) -> list[list[Card]]:
    if not info_list:
        raise ValueError("List of cards must have at least one value")

    cardcollection: list[list[Card]] = []

    for info in info_list:
        classcards = list_to_classcards(info["codes"], info["title"])
        print("fcard: ", classcards)
        cardcollection.append(classcards)

    print("\ncardcollection: ", cardcollection)
    return cardcollection


#
# for cardlist in dict_to_cardcollection(
#     [
#         {"title": "n", "codes": ["45N23", "23M23"]},
#         {"title": "m", "codes": ["23M23", "45N23"]},
#     ]
# ):
#     for card in cardlist:
#         print(card)
