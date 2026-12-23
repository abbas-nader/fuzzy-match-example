# Similarity Matching Results

This section demonstrates the results of different fuzzy string matching techniques, including best matches, threshold-based matching, token sorting, partial matching, case-insensitive comparison, and Persian text similarity.

## 1. Best Matches

### Programming Languages

| Language | Similarity |
|---|---:|
| Python | 90.91% |
| PHP | 50.00% |
| Kotlin | 36.36% |
| JavaScript | 26.67% |
| TypeScript | 26.67% |

### Food Categories

| Category | Similarity |
|---|---:|
| Pizza | 88.89% |
| Pasta | 44.44% |
| Tacos | 22.22% |

---

## 2. Matches Above 70%

Only matches with a similarity score greater than 70% are displayed.

| Match | Similarity |
|---|---:|
| Java | 100.00% |

---

## 3. Token-Based Similarity

### Token Sort Ratio

| Metric | Score |
|---|---:|
| Ratio | 66.67% |
| Token Sort Ratio | 100.00% |

### Partial Ratio

| Metric | Score |
|---|---:|
| Ratio | 38.71% |
| Partial Ratio | 100.00% |

---

## 4. Case-Insensitive Matching

The following results demonstrate similarity matching with case-insensitive comparison.

| Language | Similarity |
|---|---:|
| Python | 100.00% |
| PHP | 44.44% |
| JavaScript | 25.00% |
| CSharp | 16.67% |
| Java | 0.00% |

---

## 5. Persian Text Similarity

The following results demonstrate fuzzy matching for Persian food names.

### Pizza Name Matching

| Persian Text | Similarity |
|---|---:|
| پیتزا مخلوط | 100.00% |
| پیتزا مخصوص | 81.82% |
| پیتزا پپرونی | 60.87% |

### Best Match for Persian Text

**Input:** `هلیم`

**Best Match:** `ل`

**Similarity:** 90.00%

---

## Summary

The results demonstrate several fuzzy matching capabilities:

- Finding the closest matching strings.
- Filtering matches based on a similarity threshold.
- Comparing strings using token sorting.
- Finding partial string matches.
- Performing case-insensitive comparisons.
- Matching Persian text and food names.

These techniques can be used to improve search functionality, handle spelling variations, and identify similar product or category names.
