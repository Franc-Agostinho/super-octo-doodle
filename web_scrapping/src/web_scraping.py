"""Web Scraping Module and its functions"""

import json
import base64
import requests
from bs4 import BeautifulSoup as bs
from web_scrapping.utils import timer

# Header for the web scraping module (So the website doesn't block the request by identifying it as a bot)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36",
    "Accept-Language": "pt-PT,pt;q=0.9,en-US;q=0.8,en;q=0.7",
    "Referer": "https://www.pingodoce.pt/receitas/?o=economico&cp=1",
}

# Base URL for the website to scrape
# NOTE: This scrapping is more delicate due to the presence of Javascript.

AJAX_URL = "https://www.pingodoce.pt/wp-content/themes/pingodoce/ajax/pd-ajax.php?action=pd_recipe_search&q={q}&p={p}"

# This is the javascript endpoint that the website uses to fetch the recipes, its the "show more" button endpoint,
# it takes two parameters, the query and the page number, the query is the search term and the page number is the page number of the results, it starts from 1.

# To fetch the recipes urls, we need a get request to the AJAX_URL with the query and the page number,
# we build the query now


def build_query(search_term: str = "economico") -> str:
    """Build the query for the AJAX request.

    Args:
        search_term (str, optional): The search term to use in the query. Defaults to "economico".

    Returns:
        str: The built query.
    """
    raw_query = f"q=&o={search_term}&f="
    return base64.b64encode(raw_query.encode()).decode()


# Now we build the function that saves all the recipes urls in a list,


def get_recipes_urls(target: int = 200) -> list[str]:
    """Get the recipes urls from the website.

    Args:
        target (int, optional): The number of recipes to fetch. Defaults to 200.

    Returns:
        list[str]: The list of recipes urls.
    """
    urls: list[str] = []
    page = 1
    q = build_query()
    while len(urls) < target:
        print(f"Fetching recipe url from page {page}.")
        timer()

        try:
            response = requests.get(AJAX_URL.format(q=q, p=page), headers=HEADERS)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"Error fetching page {page}: {e}")
            break  # Stop fetching if there's an error

        # The response is a JSON object with a data field (a dictionary) that contains the key: "html"
        #  that is added to the page everytime the "show more" button is clicked,
        #  we need to parse this html to get the recipes urls.
        data = response.json()
        # get the html fragment from the data with fallback for errors:
        html_fragment = data["data"]["html"]

        if not html_fragment:
            print(f"No more recipes found on page {page}. Stopping.")
            break  # Stop fetching if there's no more recipes

        # parse the html fragment with BeautifulSoup
        beautiful_soup = bs(html_fragment, "html.parser")

        # find all the cards in the page with recipes:
        cards = beautiful_soup.find_all(
            "a",
            class_="card-recipe inside-grid js-recipe-card-v3 recipe-card-v3",
        )

        if not cards:
            print(f"No recipe cards found on page {page}. Stopping.")
            break  # Stop fetching if there's no recipe cards

        # getting the urls from cards without repeating:
        # TODO: This can be optimized by adding a set. I care not much for the order.
        for card in cards:
            url: str = str(card.get("href"))
            if url and url not in urls:
                urls.append(url)
            if len(urls) >= target:
                break  # Stop fetching if we reached the target
        print(f"Page {page} -> {len(cards)} fetched. | Total: {len(urls)}")
        page += 1
    return urls[:target]  # Return only the target number of urls


if __name__ == "__main__":
    path = "web_scrapping/data/recipes_urls.json"
    with open(path, "rw") as f:
        json.dump(get_recipes_urls(), f, indent=2)
