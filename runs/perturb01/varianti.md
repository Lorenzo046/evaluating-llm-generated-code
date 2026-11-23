# Varianti perturbate — 30 task

Criterio: complessità ciclomatica (radon) della soluzione di riferimento: bassa 1-1, media 2-3, alta 4-…; seme 2026.
Task per strato: {'bassa': 10, 'media': 10, 'alta': 10}; pool: {'media': 52, 'alta': 46, 'bassa': 32}; esclusi: {'nessun esempio eseguibile': 23, 'variante non costruibile: esempi in un formato non riconosciuto: non si possono togliere in modo affidabile': 8}.

## senza_esempi

### HumanEval/15 (CC 1, bassa)
```diff
--- 
+++ 
@@ -4,6 +4,2 @@
     """ Return a string containing space-delimited numbers starting from 0 upto n inclusive.
-    >>> string_sequence(0)
-    '0'
-    >>> string_sequence(5)
-    '0 1 2 3 4 5'
     """
```

### HumanEval/23 (CC 1, bassa)
```diff
--- 
+++ 
@@ -4,6 +4,2 @@
     """ Return length of given string
-    >>> strlen('')
-    0
-    >>> strlen('abc')
-    3
     """
```

### HumanEval/29 (CC 1, bassa)
```diff
--- 
+++ 
@@ -5,6 +5,2 @@
     """ Filter an input list of strings only for ones that start with a given prefix.
-    >>> filter_by_prefix([], 'a')
-    []
-    >>> filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a')
-    ['abc', 'array']
     """
```

## nome_neutro

### HumanEval/15 (CC 1, bassa)
```diff
--- 
+++ 
@@ -2,7 +2,7 @@
 
-def string_sequence(n: int) -> str:
+def func(n: int) -> str:
     """ Return a string containing space-delimited numbers starting from 0 upto n inclusive.
-    >>> string_sequence(0)
+    >>> func(0)
     '0'
-    >>> string_sequence(5)
+    >>> func(5)
     '0 1 2 3 4 5'
```

### HumanEval/23 (CC 1, bassa)
```diff
--- 
+++ 
@@ -2,7 +2,7 @@
 
-def strlen(string: str) -> int:
+def func(string: str) -> int:
     """ Return length of given string
-    >>> strlen('')
+    >>> func('')
     0
-    >>> strlen('abc')
+    >>> func('abc')
     3
```

### HumanEval/29 (CC 1, bassa)
```diff
--- 
+++ 
@@ -3,7 +3,7 @@
 
-def filter_by_prefix(strings: List[str], prefix: str) -> List[str]:
+def func(strings: List[str], prefix: str) -> List[str]:
     """ Filter an input list of strings only for ones that start with a given prefix.
-    >>> filter_by_prefix([], 'a')
+    >>> func([], 'a')
     []
-    >>> filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a')
+    >>> func(['abc', 'bcd', 'cde', 'array'], 'a')
     ['abc', 'array']
```

