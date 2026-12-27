"""Settings and helpers shared by the folsom_*.py data scripts."""
import json, os, time
from pathlib import Path

LAT, LON = 38.68, -121.16  # Folsom, CA
YEARS = range(2016, 2026)
CHIRPS = "https://data.chc.ucsb.edu/products/CHIRPS/v3.0"
DATA_DIR = Path(__file__).parent / "data"

# Don't list the whole server folder for each file we open.
os.environ.setdefault("GDAL_DISABLE_READDIR_ON_OPEN", "EMPTY_DIR")

def chirps_pixel(path):
    """Rainfall in mm at Folsom from one CHIRPS file, read via HTTP range requests."""
    import rasterio
    with rasterio.open(f"/vsicurl/{CHIRPS}/{path}") as src:
        row, col = src.index(LON, LAT)
        val = float(src.read(1, window=((row, row+1), (col, col+1)))[0, 0])
    time.sleep(1)  # be polite: the server blocks computers that ask too fast
    if val < 0:  # CHIRPS marks missing data as -9999
        raise ValueError(f"no data at Folsom in {path}")
    return round(val, 1)

def save(name, value, compact=False):
    """Write data/<name>.js, which index.html loads with a <script> tag.
    (A .js file, unlike .json, also loads when index.html is opened by double-click.)"""
    DATA_DIR.mkdir(exist_ok=True)
    out = DATA_DIR / f"{name}.js"
    text = json.dumps(value, separators=(",", ":")) if compact else json.dumps(value, indent=1)
    tmp = out.with_suffix(".tmp")  # write then swap, so a crash can't leave half a file
    tmp.write_text(f"window.FOLSOM = window.FOLSOM || {{}};\nFOLSOM.{name} = {text};\n",
                   encoding="utf-8", newline="\n")
    tmp.replace(out)
