"""Write an inspired-by Santal 33 kitchen formula to /output/entry.txt.

A 9.00 g concentrate (top 1.20 g, heart 1.65 g, base 6.15 g) cut to
18% parfum: creamy sandalwood and cedar, cardamom-violet lift, iris
powder, a whisper of birch-tar leather, ambrox warmth.
Weights sum to 9.00 g; potent materials enter pre-diluted in DPG.
"""

import os

TEXT = """Sandalwood Bench No.33 (inspired-by, not the original)
Concentrate 9.00g. Top: cardamom EO 0.35, violet leaf absolute 10% in DPG 0.60, bergamot FCF 0.25.
Heart: alpha-isomethyl ionone 0.90, alpha-ionone 0.45, papyrus EO 0.30.
Base: Australian sandalwood EO 2.20, Atlas cedarwood 1.20, Virginia cedarwood 0.50, Iso E Super 1.10, ambroxan 0.40, ethylene brassylate 0.55, labdanum absolute 10% in DPG 0.15, birch tar 1% in DPG 0.05.
Method: weigh base, then heart, then top into amber glass; stir until ambroxan clears. Rest concentrate 7 days dark. Dilute 9.00g in 41.00g perfumer's alcohol (18% parfum), macerate 3-4 weeks cool and dark, shake daily the first week, filter, rest 48h before bottling.
Safety: patch-test one spray on inner elbow, wait 24h; stop if red or itchy. Keep from eyes, flames and children; check each supplier's IFRA limit before scaling up."""

LIMIT = 1000
OUTPUT = "/output/entry.txt"


def main():
    assert 1 <= len(TEXT) <= LIMIT, len(TEXT)
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
