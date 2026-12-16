#!/usr/bin/env python3
"""Validate Fashion Library JSON data using only the Python standard library.

Checks:
- all four main JSON files parse and have the expected top-level shape;
- outfit required fields, unique IDs, gender values, known style slugs;
- product/image/source URL formats when present;
- style totals and per-style counts agree with outfits.json;
- contribution files in contributions/*.json use unique temporary IDs and
  satisfy the same item rules.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CONTRIBUTIONS = ROOT / "contributions"

REQUIRED_ITEM_FIELDS = (
    "id",
    "brand",
    "productName",
    "gender",
    "styleName",
    "styleSlug",
    "channel",
)
URL_FIELDS = ("productUrl", "sourceImageUrl")


class Validator:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)

    def load_json(self, path: Path):
        try:
            with path.open(encoding="utf-8") as fh:
                return json.load(fh)
        except FileNotFoundError:
            self.error(f"missing file: {path.relative_to(ROOT)}")
        except json.JSONDecodeError as exc:
            self.error(f"invalid JSON in {path.relative_to(ROOT)}: {exc}")
        except OSError as exc:
            self.error(f"cannot read {path.relative_to(ROOT)}: {exc}")
        return None


def is_valid_url(value: object) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    parsed = urlparse(value.strip())
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def as_int(value: object) -> int | None:
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, str) and value.strip().lstrip("-").isdigit():
        return int(value.strip())
    return None


def validate_item(
    validator: Validator,
    item: object,
    where: str,
    style_by_slug: dict[str, dict],
    *,
    contribution: bool = False,
) -> None:
    if not isinstance(item, dict):
        validator.error(f"{where}: item must be an object")
        return

    for field in REQUIRED_ITEM_FIELDS:
        value = item.get(field)
        if value is None or (isinstance(value, str) and not value.strip()):
            validator.error(f"{where}: missing required field {field!r}")

    item_id = item.get("id")
    if contribution:
        if not isinstance(item_id, str) or not item_id.startswith("tmp-"):
            validator.error(
                f"{where}: contribution id must be a temporary string starting with 'tmp-'"
            )
    elif not isinstance(item_id, int) or isinstance(item_id, bool):
        validator.error(f"{where}: main-library id must be an integer")

    gender = item.get("gender")
    if gender not in {"women", "men"}:
        validator.error(f"{where}: gender must be 'women' or 'men', got {gender!r}")

    slug = item.get("styleSlug")
    if isinstance(slug, str) and slug:
        style = style_by_slug.get(slug)
        if style is None:
            validator.error(f"{where}: unknown styleSlug {slug!r}")
        elif item.get("styleName") != style.get("name"):
            validator.error(
                f"{where}: styleName {item.get('styleName')!r} does not match "
                f"styleSlug {slug!r} ({style.get('name')!r})"
            )

    for field in URL_FIELDS:
        value = item.get(field)
        if value not in (None, "") and not is_valid_url(value):
            validator.error(f"{where}: {field} must be an http(s) URL or empty")

    for field in ("colorTags", "colorTagLabels"):
        if field in item and item[field] is not None and not isinstance(item[field], list):
            validator.error(f"{where}: {field} must be an array")


def main() -> int:
    validator = Validator()

    outfits = validator.load_json(DATA / "outfits.json")
    styles_doc = validator.load_json(DATA / "styles.json")
    plans_doc = validator.load_json(DATA / "outfit-plans.json")
    celebrity = validator.load_json(DATA / "celebrity_looks.json")

    if not isinstance(outfits, list):
        validator.error("data/outfits.json: top level must be an array")
        outfits = []
    if not isinstance(celebrity, list):
        validator.error("data/celebrity_looks.json: top level must be an array")
        celebrity = []
    if not isinstance(styles_doc, dict):
        validator.error("data/styles.json: top level must be an object")
        styles_doc = {}
    if not isinstance(plans_doc, dict):
        validator.error("data/outfit-plans.json: top level must be an object")
        plans_doc = {}

    styles = styles_doc.get("styles")
    if not isinstance(styles, list):
        validator.error("data/styles.json: 'styles' must be an array")
        styles = []

    style_by_slug: dict[str, dict] = {}
    for index, style in enumerate(styles):
        where = f"data/styles.json styles[{index}]"
        if not isinstance(style, dict):
            validator.error(f"{where}: style must be an object")
            continue
        slug = style.get("slug")
        if not isinstance(slug, str) or not slug.strip():
            validator.error(f"{where}: missing slug")
            continue
        if slug in style_by_slug:
            validator.error(f"{where}: duplicate style slug {slug!r}")
        style_by_slug[slug] = style
        if not style.get("name"):
            validator.error(f"{where}: missing name")

    seen_ids: dict[object, str] = {}
    for index, item in enumerate(outfits):
        item_id = item.get("id") if isinstance(item, dict) else None
        where = f"data/outfits.json item id={item_id!r} index={index}"
        validate_item(validator, item, where, style_by_slug)
        if item_id in seen_ids:
            validator.error(f"{where}: duplicate id, first seen at {seen_ids[item_id]}")
        else:
            seen_ids[item_id] = where

    # Style totals/counts must agree with the main item list.
    gender_counts = Counter(
        item.get("gender") for item in outfits if isinstance(item, dict)
    )
    expected_totals = {
        "totalOutfits": len(outfits),
        "womenOutfits": gender_counts.get("women", 0),
        "menOutfits": gender_counts.get("men", 0),
        "styleCount": len(styles),
    }
    for field, expected in expected_totals.items():
        if field in styles_doc and as_int(styles_doc[field]) != expected:
            validator.error(
                f"data/styles.json: {field}={styles_doc[field]!r}, expected {expected}"
            )

    actual_by_slug = Counter(
        item.get("styleSlug") for item in outfits if isinstance(item, dict)
    )
    actual_gender_by_slug: dict[str, Counter] = {}
    for item in outfits:
        if isinstance(item, dict):
            actual_gender_by_slug.setdefault(item.get("styleSlug"), Counter())[
                item.get("gender")
            ] += 1
    for slug, style in style_by_slug.items():
        checks = {
            "outfitCount": actual_by_slug.get(slug, 0),
            "womenCount": actual_gender_by_slug.get(slug, Counter()).get("women", 0),
            "menCount": actual_gender_by_slug.get(slug, Counter()).get("men", 0),
        }
        for field, expected in checks.items():
            if field in style and as_int(style[field]) != expected:
                validator.error(
                    f"data/styles.json style {slug!r}: {field}={style[field]!r}, "
                    f"expected {expected}"
                )

    plan_counts = {}
    for field in ("plans", "formulas", "guides"):
        value = plans_doc.get(field)
        if not isinstance(value, list):
            validator.error(f"data/outfit-plans.json: {field!r} must be an array")
            plan_counts[field] = 0
        else:
            plan_counts[field] = len(value)
    declared_counts = plans_doc.get("counts")
    if isinstance(declared_counts, dict):
        aliases = {
            "plans": ("plans", "planCount", "outfitPlans"),
            "formulas": ("formulas", "formulaCount"),
            "guides": ("guides", "guideCount"),
        }
        for field, names in aliases.items():
            for name in names:
                if name in declared_counts and as_int(declared_counts[name]) != plan_counts[field]:
                    validator.error(
                        f"data/outfit-plans.json: counts.{name}={declared_counts[name]!r}, "
                        f"expected {plan_counts[field]}"
                    )

    celebrity_ids = Counter(
        item.get("id") for item in celebrity if isinstance(item, dict)
    )
    for item_id, count in celebrity_ids.items():
        if count > 1:
            validator.error(f"data/celebrity_looks.json: duplicate id {item_id!r}")
    for index, item in enumerate(celebrity):
        if not isinstance(item, dict):
            validator.error(f"data/celebrity_looks.json[{index}]: must be an object")
            continue
        source_url = item.get("sourceUrl")
        if source_url not in (None, "") and not is_valid_url(source_url):
            validator.error(
                f"data/celebrity_looks.json[{index}]: sourceUrl must be an http(s) URL or empty"
            )

    contribution_count = 0
    contribution_ids: dict[str, str] = {}
    if CONTRIBUTIONS.exists():
        for path in sorted(CONTRIBUTIONS.glob("*.json")):
            doc = validator.load_json(path)
            if doc is None:
                continue
            if not isinstance(doc, list):
                validator.error(f"{path.relative_to(ROOT)}: top level must be an array")
                continue
            for index, item in enumerate(doc):
                contribution_count += 1
                item_id = item.get("id") if isinstance(item, dict) else None
                where = f"{path.relative_to(ROOT)} item id={item_id!r} index={index}"
                validate_item(
                    validator, item, where, style_by_slug, contribution=True
                )
                if isinstance(item_id, str):
                    if item_id in contribution_ids:
                        validator.error(
                            f"{where}: duplicate contribution id, first seen at "
                            f"{contribution_ids[item_id]}"
                        )
                    contribution_ids[item_id] = where

    print("Fashion Library validation")
    print(f"- outfits: {len(outfits)} (women {gender_counts.get('women', 0)}, men {gender_counts.get('men', 0)})")
    print(f"- styles: {len(styles)}")
    print(
        "- outfit plans: "
        f"{plan_counts['plans']} plans, {plan_counts['formulas']} formulas, "
        f"{plan_counts['guides']} guides"
    )
    print(f"- celebrity looks: {len(celebrity)}")
    print(f"- pending contributions: {contribution_count}")

    for warning in validator.warnings:
        print(f"WARNING: {warning}")
    if validator.errors:
        print(f"\nFAILED with {len(validator.errors)} error(s):", file=sys.stderr)
        for error in validator.errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("OK: all checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
