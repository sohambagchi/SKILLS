#!/usr/bin/env python3
"""Minimal Typst <-> LaTeX converter for plain formatted prose.

    convert.py SRC DST      direction comes from the extensions (.typ / .tex)

Only the body is converted (typ: after the `#show:` line; tex: inside the
document environment). If DST exists its preamble is kept, so preamble edits
are never overwritten. Handled: headings, bold, italic, monospace, citations,
bare URLs, lists, comments, quotes, a few macros, bibliography, and inline
math symbol names. Anything else passes through verbatim.

Figures can't be converted, so each side carries the other's code untouched:
    // typst-only  ...  // end typst-only    Typst lines kept as `%typ: ` comments in LaTeX
    // tex: <latex>                          a LaTeX line, ending in `% tex-only` there
and `@fig-x` <-> `Figure~\\ref{fig-x}`.
"""
import re
import sys
from pathlib import Path

# --- Depends on the document template: keep in step with style/doc.{sty,typ}. ---
# typst function -> latex command (single or multi bracket-arg macros). Add each
# macro the style defines on both sides; one defined on one side only stays verbatim.
MACROS = {"footnote": "footnote", "doctitle": "doctitle", "docauthor": "docauthor",
          "underline": "underline", "smallcaps": "textsc", "strong": "textbf", "emph": "textit"}
DEFAULT = {  # (preamble, postamble) when DST does not exist yet
    ".typ": ('#import "style/doc.typ": *\n#show: doc\n', ""),
    ".tex": ("\\documentclass[10pt]{article}\n\\usepackage{style/doc}\n\n"
             "\\begin{document}\n", "\\end{document}\n"),
}
# --- End of the template-dependent part. ---

RMACROS = {v: k for k, v in MACROS.items() if k not in ("strong", "emph")}
SECTIONS = ["section", "subsection", "subsubsection", "paragraph"]
# typst math name -> latex command name, where they differ
MATH = {"arrow.r": "rightarrow", "arrow.l": "leftarrow", "arrow.l.r": "leftrightarrow",
        "arrow.r.double": "Rightarrow", "lt.eq": "leq", "gt.eq": "geq",
        "eq.not": "neq", "dots.h": "ldots", "dot": "cdot", "infinity": "infty"}
RMATH = {v: k for k, v in MATH.items()}


class Stash:
    """Swap converted fragments out for inert tokens so later passes skip them."""
    def __init__(self):
        self.items = []

    def put(self, s):
        self.items.append(s)
        return f"\x00{len(self.items) - 1}\x00"

    def restore(self, s):
        while "\x00" in s:
            s = re.sub(r"\x00(\d+)\x00", lambda m: self.items[int(m[1])], s)
        return s


def close(s, i, o, c):
    """Index of the bracket matching s[i] == o, skipping backslash escapes."""
    depth, j = 0, i
    while j < len(s):
        if s[j] == "\\":
            j += 2
            continue
        depth += (s[j] == o) - (s[j] == c)
        if depth == 0:
            return j
        j += 1
    return -1


def calls(s, head, o, c, fn):
    """Replace `head` followed by one or more balanced o...c args with fn(match, args)."""
    out, pos, rx = [], 0, re.compile(head + re.escape(o))
    while m := rx.search(s, pos):
        args, j = [], m.end() - 1
        while j < len(s) and s[j] == o and (k := close(s, j, o, c)) >= 0:
            args.append(s[j + 1:k])
            j = k + 1
        if not args:
            out.append(s[pos:m.end()])
            pos = m.end()
            continue
        out += [s[pos:m.start()], fn(m, args)]
        pos = j
    return "".join(out) + s[pos:]


def para(rx):  # inline span that may wrap lines but not cross a blank line
    return rx.replace("BODY", r"((?:[^DELIM\n]|\n(?![ \t]*\n))+?)")


# ---------------------------------------------------------------- typst -> latex

def tex_escape(s):
    return re.sub(r"[\\{}_%&#$~^]", lambda m: {"\\": r"\textbackslash{}", "~": r"\textasciitilde{}",
                                               "^": r"\textasciicircum{}"}.get(m[0], "\\" + m[0]), s)


def typ2tex(s):
    st = Stash()
    s = re.sub(r"^[ \t]*// typst-only[ \t]*\n.*?^[ \t]*// end typst-only[ \t]*$",
               lambda m: st.put("\n".join(("%typ: " + l).rstrip() for l in m[0].split("\n"))), s, flags=re.M | re.S)
    s = re.sub(r"^[ \t]*// tex: ?(.*)$", lambda m: st.put(m[1] + " % tex-only"), s, flags=re.M)
    s = re.sub(r"(?<![\w\\])@(fig-[\w-]+)", lambda m: st.put(r"Figure~\ref{%s}" % m[1]), s)
    s = re.sub(r"/\*(.*?)\*/", lambda m: st.put(re.sub(r"^", "%", m[1], flags=re.M)), s, flags=re.S)
    s = re.sub(r"(?<![:\\])//(.*)$", lambda m: st.put("%" + m[1]), s, flags=re.M)
    s = re.sub(r"`([^`]*)`", lambda m: st.put(r"\texttt{%s}" % tex_escape(m[1])), s)
    s = re.sub(r"(?<!\\)\$(.+?)(?<!\\)\$", lambda m: st.put("$%s$" % re.sub(
        r"\b[A-Za-z]{2,}(?:\.[A-Za-z]+)*\b", lambda n: "\\" + MATH.get(n[0], n[0]) + " ", m[1])
        .replace(" }", "}").replace("  ", " ").strip()), s)
    s = re.sub(r"https?://[^\s<>\[\]()\"]*[^\s<>\[\]()\".,;:]", lambda m: st.put(r"\url{%s}" % m[0]), s)
    s = re.sub(r"\\(?=[ \t]*$)", lambda m: st.put(r"\\"), s, flags=re.M)
    s = re.sub(r"\\(.)", lambda m: st.put({"#": r"\#", "$": r"\$", "_": r"\_", "%": r"\%", "&": r"\&",
                                           "\\": r"\textbackslash{}", "~": r"\textasciitilde{}"}
                                          .get(m[1], m[1])), s)
    s = re.sub(r'#bibliography\("([^"]+?)(?:\.bib)?"[^)]*\)',
               lambda m: st.put(r"\bibliography{%s}" % m[1]), s)
    key = r"[\w:-]+(?:\.[\w:-]+)*"
    s = re.sub(rf"(?<![\w\\])@{key}(?:[ \t]+@{key})*",
               lambda m: st.put(r"\cite{%s}" % ",".join(re.findall(rf"@({key})", m[0]))), s)
    s = s.replace("%", r"\%").replace("&", r"\&")

    def fmt(s):
        s = calls(s, r"#(%s)\b" % "|".join(MACROS), "[", "]", lambda m, a: st.put(
            "\\" + MACROS[m[1]] + "".join("{%s}" % fmt(x) for x in a)))
        s = re.sub(para(r"(?<![^\W_*])\*(?=\S)BODY(?<=\S)\*(?![^\W_])").replace("DELIM", "*"),
                   r"\\textbf{\1}", s)
        s = re.sub(para(r"(?<![^\W_])_(?=\S)BODY(?<=\S)_(?![^\W_])").replace("DELIM", "_"),
                   r"\\textit{\1}", s)
        s = re.sub(r'"([^"\n]*)"', r"``\1''", s)
        return s.replace("_", r"\_")

    s = fmt(s)

    out, stack, blank = [], [], []  # stack of (indent, env)

    def end(n=0):
        while len(stack) > n:
            out.append("  " * (len(stack) - 1) + "\\end{%s}" % stack.pop()[1])

    for line in s.split("\n"):
        ind = len(line) - len(line.lstrip())
        if stack and not line.strip():
            blank.append(line)
            continue
        if m := re.match(r"^(\s*)([-+]|\d+\.) (.*)$", line):
            env = "itemize" if m[2] == "-" else "enumerate"
            while stack and (stack[-1][0] > ind or (stack[-1][0] == ind and stack[-1][1] != env)):
                end(len(stack) - 1)
            out += blank
            blank = []
            if not stack or stack[-1][0] < ind:
                out.append("  " * len(stack) + "\\begin{%s}" % env)
                stack.append((ind, env))
            out.append("  " * len(stack) + "\\item " + m[3])
            continue
        if stack and ind > stack[-1][0]:
            out += blank + [line]
            blank = []
            continue
        end()
        out += blank
        blank = []
        if m := re.match(r"^(=+)\s+(.*)$", line):
            line = "\\%s{%s}" % (SECTIONS[min(len(m[1]), 4) - 1], m[2])
        out.append(line)
    end()
    return st.restore("\n".join(out + blank))


# ---------------------------------------------------------------- latex -> typst

def tex2typ(s):
    st = Stash()
    s = re.sub(r"^%typ: ?(.*)$", lambda m: st.put(m[1]), s, flags=re.M)
    s = re.sub(r"^(.*?) % tex-only[ \t]*$", lambda m: st.put("// tex: " + m[1]), s, flags=re.M)
    s = calls(s, r"Figure~\\ref", "{", "}", lambda m, a: st.put("@" + a[0]))
    s = re.sub(r"(?<!\\)%(.*)$", lambda m: st.put("//" + m[1]), s, flags=re.M)
    s = calls(s, r"\\texttt", "{", "}", lambda m, a: st.put("`%s`" % re.sub(
        r"\\textbackslash\{\}|\\textasciitilde\{\}|\\textasciicircum\{\}|\\(.)",
        lambda n: n[1] or {"b": "\\", "t": "~", "c": "^"}[n[0][5]], a[0])))
    s = calls(s, r"\\url", "{", "}", lambda m, a: st.put(a[0]))
    s = re.sub(r"(?<!\\)\$(.+?)(?<!\\)\$", lambda m: st.put("$%s$" % re.sub(
        r"\\([A-Za-z]+) ?", lambda n: RMATH.get(n[1], n[1]) + " ", m[1]).strip()), s)
    s = re.sub(r"\\\\", lambda m: st.put("\\"), s)
    s = re.sub(r"\\textbackslash\{\}|\\textasciitilde\{\}|\\([%&#$_{}])",
               lambda m: st.put({"#": r"\#", "$": r"\$", "_": r"\_"}.get(m[1], m[1]) if m[1]
                                else "\\\\" if "back" in m[0] else "\\~"), s)
    s = calls(s, r"\\cite[pt]?", "{", "}", lambda m, a: st.put(
        " ".join("@" + k.strip() for k in a[0].split(","))))
    s = calls(s, r"\\bibliography", "{", "}", lambda m, a: st.put('#bibliography("%s.bib")' % a[0]))
    s = re.sub(r"``(.*?)''", r'"\1"', s, flags=re.S)
    s = re.sub(r"`([^`'\n]*)'", r"'\1'", s)
    s = re.sub(r"[*_@<`#$]", r"\\\g<0>", s)
    s = re.sub(r"^(\s*)(=|[-+](?=\s))", r"\1\\\2", s, flags=re.M)

    def fmt(s):
        def cmd(m, a):
            name, body = m[1], fmt(a[0])
            if name in SECTIONS:
                return "=" * (SECTIONS.index(name) + 1) + " " + body
            if name in RMACROS:
                return "#%s%s" % (RMACROS[name], "".join("[%s]" % fmt(x) for x in a))
            mark = "*" if name == "textbf" else "_"
            nxt = s[m.end() + len(a[0]) + 1: m.end() + len(a[0]) + 2]  # char after the arg
            if re.match(r"\w", nxt) or body != body.strip():
                return "#%s[%s]" % ("strong" if mark == "*" else "emph", body)
            return st.put(mark + body + mark)
        names = "|".join(SECTIONS + list(RMACROS) + ["textbf", "textit", "emph"])
        return calls(s, r"\\(%s)\*?" % names, "{", "}", cmd)

    s = fmt(s)

    out, stack = [], []
    for line in s.split("\n"):
        if m := re.match(r"\s*\\begin\{(itemize|enumerate)\}\s*$", line):
            stack.append("-" if m[1] == "itemize" else "+")
        elif re.match(r"\s*\\end\{(itemize|enumerate)\}\s*$", line):
            stack.pop()
        elif stack and (m := re.match(r"\s*\\item\s*(.*)$", line)):
            out.append("  " * (len(stack) - 1) + stack[-1] + " " + m[1])
        elif stack and line.strip():
            out.append("  " * len(stack) + line.strip())
        else:
            out.append(line)
    return st.restore("\n".join(out))


# ---------------------------------------------------------------- driver

def split(text, ext):
    """(preamble, body, postamble)"""
    if ext == ".typ":
        m = re.search(r"^#show:.*\n?", text, re.M)
        return (text[:m.end()], text[m.end():], "") if m else ("", text, "")
    a, b = text.find("\\begin{document}"), text.rfind("\\end{document}")
    if a < 0:
        return "", text, ""
    a = text.find("\n", a) + 1 or len(text)
    b = b if b >= a else len(text)
    return text[:a], text[a:b], text[b:]


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, dst = map(Path, sys.argv[1:])
    exts = (src.suffix, dst.suffix)
    if exts not in ((".typ", ".tex"), (".tex", ".typ")):
        sys.exit("convert.py: need one .typ and one .tex file")
    _, body, _ = split(src.read_text(), src.suffix)
    body = (typ2tex if src.suffix == ".typ" else tex2typ)(body)
    if dst.exists():
        pre, _, post = split(dst.read_text(), dst.suffix)
    else:
        pre, post = DEFAULT[dst.suffix]
    if post and not body.endswith("\n"):
        body += "\n"
    dst.write_text(pre + body + post)


if __name__ == "__main__":
    main()
