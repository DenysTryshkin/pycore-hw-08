from datetime import datetime

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)
    

class Name(Field):
    def __init__(self, name):
           if not isinstance(name, str) or not name.strip():
                  raise ValueError("Name cannot be empty!")
           super().__init__(name)


class Phone(Field):
      def __init__(self, phone):
            if not phone.isdigit() or len(phone) != 10:
                  raise ValueError("Number must contain exactly 10 digits!")
            super().__init__(phone)


class Birthday(Field):
    def __init__(self, value):
        try:
            parsed_date = datetime.strptime(value, "%d.%m.%Y").date()
            super().__init__(parsed_date)
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")



