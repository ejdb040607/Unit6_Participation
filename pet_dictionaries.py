'''
Pet Dictionaries
Evan Blanton
February 23rd, 2026
Stores information about pets in dictionaries and prints that information
'''

pet1: dict = {"type": "Dog", "owner's name": "John Dogowner"}
pet2: dict = {"type": "Fish", "owner's name": "Glub Bubbles"}
pet3: dict = {"type": "Galápagos tortoise", "owner's name": "Jenny Sandford"}
pet4: dict = {"type": "Mouse", "owner's name": "Notahundredmice Inatrenchcoat"}

pet_list: list = [pet1, pet2, pet3, pet4]

count: int = 0
for pet in pet_list:
    count += 1
    print("Pet", str(count) + ':')
    print("Type of animal:", pet["type"])
    print("Owner's name:", pet["owner's name"], '\n')