raw_city = "  HANIO "

city = raw_city.strip().title().replace("Hanio", "Hanoi")
code = city[:3].upper()
is_hanoi = city == "Hanoi"

print(city, code, is_hanoi)
