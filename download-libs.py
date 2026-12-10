#!/usr/bin/env python3
"""Optional helper: downloads core JS libraries locally into ./libs/ and updates src/libs-config.js
so PDF Studio Pro works 100% offline even on its very first load (or on GitHub Pages without CDN)."""
import os, urllib.request

os.makedirs("libs", exist_ok=True)
targets = {
    "pdf-lib.min.js": "https://cdn.jsdelivr.net/npm/pdf-lib@1.17.1/dist/pdf-lib.min.js",
    "pdf.min.js": "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js",
    "pdf.worker.min.js": "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js",
    "jszip.min.js": "https://cdn.jsdelivr.net/npm/jszip@3.10.1/dist/jszip.min.js",
}

for fname, url in targets.items():
    dest = os.path.join("libs", fname)
    print(f"Downloading {fname} ...")
    urllib.request.urlretrieve(url, dest)
    print(f"  Saved {dest} ({os.path.getsize(dest) // 1024} KB)")

config_js = '''// Switched to local ./libs/ by download-libs.py
export const LIBS = {
  pdfLib: './libs/pdf-lib.min.js',
  pdfJs: './libs/pdf.min.js',
  pdfWorker: './libs/pdf.worker.min.js',
  jsZip: './libs/jszip.min.js',
  cantooEsm: 'https://cdn.jsdelivr.net/npm/@cantoo/pdf-lib@2.11.1/+esm',
  tesseract: 'https://cdn.jsdelivr.net/npm/tesseract.js@5/dist/tesseract.min.js'
};
'''
with open(os.path.join("src", "libs-config.js"), "w", encoding="utf-8") as f:
    f.write(config_js)

print("\nDone! Core libraries ab local ./libs/ se load hongi.")
