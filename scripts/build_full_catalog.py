"""Build the complete 99-product English catalogue data for the preview site."""

import csv
import json
import re
import shutil
from pathlib import Path

from PIL import Image
from rest_editorial import REST

SITE = Path(r"C:\Users\young\Downloads\keychain_site")
EXTRACT = Path(r"C:\Users\young\Downloads\keychain_extract")

# Importing the original copy dictionary keeps the 20 editorial hero cards intact.
from build_site_data import COPY  # noqa: E402

AUDIT_FILE = SITE / "src" / "data" / "image_audit_full.json"
REPLACEMENTS_DIR = SITE / "src" / "data" / "replacement_images"
CATEGORY_ORDER = ["keychains", "bookmarks", "metal-cards", "coins"]
COIN_TYPES = {"challenge_coin", "decision_coin", "pocket_hug_coin", "pocket_coin", "pocket_token"}

FINISH_LABELS = [
    ("玫瑰金", "Rose gold"),
    ("银色", "Silver"),
    ("钢色", "Steel"),
    ("黑色", "Black"),
    ("金色", "Gold"),
    ("蓝色", "Blue"),
    ("红色", "Red"),
    ("绿色", "Green"),
    ("黄色", "Yellow"),
    ("紫色", "Purple"),
    ("白色", "White"),
]


def trim_description(text: str, limit: int = 158) -> str:
    if len(text) <= limit:
        return text
    cut = text[: limit - 1].rsplit(" ", 1)[0].rstrip(" ,.;:—-")
    return cut + "…"


def material_label(product):
    raw = product["derived"].get("material_zh") or ""
    if "皮革" in raw:
        return "Leather"
    if "锌合金" in raw:
        return "Zinc alloy"
    if "不锈钢" in raw:
        return "Stainless steel"
    return "Metal"


def finish_label(product):
    values = [
        str(value["value"])
        for prop in product.get("sku_properties", [])
        for value in prop.get("values", [])
    ]
    found = []
    for needle, label in FINISH_LABELS:
        if any(needle in value for value in values) and label not in found:
            found.append(label)
    return ", ".join(found) if found else "As shown; finish confirmed at quotation"


def packaging_label(product):
    raw = product["derived"].get("packaging_zh") or ""
    if "独立包装" in raw or "OPP" in raw:
        return "Individual packing"
    return "Packaging confirmed on quotation"


def category_of(scope_row):
    if scope_row["scope_decision"] == "core_keychain_include":
        return "keychains"
    visual = scope_row["manual_visual_type_en"]
    if visual == "bookmark":
        return "bookmarks"
    if visual == "metal_card":
        return "metal-cards"
    if visual in COIN_TYPES:
        return "coins"
    raise ValueError(f"Unmapped approved product {scope_row['offer_id']} type={visual}")


def main():
    audit = json.loads(AUDIT_FILE.read_text("utf-8"))
    excluded = {(row["offer_id"], row["file"]) for row in audit["excluded"]}

    approved = json.loads((EXTRACT / "review" / "final_scope.json").read_text("utf-8"))["approved_offer_ids"]
    approved_set = set(approved)
    scope_rows = list(csv.DictReader(open(EXTRACT / "review" / "scope_review.csv", encoding="utf-8-sig", newline="")))
    scope = {row["offer_id"]: row for row in scope_rows}

    hero_rows = list(csv.DictReader(open(EXTRACT / "review" / "hero_shortlist_20.csv", encoding="utf-8-sig", newline="")))
    hero_rows.sort(key=lambda row: int(row["rank"]))
    hero_ids = {row["offer_id"] for row in hero_rows}

    assert set(COPY) == hero_ids
    assert set(REST) == approved_set - hero_ids

    # Clean replacement; original extract images are never touched.
    public_products = SITE / "public" / "images" / "products"
    if public_products.exists():
        shutil.rmtree(public_products)
    public_products.mkdir(parents=True)

    def raw_product(oid):
        return json.loads((EXTRACT / "products" / f"{oid}.json").read_text("utf-8"))

    def copy_and_list_images(oid, title):
        product = raw_product(oid)
        out_dir = public_products / oid
        out_dir.mkdir(parents=True)
        images = []
        for image in product["images"]["main"]:
            source_file = Path(image["file"]).name
            if (oid, source_file) in excluded:
                continue
            dest = out_dir / source_file
            shutil.copy2(EXTRACT / image["file"], dest)
            images.append(
                {
                    "src": f"/images/products/{oid}/{source_file}",
                    "width": image["width"],
                    "height": image["height"],
                    "alt": f"{title} — view {len(images) + 1}",
                }
            )
        return images

    def copy_replacements(oid, title):
        folder = REPLACEMENTS_DIR / oid
        if not folder.exists():
            return []
        images = []
        out_dir = public_products / oid
        out_dir.mkdir(parents=True, exist_ok=True)
        for src in sorted(p for p in folder.iterdir() if p.is_file()):
            shutil.copy2(src, out_dir / src.name)
            width, height = Image.open(src).size
            images.append(
                {
                    "src": f"/images/products/{oid}/{src.name}",
                    "width": width,
                    "height": height,
                    "alt": f"{title} — view {len(images) + 1}",
                }
            )
        return images

    all_products = []

    # The 20 curated hero products keep their manual editorial copy.
    for row in hero_rows:
        oid = row["offer_id"]
        copy = COPY[oid]
        images = copy_and_list_images(oid, row["working_title_en"])
        if not images:
            images = copy_replacements(oid, row["working_title_en"])
        tags = [tag.strip() for tag in row["theme_tags_draft"].split(";") if tag.strip()]
        all_products.append(
            {
                "offer_id": oid,
                "rank": int(row["rank"]),
                "slug": row["slug_suggestion"],
                "title": row["working_title_en"],
                "eyebrow": copy["eyebrow"],
                "summary": copy["summary"],
                "highlights": copy["highlights"],
                "material": copy["material"],
                "finish": copy["finish"],
                "customization": copy["customization"],
                "packaging": copy["packaging"],
                "reference_note": copy.get("reference_note"),
                "tags": tags,
                "category": "keychains",
                "images": images,
                "seo_description": trim_description(copy["summary"]),
            }
        )

    # The remaining 79 approved products use the working English copy in rest_editorial.py.
    rest = []
    for oid, edit in REST.items():
        product = raw_product(oid)
        category = category_of(scope[oid])
        tags = edit["tags"]
        material = edit.get("material") or material_label(product)
        images = copy_and_list_images(oid, edit["title"])
        if not images:
            images = copy_replacements(oid, edit["title"])
        if not images:
            raise ValueError(f"No clean images or replacement images for {oid}")
        has_custom_signal = "blank-custom" in tags
        record = {
            "offer_id": oid,
            "rank": None,
            "slug": edit["slug"],
            "title": edit["title"],
            "eyebrow": edit["eyebrow"],
            "summary": edit["summary"],
            "highlights": [],
            "material": material,
            "finish": finish_label(product),
            "customization": "Engraving or custom wording available — confirm method and size on quotation"
            if has_custom_signal
            else "Fixed design; ask about custom logo or message options",
            "packaging": packaging_label(product),
            "reference_note": edit.get("reference_note"),
            "tags": tags,
            "category": category,
            "images": images,
            "seo_description": trim_description(edit["summary"]),
        }
        rest.append(record)

    rest.sort(key=lambda item: (CATEGORY_ORDER.index(item["category"]), item["offer_id"]))
    all_products.extend(rest)

    assert len(all_products) == 99, len(all_products)
    assert len({p["offer_id"] for p in all_products}) == 99
    assert len({p["slug"] for p in all_products}) == 99
    counts = {key: sum(1 for p in all_products if p["category"] == key) for key in CATEGORY_ORDER}
    assert counts == {"keychains": 72, "bookmarks": 12, "metal-cards": 6, "coins": 9}, counts

    (SITE / "src" / "data" / "products.json").write_text(
        json.dumps(all_products, ensure_ascii=False, indent=2), "utf-8"
    )
    print("WROTE", len(all_products), counts, "images", sum(len(p["images"]) for p in all_products))


if __name__ == "__main__":
    main()
