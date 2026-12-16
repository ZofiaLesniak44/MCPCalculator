# MCPCalculator App
# Created by: Zofia Lesniak

from enum import IntEnum
from collections.abc import Collection
import numpy as np


class D8Face(IntEnum):
    CRIT = 0
    HIT = 1
    BLOCK = 2
    WILD = 3
    BLANK = 4
    SKULL = 5


UNUSED = -1

CRIT, HIT, BLOCK, WILD, BLANK, SKULL = D8Face
DIE = np.array([CRIT, HIT, HIT, BLOCK, WILD, BLANK, BLANK, SKULL])
FACE_NAMES = np.array([f.name for f in D8Face] + ["-"])

# rng = np.random.default_rng(seed=42)
rng = np.random.default_rng()


def roll_dice(
        dice_to_roll: int,
        runs: int = 5,
        _rng: np.random.Generator = rng
) -> np.ndarray:
    return _rng.choice(DIE, size=(runs, dice_to_roll))


def reroll_dice(
        rolls: np.ndarray,
        max_rerolls: int,
        reroll_faces: Collection[D8Face] | None,
        _rng: np.random.Generator = rng
) -> np.ndarray:
    if not reroll_faces or max_rerolls == 0:
        return rolls
    reroll = np.isin(rolls, list(reroll_faces))
    reroll &= np.cumsum(reroll, axis=1) <= max_rerolls  # first N matching dice per run
    return np.where(reroll, _rng.choice(DIE, size=rolls.shape), rolls)


def explode_crits(
        rolls: np.ndarray,
        dice_per_crit: int = 1,
        _rng: np.random.Generator = rng
) -> np.ndarray:
    crits = np.count_nonzero(rolls == CRIT, axis=1) * dice_per_crit
    extra_dice = roll_dice(crits.max(), len(rolls), _rng)
    used = np.arange(extra_dice.shape[1]) < crits[:, None]
    extra_dice = np.where(used, extra_dice, UNUSED)
    return np.concatenate([rolls, extra_dice], axis=1)


def print_total_face_rolls(roll: np.ndarray):
    face_counts = np.bincount(roll.ravel(), minlength=len(D8Face))

    for face in D8Face:
        print(f"{face.name:6} {face_counts[face]:6}  {face_counts[face] / roll.size:.2%}")
