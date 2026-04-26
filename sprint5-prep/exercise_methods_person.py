from datetime import date

class Person:
    def __init__(
            self, 
            name: str,
            date_of_birth: date,
            preferred_operating_system: str 
    ):
        self.name = name
        self.date_of_birth = date_of_birth
        self.preferred_operating_system = preferred_operating_system
    
    def is_adult(self) -> bool:
        today = date.today ()
        age = today.year - self.date_of_birth.year 

        # If birthday hasn't happened this year yet
        if (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day):
            age -= 1
        return age >= 18
    
imran = Person("Imran", date(2002, 3, 15), "Ubuntu")
eliza = Person("Eliza", date(1990, 7, 11), "Arch Linux")

print(imran.is_adult())
print(eliza.is_adult()) 




