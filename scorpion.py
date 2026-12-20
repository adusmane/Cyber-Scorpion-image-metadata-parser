#!/usr/bin/env python3

from PIL import Image, ExifTags
import os
import sys


def get_exif(filename):
    try:
        img = Image.open(filename)

        print("=" * 60)
        print(f"File: {filename}")
        print("=" * 60)

        print("\n[File]")
        print(f"Format: {img.format}")
        print(f"Size: {img.size[0]}x{img.size[1]}")
        print(f"File size: {os.path.getsize(filename)} bytes")

        exif = img.getexif()

        if not exif:
            print("\nNo EXIF metadata found")
            return

        print("\n[EXIF]")

        for tag_id, value in exif.items():
            tag_name = ExifTags.TAGS.get(tag_id, tag_id)

            # نخفي القيم الداخلية
            if tag_name not in ["GPSInfo", "ExifOffset"]:
                print(f"{tag_name}: {value}")

        print("\n[Creation date]")

        # DateTimeOriginal
        # DateTimeDigitized
        # DateTime
        date = (
            exif.get(36867) or
            exif.get(36868) or
            exif.get(306) or
            "not recorded in EXIF"
        )

        print(date)

        # GPS
        gps = exif.get_ifd(34853)

        if gps:
            print("\n[GPS]")

            for key, value in gps.items():
                gps_name = ExifTags.GPSTAGS.get(key, key)
                print(f"{gps_name}: {value}")

    except FileNotFoundError:
        print(f"{filename}: file not found")

    except Exception as e:
        print(f"{filename}: {e}")


def main():

    if len(sys.argv) < 2:
        print("Usage: ./scorpion FILE1 [FILE2 ...]")
        sys.exit(1)

    for filename in sys.argv[1:]:
        get_exif(filename)


if __name__ == "__main__":
    main()
