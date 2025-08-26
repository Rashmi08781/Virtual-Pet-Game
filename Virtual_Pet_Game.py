class VirtualPet:
    def __init__(self, name):
        self.name = name
        self.hunger = 50
        self.happiness = 50
        self.health = 100

    def feed(self):
        if self.health <= 0:
            print(f"{self.name} is too unhealthy to eat.")
            return
        self.hunger = max(0, self.hunger - 20)
        self.health = min(100, self.health + 5)
        print(f"{self.name} has been fed.")

    def play(self):
        if self.health <= 0:
            print(f"{self.name} is too unhealthy to play.")
            return
        self.happiness = min(100, self.happiness + 15)
        print(f"{self.name} had fun playing!")

    def visit_vet(self):
        self.health = 100
        print(f"{self.name}'s health has been fully restored!")

    def check_status(self):
        print(f"\n{self.name}'s Status:")
        print(f"Hunger: {self.hunger}")
        print(f"Happiness: {self.happiness}")
        print(f"Health: {self.health}\n")

    def update_attributes(self):
        self.hunger = min(100, self.hunger + 5)
        self.happiness = max(0, self.happiness - 5)
        
        # Reduce health if pet is too hungry or unhappy
        if self.hunger > 80 or self.happiness < 20:
            self.health = max(0, self.health - 10)


# Example interaction
pet = VirtualPet("Buddy")

while True:
    pet.update_attributes()
    pet.check_status()

    print("1. Feed")
    print("2. Play")
    print("3. Visit Vet")
    print("4. Exit")
    choice = input("Choose an action: ")

    if choice == "1":
        pet.feed()
    elif choice == "2":
        pet.play()
    elif choice == "3":
        pet.visit_vet()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
