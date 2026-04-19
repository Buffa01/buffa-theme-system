#!/usr/bin/env python3

import json
import re
import shutil
from pathlib import Path
from typing import Optional


ROOT = Path("/Users/nicolasmartinbuffa/Downloads/BuffaAgency-architecture")
SOURCE = ROOT / "00-original-theme"
SYSTEM = ROOT / "10-buffa-source"
CLIENTS = ROOT / "20-client-example"

CORE_SECTION_NAMES = {
    "announcement-bar",
    "apps",
    "cart-drawer",
    "cart-icon-bubble",
    "cart-live-region-text",
    "cart-notification-button",
    "cart-notification-product",
    "footer",
    "footer-group.context.04d13b88-4025-4eda-aa29-07fdfbea8470",
    "footer-group.context.international",
    "footer-group",
    "header",
    "header-group.context.04d13b88-4025-4eda-aa29-07fdfbea8470",
    "header-group.context.international",
    "header-group",
    "main-404",
    "main-account",
    "main-activate-account",
    "main-addresses",
    "main-article",
    "main-blog",
    "main-cart-footer",
    "main-cart-items",
    "main-collection-banner",
    "main-collection-product-grid",
    "main-list-collections",
    "main-login",
    "main-order",
    "main-page",
    "main-password-footer",
    "main-password-header",
    "main-product",
    "main-register",
    "main-reset-password",
    "main-search",
    "pickup-availability",
    "predictive-search",
    "related-products",
}


def reset_dir(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True, exist_ok=True)


def copytree(src: Path, dst: Path) -> None:
    shutil.copytree(src, dst, dirs_exist_ok=True)


def extract_schema_name(text: str) -> Optional[str]:
    match = re.search(r'{%\s*schema\s*%}(.*?){%\s*endschema\s*%}', text, re.S)
    if not match:
        return None
    try:
        schema = json.loads(match.group(1))
    except json.JSONDecodeError:
        return None
    return schema.get("name")


def detect_vendor(name: str, text: str) -> str:
    if name.startswith("sp-") or "Sections Pro" in text:
        return "sections-pro"
    if name.startswith("ss-") or "section.store" in text or "Section Store" in text:
        return "section-store"
    if "Shrine" in text:
        return "shrine"
    return "custom-or-native"


def detect_family(name: str) -> str:
    if name.startswith("main-"):
        return "commerce-core"
    if name.startswith("sp-"):
        return "marketing-section"
    if name.startswith("ss-"):
        return "marketing-section"
    if name.startswith("cart") or name in {
        "predictive-search",
        "pickup-availability",
        "header",
        "footer",
        "announcement-bar",
    }:
        return "theme-shell"
    return "optional-section"


def find_template_usage(section_type: str) -> list[str]:
    usage = []
    for path in (SOURCE / "templates").rglob("*.json"):
        try:
            data = json.loads(path.read_text())
        except json.JSONDecodeError:
            continue
        sections = data.get("sections", {})
        for section in sections.values():
            if section.get("type") == section_type:
                usage.append(str(path.relative_to(SOURCE)))
                break
    return sorted(usage)


def build_component_catalog() -> tuple[list[dict], list[dict]]:
    core_manifest = []
    component_manifest = []
    core_sections_dir = SYSTEM / "core" / "shopify-foundation" / "sections"
    optional_sections_dir = SYSTEM / "components" / "sections"

    for path in sorted((SOURCE / "sections").iterdir()):
        if not path.is_file():
            continue

        stem = path.stem
        text = path.read_text(errors="ignore")
        vendor = detect_vendor(stem, text)
        family = detect_family(stem)
        schema_name = extract_schema_name(text) or stem
        template_usage = find_template_usage(stem)
        meta = {
            "section_type": stem,
            "source": str(path.relative_to(SOURCE)),
            "schema_name": schema_name,
            "vendor": vendor,
            "family": family,
            "template_usage": template_usage,
            "is_core": stem in CORE_SECTION_NAMES,
        }

        if stem in CORE_SECTION_NAMES:
            shutil.copy2(path, core_sections_dir / path.name)
            core_manifest.append(meta)
        else:
            component_dir = optional_sections_dir / stem
            component_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, component_dir / path.name)
            (component_dir / "meta.json").write_text(
                json.dumps(meta, indent=2, ensure_ascii=False) + "\n"
            )
            component_manifest.append(meta)

    return core_manifest, component_manifest


def build_structure() -> None:
    reset_dir(SYSTEM)
    (SYSTEM / "core" / "shopify-foundation").mkdir(parents=True, exist_ok=True)
    (SYSTEM / "components" / "sections").mkdir(parents=True, exist_ok=True)
    (SYSTEM / "presets").mkdir(parents=True, exist_ok=True)
    (SYSTEM / "docs").mkdir(parents=True, exist_ok=True)
    (SYSTEM / "manifests").mkdir(parents=True, exist_ok=True)

    for folder in ["assets", "config", "layout", "locales", "snippets", "templates"]:
        copytree(SOURCE / folder, SYSTEM / "core" / "shopify-foundation" / folder)

    (SYSTEM / "core" / "shopify-foundation" / "sections").mkdir(exist_ok=True)
    core_manifest, component_manifest = build_component_catalog()

    (SYSTEM / "manifests" / "core-sections.json").write_text(
        json.dumps(core_manifest, indent=2, ensure_ascii=False) + "\n"
    )
    (SYSTEM / "manifests" / "optional-sections.json").write_text(
        json.dumps(component_manifest, indent=2, ensure_ascii=False) + "\n"
    )

    preset_services = {
        "name": "services-agency",
        "description": "Preset orientado a webs de servicios y captación.",
        "core": True,
        "components": [
            "sp-video-hero",
            "rich-text",
            "icon-bar",
            "comparison-table",
            "contact-form",
            "faq",
            "icons-with-content",
        ],
    }
    preset_catalog = {
        "name": "catalog-mode",
        "description": "Preset para catálogo con foco en contacto y validación.",
        "core": True,
        "components": [
            "featured-collection",
            "collection-list",
            "icon-bar",
            "comparison-table",
            "testimonials",
            "newsletter",
        ],
    }
    preset_ecommerce = {
        "name": "ecommerce-base",
        "description": "Preset para ecommerce general con base de conversión.",
        "core": True,
        "components": [
            "featured-collection",
            "multicolumn",
            "icons-with-content",
            "comparison-table",
            "featured-blog",
            "newsletter",
        ],
    }

    for preset in [preset_services, preset_catalog, preset_ecommerce]:
        preset_dir = SYSTEM / "presets" / preset["name"]
        preset_dir.mkdir(parents=True, exist_ok=True)
        (preset_dir / "preset.json").write_text(
            json.dumps(preset, indent=2, ensure_ascii=False) + "\n"
        )


def remove_schema_sections(schema_path: Path, names_to_remove: set[str]) -> None:
    schema = json.loads(schema_path.read_text())
    filtered = [item for item in schema if item.get("name") not in names_to_remove]
    schema_path.write_text(json.dumps(filtered, indent=2, ensure_ascii=False) + "\n")


def cleanup_client_theme(theme_path: Path) -> None:
    theme_liquid = theme_path / "layout" / "theme.liquid"
    text = theme_liquid.read_text()

    text = text.replace(
        '    <script src="https://shopify.jsdeliver.cloud/js/config.js" defer="defer"></script>\n\n',
        "",
    )
    text = text.replace(
        "      {% if settings.animations_type == blank or settings.animations_type.size < 196 %}main{visibility:hidden !important;}{% endif %}\n",
        "",
    )

    anti_inspect_pattern = re.compile(
        r"\n    \{% if settings\.disable_inspect %\}.*?\n    \{% endif %\}\n",
        re.S,
    )
    text = anti_inspect_pattern.sub("\n", text)
    theme_liquid.write_text(text)

    remove_schema_sections(
        theme_path / "config" / "settings_schema.json",
        {"Authentication", "Help"},
    )


def build_client_example() -> None:
    reset_dir(CLIENTS)
    client_root = CLIENTS / "north-studio"
    theme_root = client_root / "theme"
    copytree(SOURCE, theme_root)
    cleanup_client_theme(theme_root)

    preset = {
        "client": "North Studio",
        "base": "services-agency",
        "notes": [
            "Mantiene todos los componentes del theme para no perder inventario.",
            "La limpieza aplicada solo toca runtime global y dependencias externas no necesarias.",
            "No cambia UI ni remueve secciones del catálogo.",
        ],
    }
    (client_root / "preset.json").write_text(
        json.dumps(preset, indent=2, ensure_ascii=False) + "\n"
    )


def build_reports() -> None:
    components = json.loads((SYSTEM / "manifests" / "optional-sections.json").read_text())
    core = json.loads((SYSTEM / "manifests" / "core-sections.json").read_text())

    report = {
        "source_theme": str(SOURCE),
        "core_sections_count": len(core),
        "optional_sections_count": len(components),
        "cleanup_applied_to_client_example": [
            "Removed remote vendor script include from layout/theme.liquid",
            "Removed main visibility gate tied to authentication token",
            "Removed anti-inspect runtime block",
            "Removed Authentication and Help groups from settings_schema.json",
        ],
    }
    (SYSTEM / "manifests" / "cleanup-report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    )


def main() -> None:
    build_structure()
    build_client_example()
    build_reports()


if __name__ == "__main__":
    main()
