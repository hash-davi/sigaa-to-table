import re
import json

current_path = "/home/daviicastro/Documentos/Programação/Python/regex-tests/src/modules/table_processing/extractor/"


def extract(time_code: str, title: str) -> dict:
    class_info = {"titulo": title, "dias da semana": [], "turno": "", "horarios": []}

    time_sep = list(
        filter(
            lambda x: x != "", re.split(r"([1-7]+)([A-Z])([0-9]+)", time_code)
        )  # Remove empty strings from regex split list
    )

    with open(f"{current_path}days_of_the_week.json", "r") as days_file:
        days_of_the_week = json.loads(days_file.read())

        for day in time_sep[0]:
            class_info["dias da semana"].append(days_of_the_week[day])

    with open(f"{current_path}shifts.json", "r") as shifts_file:
        shifts = json.loads(shifts_file.read())

        class_info["turno"] = shifts[time_sep[1]]

    with open(f"{current_path}class_times.json", "r") as class_times_file:
        class_times = json.loads(class_times_file.read())

        for tm in time_sep[2]:
            class_info["horarios"].append(class_times[time_sep[1]][int(tm) - 1])

    return class_info


def extract_from_list(time_codes: list[str], title: str) -> list[dict]:
    if not time_codes:
        raise ValueError("List of time codes must have at least one value")

    class_info = [
        {"titulo": title, "dias da semana": [], "turno": "", "horarios": []}
        for _ in range(len(time_codes))
    ]

    time_separators = []
    for code in time_codes:
        time_separators.append(
            list(
                filter(
                    lambda x: x != "",
                    re.split(r"([1-7]+)([A-Z])([0-9]+)", code),
                )  # Remove empty strings from regex split list
            )
        )

    with open(f"{current_path}/days_of_the_week.json", "r") as days_file:
        days_of_the_week = json.loads(days_file.read())

    with open(f"{current_path}/shifts.json", "r") as shifts_file:
        shifts = json.loads(shifts_file.read())

    with open(f"{current_path}/class_times.json", "r") as class_times_file:
        class_times = json.loads(class_times_file.read())

    for i, group in enumerate(time_separators):
        for day in group[0]:
            class_info[i]["dias da semana"].append(days_of_the_week[day])
        print(group, i)

        class_info[i]["turno"] = shifts[group[1]]

        for n_time in group[2]:
            class_info[i]["horarios"].append(class_times[group[1]][int(n_time) - 1])

    return class_info
