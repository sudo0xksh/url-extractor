# 🔗🔥 URL Extractor 🔥🔗

URL Extractor is a simple Python CLI tool that scans text and JSON files
and aggressively pulls out every URL it can find using regex 🐕‍🦺🔍

If a file looks boring, this tool will prove you wrong.

---

## 👀 Overview

Logs, responses, configs, dumps — they all look harmless 😇  
But deep inside, URLs are hiding 👀🌐

URL Extractor reads input files and extracts all HTTP and HTTPS URLs
so you don’t have to manually search, scroll, or regret opening the file.

---

## 🚀 Features

- Supports input files in .txt and .json format 📂  
- Extracts all HTTP and HTTPS URLs 🔗  
- Always prints extracted URLs to terminal 🖥️  
- Optional output saving using -o flag 💾  
- Supports output formats .txt and .json  
- Simple, fast, and beginner-friendly ⚡  

---

## ⚙️ How It Works

The tool reads the input file, converts everything into plain text,
and applies a URL-focused regex pattern.

Anything that looks like a URL gets caught.
Anything that doesn’t gets ignored.

No smart guesses.
Just clean extraction.

---

## 🧪 Usage

Run the extractor by providing an input file  
python urlextractor.py input.txt

You can also use a JSON file as input  
python urlextractor.py input.json

To save the extracted URLs to a file, use the -o flag  
python urlextractor.py input.txt -o output.txt

Or save them in JSON format  
python urlextractor.py input.json -o output.json

The tool will always print results to the terminal first 😎
If you can extract them fast,
you’re already ahead 🔥
