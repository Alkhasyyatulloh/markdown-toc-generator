# markdown-toc-generator

Generate a linked table of contents from Markdown headings (GitHub anchors).

## Features
- GitHub-style anchor slugs
- Configurable heading depth range
- Skips headings inside code fences
- No external dependencies

## Usage

```bash
python3 markdown_toc_generator.py README.md --max-depth 3
python3 markdown_toc_generator.py --help
```

## Tests

```bash
python3 -m unittest test_markdown_toc_generator -v
```

## License

MIT
