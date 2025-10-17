#!/usr/bin/env python3
from PyPDF2 import PdfReader, PdfWriter
from pathlib import Path
import argparse, sys

def protect_pdf(input_path, output_path, password, overwrite=False):
    if not input_path.exists(): raise FileNotFoundError(f"Input file not found: {input_path}")
    if output_path.exists() and not overwrite: raise FileExistsError(f"Output file already exists: {output_path}")
    reader, writer = PdfReader(str(input_path)), PdfWriter()
    for p in reader.pages: writer.add_page(p)
    writer.encrypt(password)
    with open(output_path, "wb") as f: writer.write(f)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("input_pdf"), p.add_argument("output_pdf"), p.add_argument("password")
    p.add_argument("--overwrite", action="store_true")
    a = p.parse_args()
    try:
        protect_pdf(Path(a.input_pdf), Path(a.output_pdf), a.password, a.overwrite)
        print(f"Success: '{Path(a.output_pdf).name}' created and protected with the provided password.")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)

if __name__ == "__main__": main()

