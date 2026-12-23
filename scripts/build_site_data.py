"""Original 20-product copy source. Current catalogue builder: build_full_catalog.py."""

import csv
import json
import shutil
from pathlib import Path

SITE = Path(r"C:\Users\young\Downloads\keychain_site")
EXTRACT = Path(r"C:\Users\young\Downloads\keychain_extract")

COPY = {
    "739361254518": {
        "eyebrow": "PU LEATHER POUCH",
        "summary": "A compact PU leather pouch with a key ring, sized for a guitar pick or a lucky coin. A practical little gift that can be matched to a colour story or campaign.",
        "highlights": [
            "PU leather pouch with a key ring",
            "Holds a guitar pick or a small lucky token",
            "Several colourways, from classic black to olive green",
            "Velvet pouch option available",
        ],
        "material": "PU leather",
        "finish": "Black, brown, green and olive colour options",
        "customization": "Choose from listed colours; ask about adding a logo or message",
        "packaging": "Individual packing with a velvet pouch option",
        "reference_note": "Supplier size graphic: approx. 4.8 × 6.8 cm; 2.2 cm inner opening; weight shown as approx. 6.2 g.",
    },
    "779328885780": {
        "eyebrow": "MINI TOOL CHARMS",
        "summary": "Miniature hammer and screwdriver tool charms on a key ring, paired with engraved message tags. A playful Father's Day or DIY-lover gift.",
        "highlights": [
            "Mini hammer and screwdriver designs",
            "Several style variants to choose from",
            "Message-tag options for personalisation",
            "A natural fit for Father's Day and hobby gifts",
        ],
        "material": "Metal",
        "finish": "Assorted metal-tone designs",
        "customization": "Engraving available on message tags",
        "packaging": "Gift box and pouch options shown in the range",
    },
    "735830858780": {
        "eyebrow": "BLANK ROUND TAG",
        "summary": "A smooth round metal tag on a key ring — a clean base for a logo, name or short message. Choose the tag on its own or a ready-to-use set.",
        "highlights": [
            "Round tag on a matching key ring",
            "Four polished colour finishes",
            "Tag-only, ring and mixed-charm options",
            "A flexible blank for engraving or colour print",
        ],
        "material": "Metal",
        "finish": "Silver, black, gold and rose-gold tones",
        "customization": "Custom engraving or colour print on the blank face",
        "packaging": "Individual packing",
        "reference_note": "Supplier size card: approx. 12 g and 30 mm key ring (shared reference card for this blank range).",
    },
    "829320794865": {
        "eyebrow": "GUITAR PICK · DAD GIFT",
        "summary": "A guitar-pick keychain carrying the message “I couldn’t pick a better Dad.” An easy add-on for Father's Day ranges and music-themed displays.",
        "highlights": [
            "Guitar-pick charm on a key ring",
            "Father's Day message",
            "One of many designs in this range",
            "Displayed with a leather-look pouch",
        ],
        "material": "Metal",
        "finish": "Multiple colourways",
        "customization": "Select a design; ask about engraving options",
        "packaging": "Gift packaging options available in the range",
    },
    "730128703369": {
        "eyebrow": "FAMILY MESSAGE · DOG TAG",
        "summary": "A dog-tag style keychain finished with an epoxy dome and engraved with family messages for grandsons, granddaughters, sons and daughters.",
        "highlights": [
            "Epoxy-coated dog-tag style",
            "Messages for grandson, granddaughter, son and daughter",
            "Crown and plain letter styles",
            "Gold-tone and silver-tone finishes",
        ],
        "material": "Metal",
        "finish": "Gold-tone and silver-tone",
        "customization": "Choose from listed family messages; other text on request",
        "packaging": "Gift box and pouch options available",
        "reference_note": "Supplier size graphic: overall length 105 mm; tag 50 × 28 mm; weight approx. 23 g.",
    },
    "733732746572": {
        "eyebrow": "BLANK TAG SETS",
        "summary": "Blank rounded-rectangle and round tags on matching key rings. A practical base for laser engraving or colour printing, supplied as ready-to-use sets.",
        "highlights": [
            "50 × 28 mm rounded rectangle and 30 mm round tags",
            "Four metal finishes",
            "Ready-assembled keychain sets",
            "Classic blank shapes for logo projects",
        ],
        "material": "Metal",
        "finish": "Silver, black, gold and rose-gold tones",
        "customization": "Custom engraving or colour print",
        "packaging": "Individual packing; gift-box option available",
        "reference_note": "Options include 50 × 28 mm and 30 mm tags — confirm exact size on your chosen variant.",
    },
    "743404913487": {
        "eyebrow": "NOVELTY · CAT",
        "summary": "A playful black cat holding a small knife, on a key ring. A novelty gift for cat lovers and anyone who likes a little dark humour.",
        "highlights": [
            "Black cat with a knife charm",
            "Key ring, chain and pendant versions",
            "Multiple hardware options",
            "Gift box options available",
        ],
        "material": "Metal",
        "finish": "Silver- and black-tone finishes",
        "customization": "Key chain, pendant and other fittings available",
        "packaging": "Gift-box options available",
        "reference_note": "Supplier size graphics show approx. 30 × 36 mm. Two graphics list different weights (approx. 9 g and 6 g); confirm per variant.",
    },
    "878328467883": {
        "eyebrow": "BROTHER KEEPSAKE",
        "summary": "A black textured tag with an American flag and cross motif and the message “A Brother is God’s way of making sure we never walk alone.” A keepsake for brothers.",
        "highlights": [
            "American flag and cross design",
            "Brother message on the reverse",
            "Black textured finish",
            "Gift box options",
        ],
        "material": "Metal",
        "finish": "Black textured finish",
        "customization": "Fixed message; ask about other engraving options",
        "packaging": "Gift box and velvet bag options",
        "reference_note": "Listing text: 24 × 39 mm tag, 1.9 mm thick, approx. 18 g without fittings (18–23 g with ring); 30 mm ring.",
    },
    "782051449936": {
        "eyebrow": "BLANK · MULTI-SHAPE",
        "summary": "One blank-tag range covering rounds, rectangles, hearts, bars, a square, a puzzle and a hollow dog tag. Mix shapes, finishes and add-on charms for a custom collection.",
        "highlights": [
            "Round, dog-tag, bar, square, heart and puzzle shapes",
            "Four finishes: silver, black, gold and rose gold",
            "Add-on chains, split rings and key rings",
            "PU sleeves and gift boxes available",
        ],
        "material": "Metal",
        "finish": "Silver, black, gold and rose gold",
        "customization": "Laser engraving or colour print across the blank range",
        "packaging": "Gift box, PU sleeve and velvet pouch options",
    },
    "847269685017": {
        "eyebrow": "SISTER QUOTE",
        "summary": "A scalloped flower pendant keychain carrying a sister quote: “Side by side or miles apart… we are always close at the heart.” A ready-to-give keepsake.",
        "highlights": [
            "Scalloped flower pendant",
            "Sister quote with a flower accent",
            "Key ring with a small charm",
            "Gift box and pouch options",
        ],
        "material": "Metal",
        "finish": "As shown; multiple finishes in the range",
        "customization": "Fixed sister quote; ask about other wording",
        "packaging": "Gift box and pouch options available",
        "reference_note": "Supplier size graphic shows approx. 30 mm ring and 35 mm flower tag.",
    },
    "782315640713": {
        "eyebrow": "CUSTOM MUSIC CODE",
        "summary": "A slim vertical metal tag engraved with a custom music code and a message of your choice. Choose from silver, black, gold or rose-gold finish.",
        "highlights": [
            "Slim 12 × 50 mm vertical tag",
            "Custom music code and optional message",
            "Four metal finishes",
            "Gift box and pouch options",
        ],
        "material": "Metal",
        "finish": "Silver, black, gold and rose-gold tones",
        "customization": "Custom music code and personal message",
        "packaging": "Gift box options",
        "reference_note": "Supplier size graphic: 12 × 50 mm tag; key ring approx. 30 mm.",
    },
    "1070824229352": {
        "eyebrow": "MEDICAL ALERT",
        "summary": "A heart-shaped medical ID keychain engraved with a medical symbol and conditions such as diabetes and allergies. A thoughtful, practical gift for medical-alert wearers.",
        "highlights": [
            "Heart-shaped medical ID pendant",
            "Several medical symbols and condition options",
            "Silver-tone finish",
            "Gift box option",
        ],
        "material": "Metal",
        "finish": "Silver tone",
        "customization": "Choose a medical symbol and condition text",
        "packaging": "Individual packing; gift box option",
        "reference_note": "Supplier size graphic: 25 × 25 mm; weight approx. 7 g.",
    },
    "822191983758": {
        "eyebrow": "DUCK · NOVELTY",
        "summary": "A cheeky duck charm on a key ring with the message “Don’t Duck With Me.” A light-hearted gift for friends, colleagues and duck fans.",
        "highlights": [
            "Duck charm with a humorous message",
            "Silver- or black-tone hardware",
            "Long tag and metal charm design",
            "Gift box and pouch options",
        ],
        "material": "Metal",
        "finish": "Silver or black",
        "customization": "Fixed slogan; ask about other message options",
        "packaging": "Gift box and pouch options",
        "reference_note": "Supplier size graphic: overall length 80 mm; charm 30 × 12 mm; weight approx. 14 g.",
    },
    "746284928511": {
        "eyebrow": "ENCOURAGEMENT · GERMAN",
        "summary": "A rose-gold-tone heart keychain with the German message “Du schaffst das” and a small wing charm. A gentle encouragement gift for someone starting something new.",
        "highlights": [
            "Heart tag with a wing charm",
            "German encouragement message",
            "Rose-gold-tone finish",
            "Gift box options",
        ],
        "material": "Metal",
        "finish": "Rose-gold tone",
        "customization": "Fixed German message",
        "packaging": "Gift-box options available",
    },
    "841354862665": {
        "eyebrow": "CHEMISTRY · TEACHER GIFT",
        "summary": "A periodic-table tile keychain for chemistry lovers, science teachers and students. A small personal gift for graduations or teacher appreciation.",
        "highlights": [
            "Periodic-table tile design",
            "Several element and symbol options",
            "Silver-tone finish",
            "Gift box options",
        ],
        "material": "Metal",
        "finish": "Silver tone",
        "customization": "Choose from listed chemistry designs",
        "packaging": "Gift box options",
        "reference_note": "Supplier size graphic: 30 × 50 mm tile.",
    },
    "797584452898": {
        "eyebrow": "BLANK HEART · COUPLE RANGE",
        "summary": "Blank heart keychains in four metal finishes. Select the pendant only, or a ready-assembled key ring and 12 × 50 mm tag set for custom engraving.",
        "highlights": [
            "Heart pendant in four finishes",
            "With or without a key ring",
            "12 × 50 mm tag option",
            "Blank heart with a ready-to-engrave face",
        ],
        "material": "Metal",
        "finish": "Silver, black, gold and rose gold",
        "customization": "Blank face ready for engraving",
        "packaging": "Individual packing",
    },
    "746695938312": {
        "eyebrow": "PUZZLE · COUPLE GIFT",
        "summary": "A two-piece interlocking puzzle keychain engraved with “I’ll still pick you later.” A sweet gift for couples and long-distance relationships.",
        "highlights": [
            "Two-piece interlocking puzzle",
            "Quote spans both pieces",
            "Silver- and black-tone versions",
            "Gift box options",
        ],
        "material": "Metal",
        "finish": "Silver and black tones",
        "customization": "Fixed quote; ask about alternate wording",
        "packaging": "Gift box options",
    },
    "738393246998": {
        "eyebrow": "BLANK SQUARE TAG",
        "summary": "A clean square metal tag in 25 mm or 30 mm sizes. Choose a bare tag or add small accent charms and a key ring — a flexible base for custom engraving.",
        "highlights": [
            "25 × 25 mm and 30 × 30 mm square tags",
            "Four finishes",
            "Optional round and heart accent charms",
            "Gift box and pouch options",
        ],
        "material": "Metal",
        "finish": "Silver, black, gold and rose gold",
        "customization": "Engrave a logo, name or short message",
        "packaging": "Gift box and pouch options",
        "reference_note": "Listing options include 25 × 25 mm and 30 × 30 mm square tags.",
    },
    "712927916955": {
        "eyebrow": "FLAMINGO · ENCOURAGEMENT",
        "summary": "A pink flamingo charm with an encouraging message, available on silver- or black-tone hardware. A cheerful gift for friends, bridesmaids or anyone who needs a boost.",
        "highlights": [
            "Pink flamingo charm",
            "Encouragement message tag",
            "Silver- or black-tone hardware",
            "Gift box option",
        ],
        "material": "Metal",
        "finish": "Silver or black-tone hardware",
        "customization": "Choose from listed colour and message variants",
        "packaging": "Gift box available",
    },
    "776222192513": {
        "eyebrow": "BLANK HEART · MULTI-ATTACHMENT",
        "summary": "A blank heart tag in four metal finishes with a choice of key ring, ball chain, link chain and other fittings. Build the combination that suits your project.",
        "highlights": [
            "Blank heart charm in four finishes",
            "Key ring, ball chain, link chain and pendant options",
            "Mix-and-match accent charms",
            "Gift box and pouch options",
        ],
        "material": "Metal",
        "finish": "Silver, black, gold and rose gold",
        "customization": "Blank face for engraving; multiple attachment options",
        "packaging": "Gift box and pouch options",
    },
}


def main():
    audit = json.loads((SITE / "src" / "data" / "image_audit.json").read_text("utf-8"))
    excluded_images = {(x["offer_id"], x["file"]) for x in audit["excluded"]}
    public_products = SITE / "public" / "images" / "products"
    if public_products.exists():
        shutil.rmtree(public_products)
    public_products.mkdir(parents=True, exist_ok=True)

    rows = list(
        csv.DictReader(
            open(EXTRACT / "review" / "hero_shortlist_20.csv", encoding="utf-8-sig", newline="")
        )
    )
    rows.sort(key=lambda r: int(r["rank"]))
    out = []
    for row in rows:
        oid = row["offer_id"]
        p = json.loads((EXTRACT / "products" / f"{oid}.json").read_text("utf-8"))
        copy = COPY[oid]
        dest_dir = SITE / "public" / "images" / "products" / oid
        dest_dir.mkdir(parents=True, exist_ok=True)
        images = []
        for im in p["images"]["main"]:
            src = EXTRACT / im["file"]
            dest_name = src.name
            if (oid, dest_name) in excluded_images:
                continue
            dest = dest_dir / dest_name
            shutil.copy2(src, dest)
            view_number = len(images) + 1
            images.append(
                {
                    "src": f"/images/products/{oid}/{dest_name}",
                    "width": im["width"],
                    "height": im["height"],
                    "alt": f"{row['working_title_en']} — view {view_number}",
                }
            )
        tags = [x.strip() for x in row["theme_tags_draft"].split(";") if x.strip()]
        out.append(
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
                "seo_description": (copy["summary"][:145] + "…") if len(copy["summary"]) > 148 else copy["summary"],
            }
        )
    (SITE / "src" / "data").mkdir(parents=True, exist_ok=True)
    (SITE / "src" / "data" / "products.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2), "utf-8"
    )
    print("wrote", len(out), "products and copied", sum(len(x["images"]) for x in out), "images")


if __name__ == "__main__":
    main()
