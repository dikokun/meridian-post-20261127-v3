# Entrypoint: renders THE MERIDIAN POST v2 to /output/entry.png
# (or ./entry.png when /output does not exist). Stdlib + PIL only.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build

if __name__ == "__main__":
    out = "/output/entry.png" if os.path.isdir("/output") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    print(build.main(out))
