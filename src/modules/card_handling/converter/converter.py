import json
import pathlib

current_path = pathlib.Path(__file__).parent


def dict_to_jsonstr(table: dict) -> str:
    return json.dumps(table, indent="\t")


# TO REMOVE
# import pandas as pd
# def generate_blank_week_calendar():
#     with open("./days.json", "r") as days:
#         week = json.loads(days.read())
#
#     with open("./time_stamps.json", "r") as time_stamps:
#         times = json.loads(time_stamps.read())
#
#     return pd.DataFrame(
#         week,
#         index=times,
#     )
#
#
# def export_to_csv(table_path: str):
#     table = pd.read_json(table_path)
#     print(table)
#     table.drop(columns=["turno"], inplace=True)  # Remove 'turno' column
#     table = table.transpose()
#     table.columns = table.iloc[1]
#     table.drop(table.index[1], inplace=True)
#
#     table.index = list(table.loc["horarios"])
#
#     blank = generate_blank_week_calendar()
#
#     print(table, "\n")
#     print(blank)


# def test():
#     export_to_csv("../../../time_tables/economia.json")


# if __name__ == "__main__":
#     test()
