import urllib.request
import xml.etree.ElementTree as ET
import urllib.request
import xml.etree.ElementTree as ET

# 5 RSS Feeds for Tech Industry (aap apni marzi ki industry bhi rakh sakte hain)
FEEDS = [
    "https://feeds.feedburner.com/TechCrunch/",
    "https://www.theverge.com/rss/index.xml",
    "https://www.wired.com/feed/rss",
    "https://arstechnica.com/feed/",
    "https://www.engadget.com/rss.xml"
]

def fetch_feed(url):
    try:
        # Bina extra library ke RSS ko fetch aur parse karna
        with urllib.request.urlopen(url, timeout=5) as response:
            xml_data = response.read()
        root = ET.fromstring(xml_data)
        items = []
        # RSS <item> ya Atom <entry> dono check karein
        for item in root.findall(".//item")[:1]:
            title = item.findtext("title", default="No Title")
            link = item.findtext("link", default="No Link")
            items.append((title, link))
        for entry in root.findall(".//{http://www.w3.org/2005/Atom}entry")[:1]:
            title = entry.findtext("{http://www.w3.org/2005/Atom}title", default="No Title")
            link = entry.find("{http://www.w3.org/2005/Atom}link")
            link_url = link.attrib.get("href", "No Link") if link is not None else "No Link"
            items.append((title, link_url))
        return items
    except Exception as e:
        return [("Error fetching feed", str(e))]

def generate_digest():
    print("=== DAILY TRENDS DIGEST (Tech Industry) ===\n")
    count = 1
    for feed_url in FEEDS:
        items = fetch_feed(feed_url)
        for title, link in items:
            print(f"{count}. {title}")
            print(f"   Source: {link}")
            print(f"   Post Idea: Share your thoughts on this trend and ask followers how it affects them.\n")
            count += 1
            if count > 5:
                break
        if count > 5:
            break

if __name__ == "__main__":
    generate_digest()
