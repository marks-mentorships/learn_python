nights = 3

if nights < 1:
    label = "invalid"
elif nights <= 2:
    label = "short"
elif nights <= 6:
    label = "standard"
else:
    label = "long"

print(nights, label)
