import random

def analyze_random_number():
    random_value = random.randint(-100, 100)
    print(f"the random value gentreted is: {random_value}")
    if random_value > 0:
        print("The value is positive")
    elif random_value < 0:
        print("The value is negetive")
    else:
        print("The value is zero")
    if random_value % 5 == 0:
        print("the value is divisible by 5.")
    else:
        print("the value is not divisible by 5.")
analyze_random_number()