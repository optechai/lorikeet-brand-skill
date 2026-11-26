#!/usr/bin/env python3
"""Typographic quotes for rendered copy: straight ' and " become ’ ‘ “ ”. Used by render steps and check.py.
  python3 smartquotes.py file.html   # rewrites text nodes in place (never tags, attributes, <script>, <style>)"""
import re, sys

def smart(t):
    t = re.sub(r"(\w)'(\w)", "\\1\u2019\\2", t)            # don't, customers'
    t = re.sub(r"(^|[\s(\[{\u2014-])'", "\\1\u2018", t)       # opening single
    t = t.replace("'", "\u2019")                              # closing single / trailing apostrophe
    t = re.sub(r'(^|[\s(\[{\u2014-])"', "\\1\u201c", t)       # opening double
    return t.replace('"', "\u201d")

def html(s):
    out, pos = [], 0
    for m in re.finditer(r'<script\b.*?</script>|<style\b.*?</style>|<[^>]+>', s, re.S | re.I):
        out.append(smart(s[pos:m.start()])); out.append(m.group(0)); pos = m.end()
    out.append(smart(s[pos:])); return "".join(out)

if __name__ == "__main__":
    for f in sys.argv[1:]:
        s = open(f).read(); n = html(s)
        if n != s: open(f, "w").write(n); print("smart quotes:", f)
