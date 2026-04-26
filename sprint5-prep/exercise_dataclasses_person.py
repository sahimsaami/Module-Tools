from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Person:
    name: str
    date_of_birth: date
    preferred_operating_system: str

    def is_adult(self) -> bool:
        today = date.today()
        age = today.year - self.date_of_birth.year

        # Check if birthday has happened this year
        if (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day):
            age -= 1

        return age >= 18


imran = Person("Imran", date(2002, 3, 15), "Ubuntu")
imran2 = Person("Imran", date(2002, 3, 15), "Ubuntu")
eliza = Person("Eliza", date(1990, 7, 1), "Arch Linux")

print(imran)
print(imran == imran2)
print(imran.is_adult())
print(eliza.is_adult())