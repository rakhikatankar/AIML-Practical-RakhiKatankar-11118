data = [
    ("High", "Hot", "Rainy"),
    ("High", "Hot", "Rainy"),
    ("Low", "Cold", "Sunny"),
    ("Low", "Hot", "Sunny"),
    ("High", "Cold", "Rainy")
]

humidity = input("Enter humidity (High/Low): ")
temperature = input("Enter temperature (Hot/Cold): ")

rain = sum(1 for h,t,w in data
           if h == humidity and t == temperature and w == "Rainy")

total = sum(1 for h,t,w in data
            if h == humidity and t == temperature)

if total == 0:
    print("No matching observations")
else:
    probability = rain / total
    print("Rain Probability:", probability)

    if probability >= 0.5:
        print("Weather: Rainy")
    else:
        print("Weather: Sunny")
