
# Python Sets and Set Methods

## 1. What is a Set?

A set is a built-in Python data structure used to store multiple elements.

### Features
- Sets store unique elements.
- Duplicate elements are automatically removed.
- Sets are unordered.
- Sets are mutable.
- Sets do not support indexing.
- Sets can store different data types.
- Set elements must be hashable (immutable types like integers, strings and tuples).

## 2. Creating Sets

```python
s = {10, 20, 30, 40}
print(s)

# Empty set
s = set()
```

Note: `{}` creates an empty dictionary, not an empty set.

## 3. Adding Elements

| Method | Description |
|---|---|
| add() | Adds one element |
| update() | Adds multiple elements |

```python
s = {1, 2, 3}

s.add(4)
s.update([5, 6, 7])
```

## 4. Removing Elements

| Method | Description |
|---|---|
| remove() | Removes an element; raises KeyError if absent |
| discard() | Removes an element without an error if absent |
| pop() | Removes and returns an arbitrary element |
| clear() | Removes all elements |

```python
s = {1, 2, 3, 4}

s.remove(1)
s.discard(10)
s.pop()
s.clear()
```

## 5. Set Operations

Consider:

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
```

| Operation | Method | Operator | Result |
|---|---|---|---|
| Union | union() | `\|` | {1,2,3,4,5,6} |
| Intersection | intersection() | `&` | {3,4} |
| Difference | difference() | `-` | {1,2} |
| Symmetric Difference | symmetric_difference() | `^` | {1,2,5,6} |

### Union
Combines all unique elements from both sets.

### Intersection
Returns only common elements.

### Difference
Returns elements present in the first set but not in the second.

### Symmetric Difference
Returns elements that are not common to both sets.

## 6. Updating Set Operations

| Method | Description |
|---|---|
| update() | Updates with union |
| intersection_update() | Keeps only common elements |
| difference_update() | Removes common elements |
| symmetric_difference_update() | Keeps non-common elements |

These methods modify the original set.

## 7. Relationship Methods

| Method | Description |
|---|---|
| issubset() | Checks whether all elements exist in another set |
| issuperset() | Checks whether a set contains all elements of another set |
| isdisjoint() | Checks whether two sets have no common elements |

```python
a = {1, 2}
b = {1, 2, 3, 4}

print(a.issubset(b))    # True
print(b.issuperset(a))  # True
print(a.isdisjoint(b))  # False
```

## 8. Other Useful Methods

| Method | Description |
|---|---|
| copy() | Creates a shallow copy of the set |

## 9. Membership Operators

```python
s = {10, 20, 30}

print(10 in s)      # True
print(40 not in s)  # True
```

## 10. Frozen Set

A frozenset is an immutable version of a set.

```python
s = frozenset([1, 2, 3])

print(s)

# s.add(4)  # Not allowed
```

## 11. Set vs List vs Tuple

| Feature | List | Tuple | Set |
|---|---|---|---|
| Ordered | Yes | Yes | No |
| Mutable | Yes | No | Yes |
| Duplicates | Allowed | Allowed | Not allowed |
| Indexing | Yes | Yes | No |

## 12. Important Points

- Use sets to remove duplicates.
- Use sets for fast membership checking.
- Sets do not maintain insertion order as a guaranteed feature.
- Set elements must be hashable.
- Sets cannot contain lists or dictionaries.
- Use frozenset when you need an immutable set.

## 13. Time Complexity

| Operation | Average Time Complexity |
|---|---|
| add() | O(1) |
| remove() | O(1) |
| discard() | O(1) |
| in | O(1) |
| union() | O(n + m) |
| intersection() | O(min(n, m)) approximately |
| difference() | O(n) |

Here, n and m represent the sizes of the sets.

---

## Conclusion

Sets are useful when working with unique elements, removing duplicates, performing mathematical set operations, and checking membership efficiently.
