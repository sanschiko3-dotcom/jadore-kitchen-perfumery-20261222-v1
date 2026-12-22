"""Kitchen Perfumery: An Inspired-by J'adore Recipe — make.fun entry.

An original inspired-by blend (not the proprietary formula) that covers
every named note family: a bright pear-melon-magnolia opening, a big
white-floral heart, and a warm musk-vanilla base, all in drops a beginner
can count at a kitchen table.
"""

import os
from pathlib import Path

ENTRY = (
    "Golden Hour, inspired by J'adore (an original blend, not the formula) "
    "— one 10 ml bottle: 8 g perfumer's alcohol + 0.5 g dipropylene glycol. "
    "Base: 6 drops vanilla, 4 musk, 3 cedarwood, 2 blackberry. Heart: "
    "6 jasmine, 4 lily-of-the-valley, 3 tuberose, 2 freesia, 2 rose, "
    "2 orchid, 1 plum, 1 violet. Top: 4 pear, 2 melon, 3 magnolia, "
    "2 peach, 2 mandarin, 2 bergamot (all fragrance oils). Stir the base "
    "into the alcohol, add the heart, then the top, cap and shake "
    "30 seconds. Macerate 14 days in a dark cupboard, shaking daily, "
    "then rest 2 days; it opens bright and pear-like, then settles into "
    "warm vanilla musk. Patch-test one drop inside the "
    "elbow for 24 hours first; skip it if the skin itches or reddens."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
