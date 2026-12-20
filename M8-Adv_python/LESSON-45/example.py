class fruit:

    # Constructor
    def __init__(self, name, color, weight):
        self.name = name
        self.color = color
        self.w = weight

    def show(self):
        print(f"The fruit is {self.name} and the color is {self.color}")

    def display(self):
        print("This is a fruit class")

# Object Creation
apple = fruit('Apple','Red')
banana = fruit('Banana','Yellow')
# Calling Function
print(apple.name)
print(banana.name)