{
  description = "Document: LaTeX (default) with a Typst fallback";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = nixpkgs.legacyPackages.${system};
        # Minimal TeX: pdflatex + bibtex, plus only the packages style/doc.sty and
        # main.tex use. Depends on the document template: add a package here for
        # each "File `x.sty' not found" in build/main.log.
        tex = pkgs.texliveBasic.withPackages (ps: with ps; [
          latexmk
          geometry microtype enumitem natbib ieeetran hyperref url
          libertinus libertinus-type1 libertinus-fonts fontaxes mweights xkeyval
        ]);
      in
      {
        devShells.default = pkgs.mkShell {
          packages = [ tex pkgs.typst pkgs.python3 pkgs.gnumake ];
        };
      });
}
