import numpy as np
from mcpcalculator.dice import (
    D8Face, DIE, CRIT, HIT, BLOCK, WILD, BLANK, SKULL,
    roll_dice, reroll_dice, explode_crits,
)

NEW = -2


class FakeRng:
    @staticmethod
    def choice(_die, size):
        return np.full(size, NEW)


def test_face_values_are_contiguous():
    assert [f.value for f in D8Face] == list(range(len(D8Face)))


def test_roll_dice_shape():
    assert roll_dice(5, 3).shape == (3, 5)
    assert roll_dice(2, 2).shape == (2, 2)


def test_roll_dice_doubled_faces_twice_as_likely():
    rolls = roll_dice(10, 10_000, np.random.default_rng(0))   # seeded: same result every run
    assert abs(np.count_nonzero(rolls == HIT) / rolls.size - 0.25) < 0.01


def test_reroll_respects_limit_and_faces():
    rolls = np.array([[BLANK, HIT, BLANK, BLANK, SKULL]])
    out = reroll_dice(rolls, max_rerolls=2, reroll_faces={BLANK, SHIELD}, _rng=FakeRng())
    assert out.tolist() == [[NEW, HIT, NEW, BLANK, SKULL]]


def test_explode_adds_one_die_per_crit():
    rolls = np.array([[CRIT, CRIT, HIT],
                      [HIT, BLOCK, WILD],
                      [CRIT, SKULL, HIT]])
    out = explode_crits(rolls, _rng=FakeRng())
    assert np.count_nonzero(out[:, 3:] == NEW, axis=1).tolist() == [2, 0, 1]
