# MCPCalculator App
# Created by: Zofia Lesniak

from pydantic import BaseModel, Field
from .dice import *


class Profile(BaseModel):
    dice_number: int
    successes_pool: set[D8Face]
    count_opposing_skulls: bool = False
    criticals_explode_twice: bool = False
    can_mod_skulls: bool = False
    treat_skull_as_crits: int = 0
    treat_skull_as_wilds: int = 0


class AttackerProfile(Profile):
    dice_number: int = Field(5, ge=0, le=40)
    successes_pool: set[D8Face] = {CRIT, WILD, HIT}
    pierce: set[D8Face] = set()


class DefenderProfile(Profile):
    dice_number: int = Field(3, ge=0, le=20)
    successes_pool: set[D8Face] = {CRIT, WILD, BLOCK}
