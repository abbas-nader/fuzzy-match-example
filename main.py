from rapidfuzz import fuzz, process

choices = [
    "python",
    "java",
    "javascript",
    "csharp",
    "ruby",
    "go",
    "swift",
    "kotlin",
    "php",
    "typescript",
]

results = process.extract("pythn", choices, scorer=fuzz.ratio)

print("Best matches:")
for match in results:
    print(f"{match[0]}: {match[1]}%")

print("########################################################")

choices = [
    "pizza",
    "pasta",
    "hamburger",
    "fried chicken",
    "sandwich",
    "cheeseburger",
    "tacos",
    "sushi",
]

results = process.extract("piza", choices, scorer=fuzz.ratio, limit=3)

for match in results:
    print(f"{match[0]}: {match[1]}%")


print("########################################################")

choices = ["python", "java", "javascript", "csharp", "php"]

results = process.extract("java", choices, scorer=fuzz.ratio, score_cutoff=70)

print("Matches with score above 70:")
for match in results:
    print(f"{match[0]}: {match[1]}%")

print("########################################################")

text1 = "Python Programming Language"
text2 = "Language Python Programming"

print("Ratio: ", fuzz.ratio(text1, text2))
print("Token Sort: ", fuzz.token_sort_ratio(text1, text2))

print("########################################################")

text1 = "Python"
text2 = "I love Python Programming"

print("Ratio: ", fuzz.ratio(text1, text2))
print("Partial Ratio: ", fuzz.partial_ratio(text1, text2))

print("########################################################")

choices = ["Python", "Java", "JavaScript", "CSharp", "PHP"]

results = process.extract(
    "python", choices, scorer=fuzz.ratio, processor=lambda x: x.lower()
)
print("Matches with case-insensitive comparison:")
for match in results:
    print(f"{match[0]}: {match[1]}%")

print("########################################################")

foods = [
    "پیتزا مخصوص",
    "پیتزا مخلوط",
    "پیتزا پپرونی",
    "پیتزا سبزیجات",
    "همبرگر مخصوص",
    "چیز برگر",
]
query = "پیتزا مخلوط"
results = process.extract(query, foods, scorer=fuzz.WRatio, limit=3, score_cutoff=60)
for food, score, index in results:
    print(f"{food} | Similarity: {score:.2f}%")

print("########################################################")

food = "هلیم"

results = process.extract("حلیم", food, scorer=fuzz.WRatio)
print(f"Best match for '{food}': {results[0][0]} with similarity {results[0][1]:.2f}%")
