"""Read public parliamentary and news indexes without treating headlines as quotes."""
import re
from io import BytesIO
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from urllib.parse import urlencode, urljoin, urlparse
from xml.etree import ElementTree

import requests
from bs4 import BeautifulSoup
from pypdf import PdfReader

PRS = "https://prsindia.org/mptrack/18-lok-sabha"
DEBATES = "https://sansad.in/ls/debates/digitized"
KEYWORDS = {
    "Agriculture & rural development": r"farm|crop|agricultur|msp|irrigation|rural|fertili|kisan|mandi",
    "Education & skills": r"educat|school|university|college|exam|student|skill|teacher|neet",
    "Health & welfare": r"health|hospital|medical|medicine|ayushman|nutrition|pension|welfare|reservation",
    "Transport & infrastructure": r"rail|road|bridge|highway|airport|metro|expressway|infrastructure|traffic",
    "Jobs, industry & economy": r"job|employ|tax|budget|econom|industrial|trade|inflation|msme|wage",
    "Climate, energy & water": r"water|flood|pollution|environment|climate|energy|electric|coal|solar|forest|nuclear",
    "Security & foreign affairs": r"defence|terror|security|military|armed forces|border|pakistan|china|foreign",
    "Law, elections & governance": r"election|constitution|delimitation|waqf|parliament|governance|police|judicial|cbi|court|bill",
}

def normal(value):
    value = unicodedata.normalize("NFKD", value).lower()
    return " ".join(re.findall(r"[a-z0-9]+", value))

def text(element):
    return element.get_text(" ", strip=True)

def get(url, **kwargs):
    response = requests.get(url, timeout=(4, 8), **kwargs)
    response.raise_for_status()
    return response

def topic(title):
    scored = [(len(re.findall(pattern, normal(title))), label) for label, pattern in KEYWORDS.items()]
    strongest = max(score for score, _ in scored)
    return next((label for score, label in scored if score == strongest and strongest), "Other issues")

def prs_profile(name, state, constituency):
    basic = normal(re.sub(r"\s*\([^)]*\)", "", name))
    slug = basic.replace(" ", "-")
    candidates = [f"{PRS}/{slug}", f"https://prsindia.org/mptrack/18th-lok-sabha/{slug}"]
    for url in candidates:
        try:
            soup = BeautifulSoup(get(url).content, "html.parser")
        except requests.HTTPError as exc:
            if exc.response.status_code == 404:
                continue
            raise
        if any(sorted(normal(text(h)).split()) == sorted(basic.split()) for h in soup.find_all("h1")):
            return url, soup

    # PRS occasionally publishes a shortened or reordered version of the ECI name.
    for page in range(1, 11):
        params = {"MpTrackSearch[state]": {"Delhi":"NCT Of Delhi"}.get(state, state), "page":page}
        listing = BeautifulSoup(get(PRS, params=params).content, "html.parser")
        links = listing.select('a[href*="/mptrack/18"][href*="lok-sabha/"]')
        for link in links:
            candidate = normal(text(link))
            if not candidate:
                continue
            common = set(candidate.split()) & set(basic.split())
            same_constituency = any(normal(constituency) in normal(text(p)) for p in list(link.parents)[:4])
            if sorted(candidate.split()) != sorted(basic.split()) and not (same_constituency and len(common) >= 2):
                continue
            url = urljoin(PRS, link["href"])
            return url, BeautifulSoup(get(url).content, "html.parser")
        if not listing.select_one("li.next:not(.disabled) a"):
            break
    return None, None

def parse_debates(soup, profile_url):
    records = []
    heading = next((h for h in soup.find_all(["h2","h3","h4"]) if text(h).lower().startswith("debates")), None)
    if not heading:
        return records
    table = heading.find_next("table")
    if not table:
        return records
    for row in table.select("tr"):
        cells = row.find_all("td")
        if len(cells) < 3:
            continue
        try:
            date = datetime.strptime(text(cells[0]), "%d.%m.%Y").date()
        except ValueError:
            continue
        title = text(cells[1])
        link = cells[1].find("a", href=True)
        url = urljoin(profile_url, link["href"]) if link else profile_url
        if urlparse(url).scheme != "https":
            url = profile_url
        records.append(dict(title=title, date=date.isoformat(), kind="Parliament",
                            source=f"PRS · {text(cells[2])}", url=url, topic=topic(title)))
    return sorted(records, key=lambda item:item["date"], reverse=True)

def parliament(name, state, constituency):
    url, soup = prs_profile(name, state, constituency)
    if soup is None:
        return [], None, "PRS profile could not be matched to the election record."
    return parse_debates(soup, url), url, None

def news_search(name):
    search_name = re.sub(r"\s*\([^)]*\)", "", name).strip()
    aliases = {"Mukeshkumar Chandrakaant Dalal":"Mukesh Dalal", "Iqra Choudhary":"Iqra Choudhary"}
    query = f'"{aliases.get(search_name, search_name)}" when:90d'
    return {"q":query, "hl":"en-IN", "gl":"IN", "ceid":"IN:en"}

def news(name):
    params = news_search(name)
    root = ElementTree.fromstring(get("https://news.google.com/rss/search", params=params).content)
    records, seen = [], set()
    for item in root.findall("./channel/item"):
        title = item.findtext("title", "").strip()
        source = item.findtext("source", "Publisher").strip()
        title = title.removesuffix(f" - {source}")
        url = item.findtext("link", "")
        key = normal(title)
        if not title or key in seen or urlparse(url).scheme != "https":
            continue
        try:
            date = parsedate_to_datetime(item.findtext("pubDate", "")).date().isoformat()
        except (TypeError, ValueError):
            continue
        seen.add(key)
        records.append(dict(title=title,date=date,kind="Published coverage",source=source,url=url,topic=topic(title)))
    return sorted(records,key=lambda item:item["date"],reverse=True)[:40]

def fetch_activity(name, state, constituency):
    records, errors, url = [], [], None
    with ThreadPoolExecutor(max_workers=2) as pool:
        prs_job = pool.submit(parliament, name, state, constituency)
        news_job = pool.submit(news, name)
        try:
            entries, url, note = prs_job.result()
            records.extend(entries)
            if note:
                errors.append(note)
        except requests.RequestException:
            errors.append("The parliamentary index could not be reached.")
        try:
            records.extend(news_job.result())
        except (requests.RequestException, ElementTree.ParseError):
            errors.append("The published news index could not be reached.")
    return {
        "records":sorted(records,key=lambda item:item["date"],reverse=True),
        "errors":errors, "profile":url, "checked":datetime.now(UTC).isoformat(),
        "news_url":"https://news.google.com/search?"+urlencode(news_search(name))
    }


def transcript_excerpt(url, name):
    """Return a short verbatim passage after a matching speaker label."""
    parsed = urlparse(url)
    if parsed.netloc != "sansad.in" or not parsed.path.startswith("/getFile/dms/fetch/"):
        return ""
    try:
        with requests.get(url, timeout=(4, 8), stream=True, allow_redirects=False) as response:
            response.raise_for_status()
            chunks = bytearray()
            for chunk in response.iter_content(65536):
                chunks.extend(chunk)
                if len(chunks) > 5_000_000:
                    return ""
        if not chunks.startswith(b"%PDF-"):
            return ""
        document = PdfReader(BytesIO(chunks))
        pages = "\n".join(document.pages[i].extract_text() or "" for i in range(min(6,len(document.pages))))
    except Exception:
        return ""

    words = normal(re.sub(r"\([^)]*\)", "", name)).split()
    if len(words) < 2:
        return ""
    speaker = r"^\s*(?:SHRI|SHRIMATI|SMT\.?|DR\.?|PROF\.?)\s+([^:\n]+):\s*"
    matches = list(re.finditer(speaker, pages, re.MULTILINE | re.IGNORECASE))
    for i, match in enumerate(matches):
        if not set(words).issubset(normal(match.group(1)).split()):
            continue
        end = matches[i+1].start() if i+1<len(matches) else len(pages)
        passage = re.sub(r"\s+", " ", pages[match.end():end]).strip()
        if len(passage.split()) >= 8:
            excerpt = " ".join(passage.split()[:20])
            return excerpt + (" …" if len(passage.split()) > 20 else "")
    return ""
