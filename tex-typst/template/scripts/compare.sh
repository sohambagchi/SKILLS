#!/usr/bin/env bash
# Times cold builds of <main>.tex (latexmk) and <main>.typ (typst).
# Usage: scripts/compare.sh [runs] [main]   (defaults: 3 runs, main)
#
# Each run starts from an empty output directory so latexmk can't reuse
# aux/bbl files from an earlier build; typst keeps no state between runs anyway.
# The LaTeX timing leaves out rendering the Typst figures to PDF (`make figs`
# does that first); the Typst timing includes them.
# Run it inside the dev shell: the nix startup cost would otherwise dominate.
set -euo pipefail

runs=${1:-3}
main=${2:-main}
out=build/compare

now() { date +%s%N; }

# Prints the wall-clock milliseconds taken by the command, hiding its output
# unless it fails.
time_ms() {
	local log start end
	log=$(mktemp)
	start=$(now)
	if ! "$@" >"$log" 2>&1; then
		cat "$log" >&2; rm -f "$log"
		echo "failed: $*" >&2; exit 1
	fi
	end=$(now)
	rm -f "$log"
	echo $(( (end - start) / 1000000 ))
}

build_tex() {
	rm -rf "$out/tex"
	latexmk -pdf -interaction=nonstopmode -outdir="$out/tex" "$main.tex"
}

build_typ() {
	rm -rf "$out/typ"
	mkdir -p "$out/typ"
	typst compile "$main.typ" "$out/typ/$main.pdf"
}

tex_times=() typ_times=()
for ((i = 1; i <= runs; i++)); do
	tex_times+=("$(time_ms build_tex)")
	typ_times+=("$(time_ms build_typ)")
	printf 'run %d/%d: latex %6d ms   typst %6d ms\n' "$i" "$runs" "${tex_times[-1]}" "${typ_times[-1]}"
done

summary() {
	printf '%s\n' "$@" | sort -n | awk '
		{ t[NR] = $1; sum += $1 }
		END { printf "min %6d ms   mean %6d ms   max %6d ms", t[1], sum / NR, t[NR] }'
}

tex_mean=$(printf '%s\n' "${tex_times[@]}" | awk '{ s += $1 } END { print s / NR }')
typ_mean=$(printf '%s\n' "${typ_times[@]}" | awk '{ s += $1 } END { print s / NR }')

echo
echo "latex (latexmk, cold): $(summary "${tex_times[@]}")"
echo "typst (cold):          $(summary "${typ_times[@]}")"
awk -v a="$tex_mean" -v b="$typ_mean" 'BEGIN {
	if (b > 0) printf "typst is %.1fx %s than latex (by mean)\n", (a > b ? a / b : b / a), (a > b ? "faster" : "slower")
}'
echo "PDFs: $out/tex/$main.pdf  $out/typ/$main.pdf"
