"""Turn saved 1688 listing attributes into clearly-labelled, source-grounded notes.

Only the 79 non-hero products are included. Hero copy was already written from
the original brief and should stay separate. Values are translated, not
independently verified; the UI labels them as supplier-listed.
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

SITE = Path(r"C:\Users\young\Downloads\keychain_site")
EXTRACT = Path(r"C:\Users\young\Downloads\keychain_extract\products")
OUT = SITE / "src" / "data" / "supplier_listing_notes.json"

MATERIALS = {
    "钛钢": {"en": "Titanium steel (钛钢)", "short": "Titanium steel"},
    "金属": {"en": "Metal (alloy not specified)", "short": "Metal"},
    "不锈钢": {"en": "Stainless steel", "short": "Stainless steel"},
    "锌合金": {"en": "Zinc alloy", "short": "Zinc alloy"},
    "皮革": {"en": "Leather", "short": "Leather"},
}

OCCASIONS = {
    "派对聚会": "Parties and gatherings",
    "乔迁": "Housewarmings",
    "毕业": "Graduations",
    "旅游纪念": "Travel keepsakes",
    "生日": "Birthdays",
    "婚庆": "Weddings",
    "满月": "Newborn celebrations",
    "探病慰问": "Get-well visits",
}

RELATIONSHIPS = {
    "晚辈": "Younger relatives",
    "情侣": "Couples",
    "夫妻": "Spouses",
    "同事": "Colleagues",
    "朋友": "Friends",
    "长辈": "Parents and elders",
    "孩子": "Children",
    "同学": "Classmates",
    "恩师": "Teachers and mentors",
}

PURPOSES = {
    "商务礼品": "Business gifts",
    "促销赠品": "Promotional giveaways",
    "福利礼品": "Staff welfare gifts",
    "节庆礼品": "Festival gifts",
    "嘉奖纪念": "Recognition and keepsakes",
    "积分换购礼品": "Points-redemption gifts",
    "广告礼品": "Advertising gifts",
    "会议礼品": "Conference gifts",
    "公关礼品": "PR and corporate-relations gifts",
}

PACKAGING = {
    "独立包装": "Individual packing",
    "OPP袋独立包装": "Individually packed in OPP bags",
}


def english_list(values: list[str], mapping: dict[str, str]) -> list[str]:
    out: list[str] = []
    for value in values:
        value = value.strip()
        if not value or value == "其他":
            continue
        translated = mapping.get(value)
        if translated is None:
            raise ValueError(f"Unmapped supplier attribute value: {value!r}")
        if translated not in out:
            out.append(translated)
    return out


def main() -> None:
    products = json.loads((SITE / "src" / "data" / "products.json").read_text("utf-8"))
    notes: dict[str, dict] = {}
    missing: Counter[str] = Counter()

    for product in products:
        if product.get("rank") is not None:
            continue
        raw = json.loads((EXTRACT / f"{product['offer_id']}.json").read_text("utf-8"))
        attributes: dict[str, str] = {}
        for attr in raw.get("attributes_zh") or []:
            name = attr.get("name")
            value = (attr.get("value") or "").strip()
            if name and value:
                attributes[name] = value

        material_zh = attributes.get("材质", "")
        if material_zh not in MATERIALS:
            raise ValueError(f"Unmapped material for {product['offer_id']}: {material_zh!r}")
        material = MATERIALS[material_zh]
        occasions = english_list(attributes.get("适用送礼场合", "").split(","), OCCASIONS)
        relationships = english_list(attributes.get("适用送礼关系", "").split(","), RELATIONSHIPS)
        purposes = english_list(attributes.get("送礼用途", "").split(","), PURPOSES)
        packaging_raw = attributes.get("包装", "")
        packaging = [PACKAGING[packaging_raw]] if packaging_raw in PACKAGING else []

        for key, values in [("occasions", occasions), ("relationships", relationships), ("purposes", purposes), ("packaging", packaging)]:
            if not values:
                missing[key] += 1

        # Highlights: compact, factual, and explicitly attributed to the saved listing.
        highlights = [
            f"Supplier-listed material: {material['short']}"
            + ("; exact alloy to confirm." if material_zh in {"钛钢", "金属"} else ".")
        ]
        if purposes:
            highlights.append("Supplier listing gift-use tags: " + "; ".join(purposes[:5]) + ".")
        if occasions:
            highlights.append("Gift occasions in the listing: " + ", ".join(occasions[:4]) + ".")
        if packaging:
            highlights.append(f"Supplier-listed packaging: {packaging[0]}.")

        notes[product["offer_id"]] = {
            "material": material["en"],
            "materialShort": material["short"],
            "materialNote": material["en"]
            + ("; exact alloy composition to confirm." if material_zh in {"钛钢", "金属"} else "."),
            "giftOccasions": occasions,
            "giftRelationships": relationships,
            "giftPurposes": purposes,
            "packaging": packaging,
            "highlights": highlights,
        }

    OUT.write_text(json.dumps(notes, ensure_ascii=False, indent=2) + "\n", "utf-8")
    print(f"wrote {OUT} entries={len(notes)}")
    print("missing fields:", dict(missing))
    print("sample:", json.dumps(next(iter(notes.items())), ensure_ascii=False)[:1200])


if __name__ == "__main__":
    main()
