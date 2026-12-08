"""Scene-Locked: The Milo Animation Formula.

A prompt formula that holds Milo the Orange Cat, the rain and the lantern's
hum steady across every scene of Milo the Orange Cat and the Rain Lantern.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only. Run: python3 main.py
"""

import os
from pathlib import Path

ENTRY = """CAT(paste verbatim in every scene prompt):Milo,small orange tabby,cream chest,white tail-tip,big amber eyes,green collar,bell,round ears,short legs.SOUND:soft piano,rain on tin roofs,lantern hum 60Hz,whisper narration,never dialogue.PROMPT:{CAT} in {PLACE},{ACTION},{LIGHT},{CAM},35mm,warm amber vs cool blue.CAM:slow push-in,cat eye-level,shallow depth.WORKFLOW:1 lock CAT+SOUND,2 board 6 beats w/ CAT+SOUND each,3 MJ stills --cref S1 --cw 100 16:9,4 RW animate 24fps,5 mix rain-12dB/hum-18dB,6 grade teal shadows/amber highs,7 verify CAT+SOUND per shot.TOOLS:Midjourney v6 --ar 16:9 --style raw,Runway Gen-4 24fps,ElevenLabs v3 whisper,DaVinci.S1:rainy street,CAT under awning,blue moonlight,rain loud,push-in.S2:CAT finds brass lantern in puddle,hum starts,glow wakes.S3:CAT carries lantern,amber spreads,hum steady.S4:rain eases,CAT meets moth,hum rises,piano swells.S5:street glows amber,CAT on doorstep,wide shot,hum steady.S6:CAT home,lantern on window,rain soft,hum low,glow stays,pull-back."""


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print("entry:", len(ENTRY), "chars ->", out)


if __name__ == "__main__":
    main()
