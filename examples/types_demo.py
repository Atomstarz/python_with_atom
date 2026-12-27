"""Поменяй значения и запусти файл ещё раз."""

temp = 25
wind = 3.5
city = "Пермь"
raining = False

print(type(temp))
print(type(wind))
print(type(city))
print(type(raining))

word = "collapse"
number = 5
print(word, number)
print(word + str(number))
print("5" + "5")
print(5 + 5)
print(f"В городе {city} сейчас {temp} °C")

temps = [12, 15]
temps.append(25)
print(temps[0])
print(temps[-1])
print(len(temps))
