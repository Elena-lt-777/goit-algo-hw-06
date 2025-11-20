from collections import UserDict

class Field:
    '''
    Базовий клас для полів запису.
    '''
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    '''
    Клас для зберігання імені контакту. 
    '''
    pass

class Phone(Field):
    '''
    Клас для зберігання номера телефону. 
    Має валідацію формату (10 цифр).
    '''
    def __init__(self, value):
        self.validate(value)
        super().__init__(value)

    def validate(self, value):
        if not (value.isdigit() and len(value) == 10):
            raise ValueError("Phone number must contain exactly 10 digits")

class Record:
    '''
    Додавання телефонів.
    Видалення телефонів.
    Редагування телефонів.
    Пошук телефону.
    '''
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        
    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def remove_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
                self.phones.remove(p)
                return
        return "Not number"
        
    def edit_phone(self, phone, new_phone):
        for i, p in enumerate(self.phones):
            if p.value == phone:
                self.phones[i] = Phone(new_phone)
                return
        raise ValueError

    def find_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    '''
    Додавання записів.
    Пошук записів за іменем.
    Видалення записів за іменем.
    '''
    
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)

    def delete(self, name):
        if name in self.data:
            del self.data[name]

    def __str__(self):
        return "\n".join(str(record) for record in self.data.values())