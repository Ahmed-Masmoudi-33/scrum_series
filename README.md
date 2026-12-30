# scrum_series

A series of small Python scripts developed sprint by sprint.

## main.py

A simple Hello World script.

```bash
python3 main.py
```

---

## calculator.py  *(added in SCRUM-27)*

Provides basic arithmetic helper functions.

### Functions

| Function | Signature | Description |
|----------|-----------|-------------|
| `add` | `add(a, b) -> number` | Returns the sum of `a` and `b` |

### Usage

```python
from calculator import add

result = add(3, 5)   # → 8
print(result)
```

### Run directly

```bash
python3 calculator.py
# Output: 8
```

### Run tests

```bash
pytest test_calculator.py -v
# or without pytest:
python3 test_calculator.py
```
