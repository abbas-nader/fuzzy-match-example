## 📥 Inputs & 📤 Outputs

This section demonstrates the input values and corresponding outputs of different fuzzy string matching techniques using RapidFuzz.

### 1. Best Matches – Programming Languages

**Input:**
```python
query = "pythn"
```

**Output:**
```text
python: 90.9090909090909%
php: 50.0%
kotlin: 36.36363636363637%
javascript: 26.666666666666668%
typescript: 26.666666666666668%
```

### 2. Best Matches – Food Categories

**Input:**
```python
query = "piza"
```

**Output:**
```text
pizza: 88.88888888888889%
pasta: 44.44444444444444%
tacos: 22.22222222222222%
```

### 3. Threshold-Based Matching

**Input:**
```python
query = "java"
score_cutoff = 70
```

**Output:**
```text
java: 100.0%
```

### 4. Token Sort Ratio

**Input:**
```python
text1 = "Python Programming Language"
text2 = "Language Python Programming"
```

**Output:**
```text
Ratio: 66.66666666666667
Token Sort: 100.0
```

### 5. Partial Ratio

**Input:**
```python
text1 = "Python"
text2 = "I love Python Programming"
```

**Output:**
```text
Ratio: 38.70967741935484
Partial Ratio: 100.0
```

### 6. Case-Insensitive Matching

**Input:**
```python
query = "python"
processor = lambda x: x.lower()
```

**Output:**
```text
Python: 100.0%
PHP: 44.44444444444444%
JavaScript: 25.0%
CSharp: 16.666666666666668%
Java: 0.0%
```

### 7. Persian Text Similarity – Pizza Names

**Input:**
```python
query = "پیتزا مخلوط"
```

**Output:**
```text
پیتزا مخلوط | Similarity: 100.00%
پیتزا مخصوص | Similarity: 81.82%
پیتزا پپرونی | Similarity: 60.87%
```

### 8. Persian Word Similarity – هلیم and حلیم

**Input:**
```python
query = "هلیم"
choices = "حلیم"
```

**Output:**
```text
Best match for 'هلیم': حلیم with similarity 90.00%
```

### Summary

The examples demonstrate how RapidFuzz compares English and Persian strings using different similarity algorithms, identifies spelling variations, and finds the closest matching words.

