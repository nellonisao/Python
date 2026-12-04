while True:
    user_action = input("Ange åtgärden (+, -, *, /) eller 'Quit' för att avsluta: ")

    if user_action.lower() == "quit":
        print("Hej då!")
        break

    if user_action not in ("+", "-", "*", "/"):
        print("Fel: välj en av operationerna: +, -, *, /")
        continue

    user_number_1 = float(input("Ange det första talet: "))
    user_number_2 = float(input("Ange det andra talet: "))

    if user_action == "+":
        result = user_number_1 + user_number_2
    elif user_action == "-":
        result = user_number_1 - user_number_2
    elif user_action == "*":
        result = user_number_1 * user_number_2
    else:
        if user_number_2 == 0:
            print("Fel: det går inte att dividera med noll")
            continue
        result = round(user_number_1 / user_number_2, 2)

    print("Resultat:", result)