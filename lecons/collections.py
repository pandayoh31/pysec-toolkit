dictionnaire = {"a": 3, "b": 7, "c": 3}
frequents = [m for m, n in dictionnaire.items() if n >= 3]
print(frequents)
