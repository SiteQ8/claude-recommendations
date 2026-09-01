# claude.ai recommendations

A practical, opinionated guide to getting real work done with [claude.ai](https://claude.ai), written by [Ali AlEnezi](https://github.com/SiteQ8).

**Read it here: https://siteq8.github.io/claude-recommendations/**

Two collections so far:

- **Getting the most out of claude.ai** — eighteen recommendations on Projects, models, artifacts, tools, and the habits that lift the output.
- **claude.ai for cybersecurity and GRC work** — twelve recommendations from a security lead, with the guardrails that keep sensitive data out of the chat.

## How it is built

Each collection is a markdown file in [`content/`](content/). A small generator, [`build.py`](build.py), renders every file to a clean HTML page and builds the landing index, using one shared stylesheet. The markdown is the source of truth.

```
python3 build.py
```

Zero framework. The only build dependency is the `markdown` package (`pip install markdown`).

## Contributing

Fix a typo, sharpen a recommendation, or add a collection: edit the markdown in `content/`, run `python3 build.py`, and open a pull request. Every page has an "Improve this page" link that takes you straight to its source.

## License

MIT.
