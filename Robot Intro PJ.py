# Program to introduce a robot using OOP concepts

class Robot:
    def __init__(self, name, purpose, year):
        self.name = name
        self.purpose = purpose
        self.year = year

    def introduce(self):
        print("Hello! I am a robot 🤖")
        print("My name is:", self.name)
        print("My purpose is:", self.purpose)
        print("I was created in:", self.year)


# Create robot object
robot1 = Robot("RoboX", "Helping humans with daily tasks", 2026)

# Call method
robot1.introduce()