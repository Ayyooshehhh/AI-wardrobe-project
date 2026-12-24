"""Day-1 check for Second-Hand Fashion (SHF) + Amazon Berkeley Objects (ABO).

pip install datasets pandas pillow
Download abo-listings.tar and abo-images-small.tar from
https://amazon-berkeley-objects.s3.amazonaws.com/index.html
and extract both into ./abo, then run:  python verify_counts.py
"""
import gzip, hashlib, json, re
from pathlib import Path
import pandas as pd
from PIL import Image

MIN_PER_CELL = 300  # our suggested pass mark, not an official standard

TYPES = {
    "Tops": {"t-shirt", "shirt", "blouse", "sweater", "top", "tank top", "tunic", "cardigan", "hoodie"},
    "Bottoms": {"jeans", "trousers", "pants", "shorts", "skirt"},
    "Outerwear": {"jacket", "jacker", "blazer", "coat", "winter jacket", "rain jacket"},
}
SHF_GENDER = {"ladies": "Women", "women": "Women", "men": "Men", "mens": "Men", "gentlemen": "Men"}
FOOTWEAR = {"SHOES", "BOOT", "SANDAL", "SLIPPER"}

CHILD = r"\b(kids?|boys?|girls?|child|children|toddlers?|infants?|baby|niñ[oa]s?|enfants?|garçons?|filles?|kinder|jungen|mädchen|bambin\w*|ragazz\w*|jongens|meisjes)\b"
WOMEN = r"\b(women|woman|ladies|mujer|femme|damen|donna|dames|mulher)\b"
MEN = r"\b(men|male|hombre|homme|herren|uomo|heren|homem)\b"

def abo_gender(text):
    t = text.lower()
    if re.search(CHILD, t): return "Child"
    w, m = bool(re.search(WOMEN, t)), bool(re.search(MEN, t))
    if "unisex" in t or (w and m): return "Unisex"
    return "Women" if w else "Men" if m else "Unknown"

def report(rows, name):
    df = pd.DataFrame(rows)
    before = len(df)
    df = df.drop_duplicates("hash")
    print(f"\n=== {name}: {before} usable, {before - len(df)} exact duplicates removed")
    table = pd.crosstab(df.category, df.gender)
    print(table)
    for cat in table.index:
        for g in ("Men", "Women"):
            n = table.loc[cat].get(g, 0)
            print(f"{'PASS' if n >= MIN_PER_CELL else 'FAIL'}  {cat} / {g}: {n}")
    df.to_csv(f"{name}_clean.csv", index=False)

def check_shf():
    from datasets import load_dataset, Image as HFImage
    data = load_dataset("fnauman/fashion-second-hand-front-only-rgb")
    rows, raw_gender, unmapped, bad = [], {}, {}, 0
    for split, ds in data.items():
        ds = ds.cast_column("image", HFImage(decode=False))
        for i, r in enumerate(ds):
            g_raw, typ = str(r["category"]), str(r["type"]).strip().lower()
            raw_gender[g_raw] = raw_gender.get(g_raw, 0) + 1
            gender = SHF_GENDER.get(g_raw.strip().lower())
            cat = next((c for c, s in TYPES.items() if typ in s), None)
            if cat is None: unmapped[typ] = unmapped.get(typ, 0) + 1
            if gender is None or cat is None: continue
            blob = r["image"]["bytes"]
            try:
                import io
                Image.open(io.BytesIO(blob)).load()
            except Exception:
                bad += 1
                continue
            rows.append(dict(split=split, row=i, category=cat, gender=gender,
                             hash=hashlib.md5(blob).hexdigest()))
    print("Raw gender values (check SHF_GENDER covers them):", raw_gender)
    print("Unmapped types (check nothing needed is here):", unmapped)
    print("Corrupted images:", bad)
    report(rows, "shf")

def check_abo(root=Path("abo")):
    meta = pd.read_csv(root / "images/metadata/images.csv.gz").set_index("image_id")
    rows, types, stats = [], {}, dict(missing=0, corrupted=0, under_150px=0)
    for f in sorted((root / "listings/metadata").glob("*.json.gz")):
        with gzip.open(f, "rt", encoding="utf-8") as fh:
            for line in fh:
                r = json.loads(line)
                pt = (r.get("product_type") or [{}])[0].get("value", "")
                if re.search("SHOE|BOOT|SANDAL|SLIPPER", pt): types[pt] = types.get(pt, 0) + 1
                if pt not in FOOTWEAR: continue
                text = " ".join([str(n.get("node_name") or "") for n in r.get("node", [])] +
                                [str(n.get("value") or "") for n in r.get("item_name", [])])
                iid = r.get("main_image_id")
                if iid not in meta.index:
                    stats["missing"] += 1; continue
                path = root / "images/small" / meta.loc[iid, "path"]
                if not path.exists():
                    stats["missing"] += 1; continue
                try:
                    with Image.open(path) as im:
                        im.load(); size = im.size
                except Exception:
                    stats["corrupted"] += 1; continue
                if min(size) < 150:
                    stats["under_150px"] += 1; continue
                rows.append(dict(item_id=r["item_id"], path=str(path), category="Footwear",
                                 gender=abo_gender(text),
                                 hash=hashlib.md5(path.read_bytes()).hexdigest()))
    print("\nFootwear-like product types (check FOOTWEAR):", types)
    print("ABO problems:", stats)
    report(rows, "abo")

if __name__ == "__main__":
    check_abo()
    check_shf()
