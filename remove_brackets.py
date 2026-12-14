import regex as re
import os

print("This script removes stray angle brackets (< or >) from words in an HOCR file to prevent processing errors.")
dir = input("Enter directory path:    ")
contents = os.listdir(dir)

pattern = r"(?<=<span class='ocrx_word'[^>]*>[^<>]*)[<>](?=[^<>]*</span>)"
replace = ""

for filename in contents:
    corrected_lines = []

    if filename.endswith(".hocr"):
        with open(os.path.join(dir, filename), "r") as hocr:
            lines = hocr.readlines()

            for line in lines:
                line = re.sub(pattern, replace, line)
                corrected_lines.append(line)

        with open(os.path.join(dir, filename), "w") as hocr:
            hocr.writelines(corrected_lines)

        print(f"Processed {filename} successfully.")

print("Process complete!")
print("Press enter to exit...")
input()