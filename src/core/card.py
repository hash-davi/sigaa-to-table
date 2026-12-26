class Card:
    def __init__(self, title: str, times: list[str], shift: str, days: list[str]):
        self.title = title
        self.times = times
        self.shift = shift
        self.days_week = days
        self.bg = "#f37553"
        self.fg = "#dff9f3"

    def __init__(self, attr_dict: dict):
        self.bg = "#f37553"
        self.fg = "#dff9f3"
        for key, val in attr_dict.items():
            self.__setattr__(key, val)

    def __setattr__(self, attr, value):
        self.__dict__[attr] = value

    def __str__(self):
        return str(self.__dict__)

    def __repr__(self):
        return self.__str__()
