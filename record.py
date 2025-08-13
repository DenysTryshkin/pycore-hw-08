from field import Name, Phone, Birthday


class Record:
    def __init__(self, name, birthday):
        self.name = Name(name)
        self.phones = []
        self.birthday = Birthday(birthday) if birthday else None 

    def add_phone(self, number):
          self.phones.append(Phone(number))

    def remove_phone(self, number):
        for phone in self.phones:
            if phone.value == number:
                self.phones.remove(phone)
                return
        raise ValueError("Phone not found!")

    def edit_phone(self, old_number, new_number):
        for i, phone in enumerate(self.phones):
            if phone.value == old_number:
                self.phones[i] = Phone(new_number)
                return
        raise ValueError("Old phone number not found!")

    def find_phone(self, number):
            for phone in self.phones:
                if phone.value == number:
                      return phone
            raise ValueError("Phone not found!")
    
    def add_birthday(self, birthday_str):
         self.birthday = Birthday(birthday_str)

    def __str__(self):
        phones_str = '; '.join(p.value for p in self.phones) if self.phones else "No phones"
        birthday_str = f", birthday: {self.birthday.value.strftime('%d.%m.%Y')}" if self.birthday else ""
        return f"Contact name: {self.name.value}, phones: {phones_str}{birthday_str}"