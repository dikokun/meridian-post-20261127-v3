# Entrypoint: renders THE MERIDIAN POST v2 to /output/entry.png
# (or ./entry.png when /output does not exist). Stdlib + PIL only.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build

if __name__ == "__main__":
    _od = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else None)
    out = os.path.join(_od, "entry.png") if _od else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    print(build.main(out))
