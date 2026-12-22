"""A very small Markdown to HTML converter."""
import html
import re

LINK = re.compile(r"\[([^\[\]]+)\]\(([^()\s]+)\)")
BOLD = re.compile(r"\*\*(.+?)\*\*")
CODE = re.compile(r"`([^`]+)`")


def _links(text):
    while True:
        m = LINK.search(text)
        if not m:
            return text
        a = '<a href="%s">%s</a>' % (m.group(2), m.group(1))
        text = text[: m.start()] + a + text[m.end():]


def _inline(text):
    text = html.escape(text, quote=False)
    text = CODE.sub(r"<code>\1</code>", text)
    text = _links(text)
    return BOLD.sub(r"<strong>\1</strong>", text)


def _slug(title, used):
    base = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    slug, n = base, 1
    while slug in used:
        n += 1
        slug = "%s-%d" % (base, n)
    used.append(slug)
    return slug


def convert(source):
    out, para, used = [], [], []

    def flush():
        if para:
            out.append("<p>%s</p>" % _inline(" ".join(para)))
            para.clear()

    for line in source.splitlines():
        if line.startswith("#"):
            flush()
            level = len(line) - len(line.lstrip("#"))
            title = line[level:].strip()
            out.append('<h%d id="%s">%s</h%d>' % (level, _slug(title, used), _inline(title), level))
        elif not line.strip():
            flush()
        else:
            para.append(line.strip())
    flush()
    return "\n".join(out)
