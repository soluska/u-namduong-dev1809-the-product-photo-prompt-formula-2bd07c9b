from pathlib import Path

ENTRY = (
    "FORMULA: '[PRODUCT], [ANGLE: 45-degree hero / top-down flat-lay / eye-level], "
    "on [BACKGROUND: seamless matte pastel / white sweep / textured stone], "
    "lit by [LIGHT: softbox key left + fill + rim / diffused window], "
    "shot on [LENS: 85mm f/8 / 50mm f/5.6], [STYLE: clean e-commerce / lifestyle editorial], "
    "centered, square crop, sharp label, true colors, soft shadow, generous negative space, "
    "no props, no hands, no text overlay, no watermark.' "
    "EXAMPLE: 'Matte black insulated bottle, 45-degree hero angle, on seamless warm-beige sweep, "
    "softbox key left with gentle rim light, 85mm f/8, clean e-commerce style, centered, square crop, "
    "sharp logo, true colors, soft shadow, negative space, no props, no hands, no text.'"
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
