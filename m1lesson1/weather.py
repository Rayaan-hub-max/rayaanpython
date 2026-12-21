weather = input("What's the weather like today? (sunny/rainy/snowy): ").lower()
if weather == "sunny":
    print("It's a bright and sunny day!,No need to wear a jacket.")
elif weather == "rainy":
    print("Don't forget your umbrella!")
elif weather == "snowy":
    print("It's snowy outside, wear warm clothes!") 
else:
    print("Weather condition not recognized. Please enter sunny, rainy, or snowy.")
    print("Have a great day!")