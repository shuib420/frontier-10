"""Combine the study and ten papers. Run from the repository root.

Requires pypdf, pypdfium2, Pillow and reportlab. The output must be a new file.
The build checks the source page bodies, internal destinations and archive links.
"""
from io import BytesIO
from pathlib import Path
import re
import sys

from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link
from pypdf.generic import Fit
import pypdfium2 as pdf
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen.canvas import Canvas

REPO = "https://github.com/shuib420/frontier-10"
REVISION = "v1.0.0"
STUDY = "study"
TITLES = {
    STUDY: "What survives a check against prior work?",
    "01-urn": "First return of a Friedman urn walk",
    "02-shells": "Spheres supporting a Gaussian mixing law",
    "03-entropy": "Entropy stability",
    "04-subsequences": "Increasing subsequences of random walks",
    "05-reinforcement": "Reinforced walks",
    "06-parity": "Odd projection counts",
    "07-trees": "Graceful labelings of binary trees",
    "08-cube": "Square-free cube graphs",
    "09-differences": "Distinct differences near a full star",
    "10-planes": "Blocking sets in finite planes",
}
PAPERS = set(TITLES) - {STUDY}
SOURCES = {k: Path("study" if k == STUDY else f"papers/{k}") / "main.pdf" for k in TITLES}
LINKS = {f"{REPO}/blob/{REVISION}/{SOURCES[k].as_posix()}": k for k in PAPERS}


def fit(top):
    try:
        return Fit.fit_horizontally(top=min(792, float(top) + 12))
    except (ValueError, TypeError):
        return Fit.fit()


def copy_outline(writer, source, items, offset, parent):
    last = parent
    for item in items:
        if isinstance(item, list):
            copy_outline(writer, source, item, offset, last)
        else:
            local = source.get_destination_page_number(item)
            assert 0 <= local < len(source.pages)
            last = writer.add_outline_item(item.title, offset + local, parent=parent, fit=fit(item.top))


def source_links(page):
    for entry in page.get("/Annots", []):
        link = entry.get_object()
        yield tuple(map(float, link["/Rect"])), link["/A"]


def study_navigation(study):
    # Use the contents and Section 6 citations, never page offsets in a particular printing.
    refs = {}
    for i, page in enumerate(study.pages):
        refs[i] = {LINKS[str(a["/URI"])] for _, a in source_links(page)
                   if str(a.get("/URI", "")) in LINKS}
    contents, = [i for i, names in refs.items() if names == PAPERS]
    outline = {a.title: study.get_destination_page_number(a)
               for a in study.outline if not isinstance(a, list)}
    first = outline["Ten manuscripts and the claims they support"]
    last = next(i for i in sorted(outline.values()) if i > first)
    summaries = {slug: i for i in range(first, last) for slug in refs[i]}
    assert summaries.keys() == PAPERS, summaries
    return contents, summaries


def add_header(writer, page_number, slug, contents, summary):
    buf = BytesIO()
    c = Canvas(buf, pagesize=(612, 792), invariant=1)
    c.setFillColorRGB(.14, .27, .40)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(75, 754, "FRONTIER 10     /     " + slug[:2])
    c.setFont("Helvetica", 8)
    assert stringWidth(TITLES[slug], "Helvetica", 8) < 213
    c.drawString(164, 754, TITLES[slug])
    c.drawRightString(457, 754, "Study summary")
    c.drawRightString(537, 754, "Back to contents")
    c.setLineWidth(.4)
    c.setStrokeColorRGB(.66, .72, .78)
    c.line(75, 747, 537, 747)
    c.save()
    writer.pages[page_number].merge_page(PdfReader(buf).pages[0])
    for rect, target in [((462, 748, 540, 766), contents), ((386, 748, 459, 766), summary)]:
        writer.add_annotation(page_number, Link(rect=rect, target_page_index=target))


def copy_links(writer, source, offset, starts):
    named = source.named_destinations
    for j, page in enumerate(source.pages):
        for rect, action in source_links(page):
            if action["/S"] == "/URI":
                uri = str(action["/URI"])
                if uri in LINKS:
                    new = Link(rect=rect, target_page_index=starts[LINKS[uri]])
                else:
                    if uri.startswith(REPO + "/"):
                        path = re.fullmatch(r"(?:blob|tree)/" + re.escape(REVISION) + r"/(.+)",
                                            uri[len(REPO) + 1:])
                        if path:
                            assert Path(path[1]).exists(), uri
                        assert "/main/" not in uri, uri
                    new = Link(rect=rect, url=uri)
            else:
                dest = named[str(action["/D"])]
                local = source.get_destination_page_number(dest)
                assert 0 <= local < len(source.pages)
                new = Link(rect=rect, target_page_index=offset + local, fit=fit(dest.top))
            writer.add_annotation(offset + j, new)


def verify(path, starts, contents, summaries):
    reader = PdfReader(path)
    def targets(i):
        for ref in reader.pages[i].get("/Annots", []):
            a = ref.get_object()
            if "/Dest" in a:
                yield reader.get_page_number(a["/Dest"][0].get_object())

    for i in range(len(reader.pages)):
        assert all(0 <= n < len(reader.pages) for n in targets(i))
    assert {starts[k] for k in PAPERS} <= set(targets(contents))
    with pdf.PdfDocument(path) as book:
        checked = 0
        for k, offset in starts.items():
            with pdf.PdfDocument(SOURCES[k]) as source:
                if k != STUDY:
                    assert offset in set(targets(summaries[k]))
                for j, page in enumerate(source):
                    index = offset + j
                    if k != STUDY:
                        assert {contents, summaries[k]} <= set(targets(index))
                    a = book[index].render(scale=.62).to_pil().convert("RGB")
                    b = page.render(scale=.62).to_pil().convert("RGB")
                    rect = (0, 0 if k == STUDY else 39, a.width, a.height)
                    assert a.size == b.size and a.crop(rect).tobytes() == b.crop(rect).tobytes(), (k, j)
                    checked += 1
        assert checked == len(book)
    print(f"{checked} pages verified, including navigation for {len(summaries)} manuscripts.")


def build(output):
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    if output.exists():
        raise SystemExit(f"Choose a new output path. File exists: {output}")
    sources = {k: PdfReader(path) for k, path in SOURCES.items()}
    contents, summaries = study_navigation(sources[STUDY])
    writer = PdfWriter()
    writer.add_metadata({
        "/Title": "Can AI Discover New Mathematics? | Frontier 10",
        "/Subject": "Study and ten mathematical manuscripts | Review edition 1.0, 26 December 2026",
        "/Author": "@shuib420 (experiment) | Mathematical papers generated by GPT agents (OpenAI)",
    })
    writer.page_mode = "/UseOutlines"
    starts = {}
    for k, source in sources.items():
        starts[k] = len(writer.pages)
        for page in source.pages:
            writer.add_page(page, excluded_keys=["/Annots"])
    for k, source in sources.items():
        base = starts[k]
        prefix = "Study   " if k == STUDY else k[:2] + "   "
        head = writer.add_outline_item(prefix + TITLES[k], base, bold=True, is_open=k == STUDY)
        copy_outline(writer, source, source.outline, base, head)
        if k != STUDY:
            for j in range(len(source.pages)):
                add_header(writer, base + j, k, contents, summaries[k])
        copy_links(writer, source, base, starts)
    with output.open("xb") as handle:
        writer.write(handle)
    verify(output, starts, contents, summaries)


if __name__ == "__main__":
    build(Path(sys.argv[1] if len(sys.argv) > 1 else "Frontier-10-Reader.pdf"))
