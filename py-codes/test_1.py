rain = input("Is it raining? yes/no: ").lower() 

if rain == "yes":
    wind = input("Is it windy? yes/no: ").lower()
    if wind == "yes":
        print("It is too windy for an umbrella.")
    else:
        print("Take an umbrella.")
else:
    print("Enjoy your day!")
