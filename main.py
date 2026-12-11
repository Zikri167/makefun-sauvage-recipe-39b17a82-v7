import os
from pathlib import Path

ENTRY = (
    "SAUVAGE AT HOME: DIY, public notes, not Dior: 20g at 20% = "
    "4.00g concentrate + 16.00g ethanol 96%. 0.01g scale, pipettes, "
    "strips, glass bottle. Bergamot top; heart lavender/pepper/anise; "
    "base ambroxan/vanilla. Calabrian bergamot FCF 0.64g 16%; lavender "
    "oil 1.08g 27%; Sichuan pepper 10% in IPM 0.48g 12%; star anise "
    "10% in IPM 0.20g 5%; ambroxan powder 1.40g 35%; vanilla absolute "
    "0.20g 5%. 10% IPM = 1g material + 9g IPM. Halve/double to scale. "
    "Steps: 1) Dissolve ambroxan in 10.00g ethanol till clear; no "
    "heat. 2) Add vanilla+lavender, then pepper+anise dilutions. "
    "3) Bergamot last; cap, shake 30s. 4) Macerate 21d dark, shake "
    "daily; strip-test d3/7/14/21, log balance. 5) Add last 6.00g ethanol; rest "
    "7d dark. 6) Label name/date/20%. Safety: external only; "
    "patch-test inner elbow 48h; wash/stop if red/itchy; avoid eyes; "
    "allergens linalool/limonene; FCF low-phototoxic: avoid sun on "
    "sprayed skin; flammable: no flame/sparks, recap each step, "
    "ventilate; store upright cool/dark away heat/children."
)


def main() -> None:
    tujuan = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output") / "entry.txt"
    tujuan.parent.mkdir(parents=True, exist_ok=True)
    tujuan.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
