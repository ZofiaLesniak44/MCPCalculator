# MCPCalculator App
# Created by: Zofia Lesniak

from pydantic import BaseModel, Field
from .dice import *


class Reroll(BaseModel):
    count: int = Field(ge=1)
    faces: list[D8Face] = Field(min_length=1)


class Profile(BaseModel):
    dice_number: int
    successes_pool: set[D8Face]
    count_opposing_skulls: bool = False
    wilds_count_twice: bool = False
    criticals_additional_dice: int = 1
    can_mod_skulls: bool = False
    treat_skull_as_crits: int = 0
    treat_skull_as_wilds: int = 0
    rerolls: list[Reroll] = []
    reroll_enemy: list[Reroll] = []
    recall: bool = False
    on_wild_set_success: bool = False
    enemy_cant_mod: bool = False
    enemy_cant_crit: bool = False


class AttackerProfile(Profile):
    dice_number: int = Field(5, ge=0, le=40)
    successes_pool: set[D8Face] = {CRIT, WILD, HIT}
    pierce: dict[D8Face, D8Face] = {}
    for_wild_get_success: bool = False
    for_wild_crit_get_success: bool = False


class DefenderProfile(Profile):
    dice_number: int = Field(3, ge=0, le=20)
    successes_pool: set[D8Face] = {CRIT, WILD, BLOCK}
    cover: bool = False
    damage_reduction: int = 0
    dr_has_min: bool = False
    reverse_pierce: bool = False
    blank_enemy_wilds: bool = False
