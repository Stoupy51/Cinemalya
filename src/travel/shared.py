""" The last path built, kept for the next launches of the same one.

`execute as @a` launches the same path once per player, all in the same command sequence, which has room for building it once.
The path is known again by its arguments and by where the command ran, so replaying a command builds nothing either.
"""
# Imports
from stewbeet import write_versioned_function

# Constants
BUILD_SCORES: tuple[str, ...] = ("count", "segments", "pieces", "duration", "smoothing", "ease_path", "spare", "last_yaw", "path")
""" The scores of the launch that building the path reads. """


# Functions
def save_scores(ns: str, place: str) -> str:
	""" Commands that write BUILD_SCORES under a path of `<ns>:work`. """
	return "\n".join(f"execute store result storage {ns}:work {place}.{score} int 1 run scoreboard players get #{score} {ns}.data" for score in BUILD_SCORES)


def load_scores(ns: str, place: str) -> str:
	""" Commands that read them back. """
	return "\n".join(f"execute store result score #{score} {ns}.data run data get storage {ns}:work {place}.{score}" for score in BUILD_SCORES)


def as_macro(commands: str) -> str:
	""" The same commands, each a line of a macro. """
	return "\n".join(f"${line}" for line in commands.splitlines())


def write_shared(ns: str, version: str) -> None:
	""" Recognizing a path, keeping what its launch worked out, and reusing it. """
	write_versioned_function("travel/shared/find", f"""
#> find
#
# @executed			as & at the player, or anywhere at all for a detached camera
#
# @input storage	{ns}:work args : the arguments, before their waypoints are normalized
# @output storage	{ns}:work key : everything the path depends on
# @output score		#new {ns}.data : 0 when the last path built is the same one
#

data modify storage {ns}:work key set value {{}}
data modify storage {ns}:work key.args set from storage {ns}:work args

# A first waypoint without a rotation takes the one of the player, and `at` is read from where the command runs
execute unless data storage {ns}:work args.waypoints[0].rot unless data storage {ns}:work args.waypoints[0].args[4] run data modify storage {ns}:work key.facing set from entity @s Rotation
execute if data storage {ns}:work args.waypoints[].at run function {ns}:v{version}/travel/shared/read_place

# Writing a value over the same one is a failure
data modify storage {ns}:work compared set value {{}}
data modify storage {ns}:work compared set from storage {ns}:work shared.key
execute store success score #new {ns}.data run data modify storage {ns}:work compared set from storage {ns}:work key
""")

	write_versioned_function("travel/shared/read_place", f"""
function {ns}:v{version}/travel/waypoints/look_ahead
execute summon marker run function {ns}:v{version}/travel/waypoints/read_here
data modify storage {ns}:work key.place set from storage {ns}:work wp
""")

	write_versioned_function("travel/shared/keep", f"""
#> keep
#
# @description		Keep a path just normalized and budgeted. Its frames join it once `travel/build` made them.
#

scoreboard players add #shared {ns}.data 1
scoreboard players operation #path {ns}.data = #shared {ns}.data
data modify storage {ns}:work shared set value {{}}
data modify storage {ns}:work shared.key set from storage {ns}:work key
data modify storage {ns}:work shared.args set from storage {ns}:work args
{save_scores(ns, "shared.scores")}
""")

	write_versioned_function("travel/shared/load", f"""
#> load
#
# @description		Take the arguments and the scores of the path kept, in place of working them out again.
#

data modify storage {ns}:work args set from storage {ns}:work shared.args
{load_scores(ns, "shared.scores")}
""")

	write_versioned_function("travel/shared/keep_frames", f"""
data modify storage {ns}:work shared.frames set from storage {ns}:work frames
execute store result storage {ns}:work shared.hold int 1 run scoreboard players get #hold_total {ns}.data
""")

	write_versioned_function("travel/shared/load_frames", f"""
data modify storage {ns}:work frames set from storage {ns}:work shared.frames
execute store result score #hold_total {ns}.data run data get storage {ns}:work shared.hold
""")

