# Bug Injection Report

## Project: SimpleCalculator

### Bug Summary
- Total Bugs Injected: 4
- Bug Types: Logic error, Off-by-one error, Missing edge case handling, State management issue

---

### BUG-001: Logic error
**File:** models.py:42
**Type:** Logic error

**Description:**
Wrong comparison operator in division by zero check - uses != instead of ==

**Original Code:**
```python
if num2 == 0:
```

**Buggy Code:**
```python
if num2 != 0:
```

**Reason:**
Common mistake when writing conditional logic - inverted condition

**Expected Impact:**
Division by zero check will fail, throwing error on valid divisions and allowing division by zero

---

### BUG-002: Off-by-one error
**File:** models.py:58
**Type:** Off-by-one error

**Description:**
History display starts enumeration at 0 instead of 1

**Original Code:**
```python
for i, record in enumerate(self.history, 1):
```

**Buggy Code:**
```python
for i, record in enumerate(self.history):
```

**Reason:**
Forgot to specify start parameter for enumerate, causing user-facing numbering to start at 0

**Expected Impact:**
History items will be numbered starting from 0 instead of 1, confusing for users

---

### BUG-003: Missing edge case handling
**File:** utils.py:33
**Type:** Missing edge case handling

**Description:**
format_number function incorrectly handles None values by returning '0' instead of proper error handling

**Original Code:**
```python
if isinstance(num, float) and num.is_integer():
```

**Buggy Code:**
```python
if num is None:
        return "0"
    if isinstance(num, float) and num.is_integer():
```

**Reason:**
Added incorrect None handling that masks real errors by returning '0' instead of handling the edge case properly

**Expected Impact:**
None values will be silently converted to '0' instead of raising appropriate errors

---

### BUG-004: State management issue
**File:** models.py:8
**Type:** State management issue

**Description:**
All Calculator instances share the same global history due to mutable default reference

**Original Code:**
```python
self.history = []
```

**Buggy Code:**
```python
self.history = calculation_history
```

**Reason:**
Using global mutable object as instance variable causes state sharing between instances

**Expected Impact:**
Multiple Calculator instances will share history, causing unexpected behavior in tests and usage
