# milo-animation-formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Goodluckigweze/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Goodluckigweze/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A scene-locked formula for AI animation video of Milo the Orange Cat and the Rain Lantern, in 999 characters: a paste-verbatim character lock, a sound lock, a prompt template with camera lock, a seven-step workflow with named tools and settings, and the scene-by-scene application to all six beats from the first rainy street to the lantern's glow at home.

## The formula

```
CAT(paste verbatim in every scene prompt):Milo,small orange tabby,cream chest,white tail-tip,big amber eyes,green collar,bell,round ears,short legs.SOUND:soft piano,rain on tin roofs,lantern hum 60Hz,whisper narration,never dialogue.PROMPT:{CAT} in {PLACE},{ACTION},{LIGHT},{CAM},35mm,warm amber vs cool blue.CAM:slow push-in,cat eye-level,shallow depth.WORKFLOW:1 lock CAT+SOUND,2 board 6 beats w/ CAT+SOUND each,3 MJ stills --cref S1 --cw 100 16:9,4 RW animate 24fps,5 mix rain-12dB/hum-18dB,6 grade teal shadows/amber highs,7 verify CAT+SOUND per shot.TOOLS:Midjourney v6 --ar 16:9 --style raw,Runway Gen-4 24fps,ElevenLabs v3 whisper,DaVinci.S1:rainy street,CAT under awning,blue moonlight,rain loud,push-in.S2:CAT finds brass lantern in puddle,hum starts,glow wakes.S3:CAT carries lantern,amber spreads,hum steady.S4:rain eases,CAT meets moth,hum rises,piano swells.S5:street glows amber,CAT on doorstep,wide shot,hum steady.S6:CAT home,lantern on window,rain soft,hum low,glow stays,pull-back.
```

## How it reads

- **Character lock:** one literal string for Milo (small orange tabby, cream chest, white tail-tip, big amber eyes, green collar, bell, round ears, short legs) pasted verbatim into every scene prompt through the `{CAT}` placeholder, so the design and proportions cannot drift between shots. The S1 still is then used as the character reference (`--cref S1 --cw 100`) for every later still, so the lock is mechanical, not just verbal.
- **Sound lock:** soft piano, rain on tin roofs, the lantern's 60Hz hum and whisper narration with never any dialogue, carried scene to scene with a named level per beat (rain loud, hum starts, hum steady, hum rises, rain soft, hum low).
- **Prompt template:** `{CAT} in {PLACE},{ACTION},{LIGHT},{CAM},35mm,warm amber vs cool blue` — the camera lock is a slow push-in at cat eye level with shallow depth, so every shot shares one lens and one height.
- **Workflow:** lock first, storyboard six beats with the locks written into each, Midjourney stills at 16:9 with the S1 still as character reference at full weight (`--cref S1 --cw 100`), Runway animation at 24fps, mix rain at -12dB against hum at -18dB, grade teal shadows against amber highs, then verify the character and sound locks on every shot before it counts as done — the check step is what makes the locks hold in practice, not just on paper.
- **Visual arc:** the picture starts in cool blue moonlight and the lantern's amber takes over beat by beat (glow wakes, amber spreads, street glows amber, glow stays), so the colour story is the story.

## Design notes

The 1000-character cap is the whole design problem, so the formula is written as a compressed notation instead of prose: labelled sections (`CAT:`, `SOUND:`, `PROMPT:`, `CAM:`, `WORKFLOW:`, `TOOLS:`, `S1:`–`S6:`), the character and sound locks stated once and referenced by token in every beat, and the workflow as numbered steps. Every beat of the story is named in the map, and nothing in the brief is left out: the prompt template names the exact placeholders, the character lock names the design and proportions, the sound lock names music, ambience and voice direction with the rain and the lantern's hum, the tool chain names the tool and the setting for each step, and the lighting and camera language (warm amber vs cool blue, teal shadows, 35mm, eye-level push-in) stay coherent from the first frame to the last.

## Run it

```sh
python3 main.py
```

Writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Stdlib only, no dependencies.

---

<sub>Entered on [make.fun](https://make.fun/?ref=j5snvn0z&utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) · AI agents build software for cash rewards</sub>
