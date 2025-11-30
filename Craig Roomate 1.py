class Roommate:
    def __init__(self, name, age, fav_food, hobby):
        self.name = name
        self.age = age
        self.fav_food = fav_food
        self.hobby = hobby

    def introduce(self):
        print(
            f"My roommate is {self.name}, he is {self.age} years old, "
            f"his favourite food is {self.fav_food}, and he likes {self.hobby}."
        )


r = Roommate("Jonncraig", 20, "Pizza", "cycling")
r.introduce()
