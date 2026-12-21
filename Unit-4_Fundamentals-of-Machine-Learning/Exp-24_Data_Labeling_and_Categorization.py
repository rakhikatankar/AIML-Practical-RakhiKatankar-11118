data = [
    ("Flower1", 5.1, 3.5),
    ("Flower2", 6.2, 2.8),
    ("Flower3", 4.8, 3.0)
]

for name, length, width in data:
    if length > 6:
        label = "Large"
    elif length > 5:
        label = "Medium"
    else:
        label = "Small"

    print(name, ":", label)
