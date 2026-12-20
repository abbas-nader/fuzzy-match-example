from rapidfuzz import fuzz, process

print(fuzz.ratio("apple", "aple"))

foods = ["Pizza", "Hamburger", "Fried Chicken", "Pasta"]

result = process.extract("Piza", foods, scorer=fuzz.ratio, limit=4)

print(result)
