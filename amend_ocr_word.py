import os

print("This script changes an incorrect 'ocr_word' to the correct 'ocrx_word' in an HOCR file to prevent processing errors.")
dir = input("Enter directory path:    ")
contents = os.listdir(dir)

for filename in contents:
    corrected_lines = []

    if filename.endswith(".hocr"):
        with open(os.path.join(dir, filename), "r") as hocr:
            lines = hocr.readlines()

            for line in lines:
                line = line.replace("ocr_word", "ocrx_word")
                corrected_lines.append(line)

        with open(os.path.join(dir, filename), "w") as hocr:
            hocr.writelines(corrected_lines)

        print(f"Processed {filename} successfully.")

print("Process complete!")
print("Press enter to exit...")
input()