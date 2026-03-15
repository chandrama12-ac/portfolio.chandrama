import os
import glob
from PIL import Image

image_dir = r"c:\Users\hp\Desktop\port\assets\images"
html_file = r"c:\Users\hp\Desktop\port\index.html"

# Convert all JPG files to PNG
for filepath in glob.glob(os.path.join(image_dir, "*.jpg")) + glob.glob(os.path.join(image_dir, "*.jpeg")):
    base, ext = os.path.splitext(filepath)
    new_filepath = base + ".png"
    
    # Open img and save as PNG
    try:
        with Image.open(filepath) as img:
            img.save(new_filepath, format="PNG")
        os.remove(filepath)
        print(f"Converted {os.path.basename(filepath)} to PNG")
    except Exception as e:
        print(f"Failed to convert {filepath}: {e}")

# Replace text in index.html
with open(html_file, "r", encoding="utf-8") as f:
    html_content = f.read()

# Very simple replacement for the specific banner images
html_content = html_content.replace("new-hero-banner.jpg", "new-hero-banner.png")
html_content = html_content.replace("new-hero-banner-2.jpg", "new-hero-banner-2.png")
html_content = html_content.replace("new-hero-banner-3.jpg", "new-hero-banner-3.png")

with open(html_file, "w", encoding="utf-8") as f:
    f.write(html_content)

print("Updated index.html to point to new PNG files.")
