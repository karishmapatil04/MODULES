import random

print(random.random())
print(random.randint(3,16))

charset=["a","e","d"]
print(random.choice(charset))

import math #importing math module
print(str(math.ceil(23.56)) + ', ' + str(math.floor(23.56)))
print(str(math.copysign(10, -15)))
print(str(math.fabs(-96)) + ', ' + str(math.fabs(56)))      
print(str(math.gcd(24, 56)))
print(str(math.sqrt(25)))
print(str(math.factorial(5)))