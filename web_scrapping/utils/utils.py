"""Utility functions for web scraping"""

import random
from time import sleep


## Timer basic setup
def timer() -> None:
    """This function will set up a timer to scrape the website every on an irregular basis."""
    random_number = random.uniform(1, 10)  # Generate a random number between 1 and 10
    sleep(random_number)  # Sleep for the random number of seconds
