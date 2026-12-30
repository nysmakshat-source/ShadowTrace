
import os
import exifread
from PIL import Image


def analyze_image(file_path):

    if not os.path.isfile(file_path):
        raise FileNotFoundError("Selected file does not exist.")

    result = {
        "filename": os.path.basename(file_path),
        "file_size": os.path.getsize(file_path),
        "format": None,
        "dimensions": None,
        "metadata": {}
    }

    # aba chai image property inspection
    with Image.open(file_path) as img:
        result["format"] = img.format
        result["dimensions"] = img.size

    # metadata extract garnu paryoo!
    with open(file_path, "rb") as image_file:
        tags = exifread.process_file(
            image_file,
            details=False
        )

    for tag, value in tags.items():
        result["metadata"][tag] = str(value)

    return result
