while True: 
    print("Kies 1: voor Sinterklaas. klas 2 voor 'einde'")
    nummer = input("Kies je optie: ")

    if nummer == "1": 
        print("Hallo Sinterklaas")
    elif nummer == "2": 
        print("Einde") 
        break
    else:
        print("ongeldige input")
