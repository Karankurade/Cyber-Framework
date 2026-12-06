from concurrent.futures import ThreadPoolExecutor, as_completed
import re
import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

ALLOWED_CODES = (200, 301, 302, 403)
ANSI_ESCAPE_RE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]|\[\d+(?:;\d+)*m")
URL_RE = re.compile(r"https?://[^\s<>\"'\[\]()]+")
HOST_RE = re.compile(r"\b(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}(?::\d+)?(?:/[^\s<>\"'\[\]()]*)?")


def file_cleaning(text_file: str) -> list[str]:
    cleaned_text = ANSI_ESCAPE_RE.sub(" ", text_file)
    cleaned_text = cleaned_text.replace("]", " ").replace("[", " ")

    raw_urls = URL_RE.findall(cleaned_text)
    if not raw_urls:
        raw_urls = [f"http://{h}" for h in HOST_RE.findall(cleaned_text)]

    clean_urls: list[str] = []
    seen: set[str] = set()

    for url in raw_urls:
        item = url.strip().rstrip(".,;:!?\"'\\]}")
        if item and item not in seen:
            seen.add(item)
            clean_urls.append(item)

    return clean_urls


def _check_single_url(url: str, timeout: float = 3.5) -> tuple[str, int] | None:
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        res = requests.get(
            url,
            timeout=timeout,
            allow_redirects=False,
            verify=False,
            headers=headers,
        )
        if res.status_code in ALLOWED_CODES:
            return (url, int(res.status_code))
    except requests.RequestException as e:
        print(f"error at {url}: {e}")
    return None


def checking_live(links: list[str], max_workers: int = 12, timeout: float = 3.5) -> list[tuple[str, int]]:
    if not links:
        return []

    # Preserve original input order cleanly
    order_map = {url: idx for idx, url in enumerate(links)}
    found: list[tuple[int, str, int]] = []

    workers = max(10, min(15, max_workers))
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = [executor.submit(_check_single_url, url, timeout) for url in links]
        for future in as_completed(futures):
            result = future.result()
            if result:
                url, code = result
                found.append((order_map[url], url, code))

    found.sort(key=lambda item: item[0])
    return [(url, code) for _, url, code in found]