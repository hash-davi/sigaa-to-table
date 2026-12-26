import json

from core.card import Card


def dict_to_jsonstr(table: dict) -> str:
    return json.dumps(table, indent="\t")


def dict_to_card(class_dict: dict) -> Card:
    return Card(class_dict)


def card_to_dict(class_card: Card) -> dict:
    return class_card.__dict__


def dictlist_to_cardlist(dictlist: list[dict]) -> list[Card]:
    return list(map(dict_to_card, dictlist.copy()))


def cardlist_to_dictlist(cardlist: list[Card]) -> list[dict]:
    return [card.__dict__ for card in cardlist]


def cardtable_to_dictcollection(
    cardtable: list[list[Card]],
) -> list[list[dict]]:
    return list(map(cardlist_to_dictlist, cardtable.copy()))


if __name__ == "__main__":
    for d in dictlist_to_cardlist(
        [
            {
                "title": "t",
                "shift": "s",
                "times": ["a", "b"],
                "days_week": ["a", "b"],
                "fg": "f",
                "bg": "b",
            }
        ]
    ):
        print(d)
