# Yakuza Kiwami (0100C9801FEE6000): the rewriter's patches of this game's own builds.
# CUTS are data rows in patches.tsv (the rewriter's patch tables); this file holds only their binding.
BINDING = [
    {'what': "Yakuza Kiwami's interval hook: 1 but for the cutscenes' requests", 'now': 'build', 'goal': 'build', 'purpose': 'frame rate',
     'why': "the hook and the sequence manager's stack layout are this build's code; other RGG Studio games of this engine would need their own reading",
     'checked': 'the stack read on the phone in streets, fights, a minigame and a story cutscene (DM_CTL peek)'},
]
