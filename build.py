#!/usr/bin/env python3
"""Build the claude.ai recommendations site from the markdown in content/.

Each collection is a markdown file. This renders every collection to a clean HTML
page and builds the landing index that links them, using a shared stylesheet. The
markdown stays the source of truth, so anyone can edit a page and rebuild.

    python3 build.py
"""
import html
import os
import re

import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "SiteQ8/claude-recommendations"
AUTHOR = "Ali AlEnezi"

# order, slug, source file, emoji, title, one line description
PAGES = [
    {"slug": "getting-the-most-from-claude-ai",
     "file": "getting-the-most-from-claude-ai.md",
     "emoji": "\U0001F9ED",
     "title": "Getting the most out of claude.ai",
     "desc": "Eighteen recommendations for turning claude.ai from a chat box into a reliable partner for real work: Projects, models, artifacts, tools, and the habits that lift the output."},
    {"slug": "claude-ai-for-cybersecurity",
     "file": "claude-ai-for-cybersecurity.md",
     "emoji": "\U0001F6E1\uFE0F",
     "title": "claude.ai for cybersecurity and GRC work",
     "desc": "Twelve recommendations from a security lead: framework Projects, policy drafting and review, threat modeling, detection logic, and the guardrails that keep sensitive data out of the chat."},
]

SITE_TITLE = "claude.ai recommendations"
SITE_TAGLINE = "A practical, opinionated guide to getting real work done with claude.ai."


def md_body(path):
    text = open(path, encoding="utf-8").read()
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    # style the leading number in each tip heading: "<h2>1. Foo" -> accent number
    body = re.sub(r"<h2>(\d+)\.\s*", r'<h2><span class="n">\1.</span> ', body)
    return body


def head(title, desc, css, canonical):
    return (
        "<!doctype html>\n<html lang=\"en\"><head>\n"
        "<meta charset=\"utf-8\">\n<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        "<title>" + esc(title) + "</title>\n"
        "<meta name=\"description\" content=\"" + esc(desc) + "\">\n"
        "<meta property=\"og:title\" content=\"" + esc(title) + "\">\n"
        "<meta property=\"og:description\" content=\"" + esc(desc) + "\">\n"
        "<meta property=\"og:type\" content=\"website\">\n"
        "<meta name=\"twitter:card\" content=\"summary\">\n"
        "<link rel=\"preconnect\" href=\"https://fonts.googleapis.com\">\n"
        "<link rel=\"preconnect\" href=\"https://fonts.gstatic.com\" crossorigin>\n"
        "<link href=\"https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600&display=swap\" rel=\"stylesheet\">\n"
        "<link rel=\"stylesheet\" href=\"" + css + "\">\n"
        "</head>\n<body>\n"
    )


def topbar(home, extra_links):
    links = "".join('<a href="' + href + '">' + esc(text) + "</a>" for text, href in extra_links)
    return ('<div class="topbar"><div class="wrap">'
            '<a class="site" href="' + home + '">' + esc(SITE_TITLE) + "</a>"
            '<nav class="topnav">' + links + "</nav></div></div>\n")


def esc(s):
    return html.escape(str(s))


def build_page(page):
    body = md_body(os.path.join(HERE, "content", page["file"]))
    canonical = "https://siteq8.github.io/claude-recommendations/content/" + page["slug"] + ".html"
    edit = "https://github.com/" + REPO + "/edit/main/content/" + page["file"]
    out = head(page["title"], page["desc"], "../style.css", canonical)
    out += topbar("../", [("All recommendations", "../"), ("GitHub", "https://github.com/" + REPO)])
    out += '<main class="wrap prose">\n'
    out += "<h1>" + esc(page["title"]) + "</h1>\n"
    out += ('<div class="byline">By <a href="https://github.com/SiteQ8">' + esc(AUTHOR)
            + '</a><span class="dot"></span>' + str(count_tips(page)) + " recommendations"
            + '<span class="dot"></span><a href="../">more collections</a></div>\n')
    out += body + "\n"
    out += ('<div class="pagefoot"><div class="row">'
            '<span class="grow">These are recommendations, not rules. Take what fits your work and leave the rest.</span>'
            '</div><div class="row" style="margin-top:12px">'
            '<a href="../">&larr; All recommendations</a>'
            '<span class="dot" style="background:var(--line2);width:3px;height:3px;border-radius:50%"></span>'
            '<a href="' + edit + '">Improve this page</a></div></div>\n')
    out += "</main>\n"
    out += site_footer()
    out += "</body></html>\n"
    with open(os.path.join(HERE, "content", page["slug"] + ".html"), "w", encoding="utf-8") as fh:
        fh.write(out)


def count_tips(page):
    text = open(os.path.join(HERE, "content", page["file"]), encoding="utf-8").read()
    return len(re.findall(r"^## \d+\.", text, re.M))


def build_index():
    desc = "Practical recommendations for getting the most out of claude.ai, from a security engineer who uses it every day. Projects, models, artifacts, prompting, and a collection for cybersecurity and GRC work."
    out = head(SITE_TITLE + " | by " + AUTHOR, desc, "style.css", "https://siteq8.github.io/claude-recommendations/")
    out += topbar("./", [("GitHub", "https://github.com/" + REPO)])
    out += '<main class="wrap">\n<section class="hero">\n'
    out += '<span class="kicker">Field notes</span>\n'
    out += "<h1>" + esc(SITE_TITLE) + "</h1>\n"
    out += '<p class="lede">' + esc(SITE_TAGLINE) + " The features that matter, the habits that lift the output, and a collection tuned for cybersecurity and GRC. Written by <a href=\"https://github.com/SiteQ8\">" + esc(AUTHOR) + "</a>, who uses claude.ai every day to build and defend.</p>\n"
    out += "</section>\n"
    out += '<section class="cards">\n'
    for p in PAGES:
        out += ('<a class="card" href="content/' + p["slug"] + '.html">'
                '<span class="emoji">' + p["emoji"] + "</span>"
                "<h3>" + esc(p["title"]) + "</h3>"
                "<p>" + esc(p["desc"]) + "</p>"
                '<span class="go">' + str(count_tips(p)) + " recommendations &rarr;</span>"
                "</a>\n")
    out += "</section>\n</main>\n"
    out += site_footer()
    out += "</body></html>\n"
    with open(os.path.join(HERE, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(out)


def site_footer():
    return ('<footer class="sitefoot"><div class="wrap">'
            '<span>Open source. <a href="https://github.com/' + REPO + '">Contribute on GitHub</a>.</span>'
            '<span>By <a href="https://github.com/SiteQ8">' + esc(AUTHOR) + '</a> &middot; <a href="https://3li.info">3li.info</a></span>'
            "</div></footer>\n")


def build():
    for p in PAGES:
        build_page(p)
    build_index()
    total = sum(count_tips(p) for p in PAGES)
    print("built index.html and", len(PAGES), "pages,", total, "recommendations total")


if __name__ == "__main__":
    build()
