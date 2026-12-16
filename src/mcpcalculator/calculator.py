# MCPCalculator App
# Created by: Zofia Lesniak


from .dice import *


rolls = roll_dice(5, 5)
# reroll_dice(rolls, 2, {BLANK, BLOCK})
print(FACE_NAMES[rolls])
rolls = explode_crits(rolls)
print(FACE_NAMES[rolls])
# print_total_face_rolls(rolls)


# rolls = rng.choice(DIE, size=(10_000, 5))
# hits = (rolls == HIT).sum(axis=1)
# counta = sum(1 for x in hits if x == 5)
# print(hits)
# print(counta)
