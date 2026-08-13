#!/usr/bin/env python3

import argparse
from pathlib import Path


STYLE = """<style>
* { box-sizing: border-box; }

html, body {
    margin: 0;
    padding: 0;
    background: #1e1e1e;
    color: #d4d4d4;
    font: 13px/1.1 Arial, Helvetica, sans-serif;
}

body {
    padding: 12px 16px;
}

h1 {
    margin: 0 0 12px;
    padding-bottom: 8px;
    color: #fff;
    font-size: 18px;
    font-weight: 600;
    border-bottom: 1px solid #3a3a3a;
}

dl {
    margin: 0 0 2px 14px;
}

dt {
    margin: 0;
    padding: 1px 0;
}

h3 {
    margin: 5px 0 2px;
    padding: 3px 7px;
    color: #e0e0e0;
    background: #292929;
    border-left: 3px solid #5b8def;
    font-size: 13px;
    font-weight: 600;
}

a {
    display: inline-block;
    padding: 2px 5px;
    color: #8ab4f8;
    text-decoration: none;
    border-radius: 3px;
}

a:hover {
    color: #fff;
    background: #333;
}

dd {
    margin: 0 0 2px 24px;
    color: #888;
    font-size: 11px;
}
</style>
"""


def apply_style(input_file: Path, output_file: Path) -> None:
    html = input_file.read_text(encoding="utf-8")

    # Evita inserir o estilo novamente.
    if "<style>" in html.lower():
        print("Aviso: o arquivo já possui um <style>. Nenhuma alteração feita.")
        return

    meta = '<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">'

    if meta not in html:
        raise ValueError(
            "Não foi encontrada a tag META esperada no arquivo de bookmarks."
        )

    html = html.replace(meta, meta + "\n" + STYLE, 1)

    output_file.write_text(html, encoding="utf-8")

    print(f"Arquivo original : {input_file}")
    print(f"Arquivo gerado   : {output_file}")


def main():
    parser = argparse.ArgumentParser(
        description="Aplica um tema escuro compacto a arquivos HTML de bookmarks."
    )

    parser.add_argument(
        "arquivo",
        type=Path,
        help="Arquivo HTML de bookmarks",
    )

    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Arquivo de saída",
    )

    args = parser.parse_args()

    input_file = args.arquivo

    if not input_file.is_file():
        parser.error(f"Arquivo não encontrado: {input_file}")

    if args.output:
        output_file = args.output
    else:
        output_file = input_file.with_name(
            f"{input_file.stem}-dark{input_file.suffix}"
        )

    apply_style(input_file, output_file)


if __name__ == "__main__":
    main()
