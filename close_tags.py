import os

print("This script adds on the closing body and html tags in an HOCR file to prevent processing errors.")
dir = input("Enter directory path:    ")
contents = os.listdir(dir)

for filename in contents:
    corrected_lines = []

    if filename.endswith(".hocr"):
        with open(os.path.join(dir, filename), "a") as hocr:
            hocr.write("\n    </body>\n")
            hocr.write("</html>\n")

        print(f"Processed {filename} successfully.")

print("Process complete!")
print("Press enter to exit...")
input()