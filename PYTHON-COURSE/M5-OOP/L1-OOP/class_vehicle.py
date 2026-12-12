# create class
class Vehicle:
	# create init method
    def __init__(self, max_speed, mileage):
		# bind the arguments
        self.speed = max_speed
        self.mileage = mileage

# Object creation
modelX = Vehicle(240, 18)
modelY = Vehicle(180, 24)

# access the variables inside init method
print("Model Max Speed:",modelX.speed)
print("Model Mileage:", modelX.mileage)
print("Model Max Speed:",modelY.speed)
print("Model Mileage:", modelY.mileage)