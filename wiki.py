import requests

def search_wikipedia(query):
    # --------------------------
    # STEP 1: Search Wikipedia
    # --------------------------

    search_url = "https://en.wikipedia.org/w/api.php"

    search_params = {
        "action": "query",
        "list": "search",
        "srsearch": query,
        "format": "json"
    }

    headers = {
        "User-Agent": "ITPU-AI-Assistant/1.0"
    }

    print("\nSearching Wikipedia...")

    response = requests.get(
        search_url,
        params=search_params,
        headers=headers
    )

    print(f"Request URL: {response.url}")
    print(f"Status Code: {response.status_code}")

    if response.status_code != 200:
        return None

    data = response.json()

    results = data["query"]["search"]

    if not results:
        return None

    # Get the title of the best page
    page_title = results[0]["title"]

    print(f"\nBest matching page: {page_title}")

    # --------------------------
    # STEP 2: Get article extract
    # --------------------------

    extract_params = {
        "action": "query",
        "prop": "extracts",
        "titles": page_title,
        "exintro": True,
        "explaintext": True,
        "format": "json"
    }

    print("\nRetrieving article introduction...")

    response = requests.get(
        search_url,
        params=extract_params,
        headers=headers
    )

    print(f"Request URL: {response.url}")
    print(f"Status Code: {response.status_code}")

    data = response.json()

    pages = data["query"]["pages"]

    page = next(iter(pages.values()))

    extract = page.get("extract")

    if not extract:
        return None

    return extract