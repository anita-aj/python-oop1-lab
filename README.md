# Bookstore

A small Python model of a bookstore with two classes: a `Book` that can be read online and a `Coffee` sold in the store.

## Installation

Requires Python 3.8 and Pipenv.

```console
pipenv install
pipenv shell
```

## Usage

Run `python` from the `lib` directory:

```python
from book import Book
from coffee import Coffee

book = Book("And Then There Were None", 272)
book.turn_page()      # Flipping the page...wow, you read fast!
book.page_count = "x" # page_count must be an integer

coffee = Coffee("Large", 3.50)
coffee.tip()          # This coffee is great, here’s a tip!
print(coffee.price)   # 4.5
coffee.size = "Huge"  # size must be Small, Medium, or Large
```

An invalid `page_count` or `size` is not saved: the object keeps its previous value, or `None` if the value was invalid when the object was created.

## Running the tests

```console
pytest -x
```

## Screenshot

![Passing tests](screenshot.png)