# Reduce Function

> Python | Python Functionals | HackerRank

## Problem Overview

- Platform: HackerRank
- Domain: Python
- Track: Python Functionals
- Difficulty: Medium
- Problem ID: 29250
- Max Score: 30
- Problem Link: [https://www.hackerrank.com/challenges/reduce-function/problem](https://www.hackerrank.com/challenges/reduce-function/problem)

## Problem

Given a list of rational numbers,find their product.  

**Concept**     
The `reduce()` function applies a function of two arguments cumulatively on a list of objects in succession from left to right to reduce it to one value. Say you have a list, say `[1,2,3]` and you have to find its sum.

```python
>>> reduce(lambda x, y : x + y,[1,2,3])
6
```


You can also define an initial value. If it is specified, the function will assume initial value as the value given, and then reduce. It is equivalent to adding the initial value at the beginning of the list. For example:

```python
>>> reduce(lambda x, y : x + y, [1,2,3], -3)
3

>>> from fractions import gcd
>>> reduce(gcd, [2,4,8], 3)
1
```

## Submission

| Item | Value |
| --- | --- |
| Status | Accepted |
| Language | pypy3 |
| Score | 30.0 |
| Testcases | 11/11 passed |
| Submission ID | 489520313 |

---

_Synced with AlgorithmHub_