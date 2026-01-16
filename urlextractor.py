import re
import json
import sys

print("=========================================")
print("Welcome to URL Extractor\n")

# ----------------------
# ARGUMENT CHECKING
# ----------------------
if len(sys.argv) < 2:
    print("Usage: python urlextractor.py <input.txt/.json> [-o <output.txt/.json>]")
    sys.exit()

input_file = sys.argv[1]
output_file = None

# Check if -o flag present
if "-o" in sys.argv:
    try:
        o_index = sys.argv.index("-o")
        output_file = sys.argv[o_index + 1]
    except:
        print("Error: Provide output file after -o")
        sys.exit()

# ----------------------
# READ INPUT FILE
# ----------------------
if input_file.endswith(".txt"):
    with open(input_file, "r") as f:
        text = f.read()

elif input_file.endswith(".json"):
    with open(input_file, "r") as f:
        data = json.load(f)

        if isinstance(data, list):
            text = "\n".join(data)
        else:
            text = str(data)
else:
    print("Invalid Input File")
    sys.exit()

# ----------------------
# URL REGEX
# ----------------------
pattern = r"https?://[a-zA-Z0-9./?&=_%-]+"
urls = re.findall(pattern, text)

# ----------------------
# ALWAYS PRINT OUTPUT
# ----------------------
print("Extracted URLs:\n")
for u in urls:
    print(u)

# ----------------------
# OPTIONAL FILE SAVE
# ----------------------
if output_file:
    if output_file.endswith(".txt"):
        with open(output_file, "w") as f:
            for url in urls:
                f.write(url + "\n")

    elif output_file.endswith(".json"):
        with open(output_file, "w") as f:
            json.dump(urls, f, indent=4)

    else:
        print("\nInvalid Output File Format")
        sys.exit()

    print("\nSaved to:", output_file)

# ----------------------
print("\nExtraction Completed!")
print("Total URLs found:", len(urls))
print("=========================================")
print("Thanks for using URL Extractor")
print("Developed by sudo_0xksh")