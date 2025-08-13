from collections import UserDict
from datetime import datetime, timedelta

class AddressBook(UserDict):
    def __init__(self):
        super().__init__()

    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)

    def delete(self, name):
        if name in self.data:
            del self.data[name]
        else:
            raise KeyError(f"Record with name '{name}' not found")

    def get_upcoming_birthdays(self):
        today = datetime.today().date()
        greetings = []

        for record in self.data.values():
            if record.birthday:
                birthday = record.birthday.value

                try:
                    birthday_this_year = birthday.replace(year=today.year)
                except ValueError:
                    birthday_this_year = birthday.replace(year=today.year, day=28)

                if birthday_this_year < today:
                    try:
                        birthday_this_year = birthday.replace(year=today.year + 1)
                    except ValueError:
                        birthday_this_year = birthday.replace(year=today.year + 1, day=28)

                days_until_birthday = (birthday_this_year - today).days

                if 0 <= days_until_birthday <= 7:
                    if birthday_this_year.weekday() == 5:
                        birthday_this_year += timedelta(days=2)
                    elif birthday_this_year.weekday() == 6:
                        birthday_this_year += timedelta(days=1)

                    greetings.append({
                        "name": record.name.value,
                        "congratulation_date": birthday_this_year.strftime("%d.%m.%Y")
                    })

        return greetings      