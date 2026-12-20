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