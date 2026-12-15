#!/usr/bin/env python3
"""Write a reusable AI image formula that keeps one character recognisable.

The idea is to separate identity from scene. A short block of frozen
descriptors pins down the face, rendering style, palette, and lighting,
while bracketed slots carry everything that is allowed to change from
picture to picture: pose, wardrobe, setting, and camera. Because the
frozen text is pasted verbatim into every prompt (together with the same
seed and reference image), the generator keeps returning the same person
instead of inventing a near lookalike each time. Swapping in a different
frozen face block reuses the whole recipe for a new character, and a
final checklist catches drift before an image is accepted. In short:
lock identity once, then vary only the scene around it.
"""

import os

ENTRY = "\n".join(
    [
        "FREEZE locks verbatim; change slots only; same seed+reference.",
        "FACE-Nia,29: long-oval,cheekbones,narrow chin; tan porous skin; wide-set upturned almond dark-brown eyes,1 eye-width apart; thick brows,6mm scar left brow; straight nose; thin upper/full lower lip,tooth gap; mole 1cm below left eye; black centre-part chin bob,widow's peak,right behind ear.",
        "STYLE+LIGHT: flat gouache,dry-brush grain,ink edges,never photo; ONLY teal#0F766E/ochre#D97706/cream#FFF7ED/ink#1C1917; 3200K key upper-left 45°,soft shadow right,cream rim right,contrast 3:1.",
        "TEMPLATE:'[FACE]+[STYLE+LIGHT] [POSE=arms crossed] [WARDROBE=ochre jacket] [SCENE=cream studio] [CAMERA=50mm eye-level waist-up],same face,no text/glasses.' Swap FACE=reuse anyone.",
        "SCENES locks same:1)market,holding mangoes,teal apron;2)bus stop,teal umbrella,ochre jacket;3)easel,painting,sleeves rolled.",
        "CHECK:scar+mole left? eyes wide/upturned? bob/peak? ≤4 hex,grain even? key left/rim right? 5 fingers? NO=re-roll seed,slots only,never edit locks.",
    ]
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
