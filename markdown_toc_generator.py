import argparse, re
def anchor(text):
    text = re.sub(r"[^\w\- ]", "", text.lower())
    return text.replace(" ", "-")
def generate_toc(markdown, min_depth=2, max_depth=3):
    lines, in_fence = [], False
    for line in markdown.splitlines():
        if line.strip().startswith("```"): in_fence = not in_fence; continue
        if in_fence: continue
        m = re.match(r"^(#{1,6})\s+(.+?)\s*#*$", line)
        if not m: continue
        depth, title = len(m.group(1)), m.group(2).strip()
        if min_depth <= depth <= max_depth:
            lines.append("  " * (depth - min_depth) + f"- [{title}](#{anchor(title)})")
    return "\n".join(lines)
def main(argv=None):
    p = argparse.ArgumentParser(description="Generate Markdown table of contents")
    p.add_argument("input"); p.add_argument("--min-depth", type=int, default=2); p.add_argument("--max-depth", type=int, default=3)
    a = p.parse_args(argv)
    print(generate_toc(open(a.input, encoding="utf-8").read(), a.min_depth, a.max_depth)); return 0
if __name__ == "__main__": raise SystemExit(main())
