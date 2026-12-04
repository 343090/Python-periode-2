Restaurant_Naam =  ("Eymen's Restaurant")


menu = {
   "Piza": 10,
   "Hamburger": 8, 
   "Patat": 5,
   "pasta": 12,
   "Ijs": 4

}

# print(menu)

# print(menu.items())

def toon_menu():
    for item, price in menu.items():
        print(f"- {item}  : prijs: {price}") 


toon_menu()

