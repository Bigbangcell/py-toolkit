# Py Toolkit

A simple Python utility library for common tasks.

## Features

- String utilities (reverse, capitalize words)
- Math utilities (factorial, fibonacci)
- File utilities (read, write, JSON support)

## Usage

```python
from py_toolkit.strings import reverse_string, capitalize_words
from py_toolkit.math_utils import factorial, fibonacci
from py_toolkit.file_utils import read_json, write_json

result = reverse_string("hello")
print(result)  # olleh

print(fibonacci(10))  # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

write_json("data.json", {"key": "value"})
data = read_json("data.json")
```

## Installation

```bash
pip install -e .
```
