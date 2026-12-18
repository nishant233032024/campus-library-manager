# Campus Library Manager

A small OOP demo in pure Python 3.12+ with no external dependencies. It shows four OOP ideas: abstraction, encapsulation, inheritance, and polymorphism. `models.py` holds the classes, and `main.py` runs a demo that catches every intentional error.

## How to run

```bash
python3 main.py
```

On Windows, `python main.py` also works.

## Questions

### 1. Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?

`LibraryItem` is abstract because it defines a general library item but does not know its own daily rate. It marks `late_fee()` as `@abstractmethod`, so Python blocks `LibraryItem("x", 1)` with a `TypeError`. If `DVD` forgets to write `late_fee()`, Python also blocks `DVD(...)` with a `TypeError`, so the missing method is found at creation time, not later at runtime.

### 2. What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?

The double underscore name-mangles the attribute to `_LibraryItem__available`, so code outside the class cannot read `item.__available`. That read raises an `AttributeError`. We use `is_available()` so outside code can read the state through a safe public method, while `mark_borrowed()` and `mark_returned()` stay the only ways to change it.

### 3. What is the difference between `LibraryItem.total_items` and `self.title`?

`total_items` is a class attribute: one shared counter for all items, increased on each new object. `self.title` is an instance attribute: each object has its own value. In short, `total_items` describes the class, and `self.title` describes one item.
