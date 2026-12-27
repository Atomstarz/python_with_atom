"""Два цикла. Перебираем прогноз и считаем минуты до выхода."""

temps = [12, 15, 25]
for temp in temps:
    if temp >= 15:
        print(f"{temp} °C, идём гулять")

minutes = 3
while minutes > 0:
    print(minutes)
    minutes -= 1
print("Выходим!")
