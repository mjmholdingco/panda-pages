from pathlib import Path
from urllib.parse import quote
import xml.etree.ElementTree as ET

BASE_URL = "https://pandapages.org/"
ROOT = Path(__file__).resolve().parent

EXCLUDED_FOLDERS = {
    "assets",
    "redirects",
    "node_modules",
    "vendor",
    "_site"
}

urls = set()

for page in ROOT.rglob("index.html"):
    relative = page.relative_to(ROOT)

    if any(
        part.startswith((".", "_")) or part in EXCLUDED_FOLDERS
        for part in relative.parts[:-1]
    ):
        continue

    folder = relative.parent.as_posix()

    if folder == ".":
        url = BASE_URL
    else:
        url = BASE_URL + quote(folder, safe="/") + "/"

    urls.add(url)

namespace = "http://www.sitemaps.org/schemas/sitemap/0.9"
ET.register_namespace("", namespace)

urlset = ET.Element(f"{{{namespace}}}urlset")

for url in sorted(urls):
    entry = ET.SubElement(urlset, f"{{{namespace}}}url")
    ET.SubElement(entry, f"{{{namespace}}}loc").text = url

tree = ET.ElementTree(urlset)
ET.indent(tree, space="  ")

tree.write(
    ROOT / "sitemap.xml",
    encoding="utf-8",
    xml_declaration=True
)

print(f"Sitemap generated with {len(urls)} URLs.")
