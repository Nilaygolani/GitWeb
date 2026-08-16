import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from collections import deque

def read_web(url, max_pages=10):

    visited = set()
    queue = deque([url])

    all_text = []

    # Starting website ka domain
    domain = urlparse(url).netloc

    while queue and len(visited) < max_pages:

        url = queue.popleft()

        # Already visited hai
        if url in visited:
            continue

        print("Reading:", url)

        try:
            response = requests.get(
                url,
                timeout=5,
                headers={
                    "User-Agent": "Mozilla/5.0"
                }
            )

            # Request successful nahi hai
            if response.status_code != 200:
                continue

        except requests.RequestException:
            continue

        # Visited me add karo
        visited.add(url)

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Script/style remove
        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()

        # Page ka text
        text = soup.get_text(
            separator=" ",
            strip=True
        )

        all_text.append(
            f"\n\n===== PAGE: {url} =====\n\n{text}"
        )

        # Page ke saare links nikalo
        for link in soup.find_all("a", href=True):

            next_url = urljoin(url, link["href"])

            parsed = urlparse(next_url)

            # Sirf same website ke links
            if parsed.netloc == domain:

                # Fragment (#about) remove
                next_url = next_url.split("#")[0]

                if next_url not in visited:
                    queue.append(next_url)

    return "\n".join(all_text)