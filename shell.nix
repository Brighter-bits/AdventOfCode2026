{ pkgs ? import <nixpkgs> { config.allowUnfree = true; } }:

pkgs.mkShell {
  packages = with pkgs; [
    # Python with the usual CTF libs
    (python3.withPackages (ps: with ps; [
      pip z3-solver
    ]))
  ];
}
