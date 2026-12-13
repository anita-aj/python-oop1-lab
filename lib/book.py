#!/usr/bin/env python3

class Book:
    """A book in the bookstore that can be read online."""

    def __init__(self, title, page_count):
        self.title = title
        # Default used if the page_count passed in is rejected by the setter
        self._page_count = None
        self.page_count = page_count

    @property
    def page_count(self):
        """Number of pages in the book."""
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        # Only store integers; otherwise keep the current value
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        """Turn to the next page."""
        print("Flipping the page...wow, you read fast!")
