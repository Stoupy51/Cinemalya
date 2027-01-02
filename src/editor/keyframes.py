""" The keyframes of the editor: placing, selecting, moving and removing them, their numbers and the trail between them.

A keyframe is a waypoint of `<ns>:editor keyframes` with an `id` of its own, which its number display holds in the score `<ns>.data`.
The score `<ns>.selected` of an editor is the id of the keyframe their next clicks act on, the last one when they selected none.
"""
# Imports
from stewbeet import write_versioned_function

from ..limits import MAX_WAYPOINTS

# Constants
TRAIL_PERIOD: int = 10
""" Ticks between two dots sent down each segment of the trail. """

TRAIL_COLOR: int = 0xFFC832
""" Gold, as an RGB int. """

AIM_RANGE: float = 64
""" Blocks from which a number can be selected, about as far as a client draws it. """

AIM_RADIUS: float = 0.5
AIM_SPREAD: float = 0.06
""" How far from the line of sight a number may be: a radius in blocks, then a share of the distance once that is wider. """


# Functions
def aim_steps() -> list[tuple[float, float]]:
	""" Distance and radius of the spheres covering the line of sight.

	>>> aim_steps()[:2], aim_steps()[-1][0] <= AIM_RANGE
	([(1, 0.5), (1.5, 0.5)], True)
	"""
	steps: list[tuple[float, float]] = []
	distance: float = 1
	while distance <= AIM_RANGE:
		radius: float = max(AIM_RADIUS, distance * AIM_SPREAD)
		steps.append((round(distance, 2), round(radius, 2)))
		distance += radius
	return steps


def write_keyframes(ns: str, version: str) -> None:
	""" Every change made to the path, each ending on `refresh`. """
	def said(before: str, after: str, color: str = "gold", score: str = "#target_n") -> str:
		""" Command that shows a message around a number, the one of the keyframe just changed by default. """
		number: str = f'{{score:{{name:"{score}",objective:"{ns}.data"}},color:"yellow"}}'
		return f'title @s actionbar [{{text:"{before}",color:"gold"}},{number},{{text:"{after}",color:"{color}"}}]'

	write_versioned_function("editor/place", f"""
#> place
#
# @executed			as & at the player
#
# @description		Record the player's eyes and rotation as the next keyframe. Sneaking lowers the eyes, so
#					the eye anchor is read off the number display rather than computed from the feet.
#

execute if score #keyframes {ns}.data matches {MAX_WAYPOINTS}.. run return run title @s actionbar {{text:"The path is full ({MAX_WAYPOINTS} keyframes)",color:"red"}}
scoreboard players add #keyframes {ns}.data 1
scoreboard players add #keyframe_id {ns}.data 1
execute anchored eyes positioned ^ ^ ^ summon text_display run function {ns}:v{version}/editor/label
data modify storage {ns}:editor new.rot set from entity @s Rotation
data modify storage {ns}:editor keyframes append from storage {ns}:editor new
function {ns}:v{version}/editor/refresh
{said("Keyframe ", " placed", score="#keyframes")}
playsound minecraft:ui.button.click master @s ~ ~ ~ 0.5 1.6
""")

	write_versioned_function("editor/label", f"""
#> label
#
# @executed			as the number display, summoned on the player's eyes
#
# @output storage	{ns}:editor new : {{id:int,pos:[x,y,z]}}, the keyframe being placed
#

tag @s add {ns}.keyframe
scoreboard players operation @s {ns}.data = #keyframe_id {ns}.data
data modify entity @s billboard set value "center"
data modify entity @s see_through set value 1b
data modify entity @s transformation.scale set value [2.0f,2.0f,2.0f]
data modify storage {ns}:editor new set value {{}}
execute store result storage {ns}:editor new.id int 1 run scoreboard players get #keyframe_id {ns}.data
data modify storage {ns}:editor new.pos set from entity @s Pos
""")

	write_versioned_function("editor/target", f"""
#> target
#
# @executed			as the player
#
# @output score		#target {ns}.data : the id of the keyframe they selected, or of the last one
# @output storage	{ns}:editor target.id : the same
#

execute store result score #target {ns}.data run data get storage {ns}:editor keyframes[-1].id
execute if score @s {ns}.selected matches 1.. run scoreboard players operation #target {ns}.data = @s {ns}.selected
execute store result storage {ns}:editor target.id int 1 run scoreboard players get #target {ns}.data
""")

	write_versioned_function("editor/move", f"""
#> move
#
# @executed			as & at the player, who selected a keyframe
#
# @description		Bring the selected keyframe to the player's eyes and rotation, then unselect it.
#

function {ns}:v{version}/editor/target
execute anchored eyes positioned ^ ^ ^ summon marker run function {ns}:v{version}/editor/read_eyes
function {ns}:v{version}/editor/move_to with storage {ns}:editor target
scoreboard players reset @s {ns}.selected
function {ns}:v{version}/editor/refresh
{said("Keyframe ", " moved here")}
playsound minecraft:ui.button.click master @s ~ ~ ~ 0.5 1.6
""")

	write_versioned_function("editor/read_eyes", f"""
data modify storage {ns}:editor eyes set from entity @s Pos
kill @s
""")

	write_versioned_function("editor/move_to", f"""
$data modify storage {ns}:editor keyframes[{{id:$(id)}}].pos set from storage {ns}:editor eyes
$data modify storage {ns}:editor keyframes[{{id:$(id)}}].rot set from entity @s Rotation
$execute anchored eyes positioned ^ ^ ^ run tp @e[type=text_display,tag={ns}.keyframe,scores={{{ns}.data=$(id)}},limit=1] ~ ~ ~
""")

	write_versioned_function("editor/remove", f"""
#> remove
#
# @executed			as & at the player
#
# @description		Remove the keyframe they selected, or the last one. The path flies straight on between its neighbours.
#

execute if score #keyframes {ns}.data matches ..0 run return run title @s actionbar {{text:"No keyframe to remove",color:"red"}}
function {ns}:v{version}/editor/target
function {ns}:v{version}/editor/take_out with storage {ns}:editor target
function {ns}:v{version}/editor/refresh
{said("Keyframe removed, ", " left", score="#keyframes")}
playsound minecraft:ui.button.click master @s ~ ~ ~ 0.5 0.8
""")

	write_versioned_function("editor/take_out", f"""
$kill @e[type=text_display,tag={ns}.keyframe,scores={{{ns}.data=$(id)}}]
$data remove storage {ns}:editor keyframes[{{id:$(id)}}]
$scoreboard players reset @a[scores={{{ns}.selected=$(id)}}] {ns}.selected
execute store result score #keyframes {ns}.data run data get storage {ns}:editor keyframes

# The keyframe that is first now has none to teleport from
data remove storage {ns}:editor keyframes[0].tp
""")

	write_versioned_function("editor/toggle_teleport", f"""
#> toggle_teleport
#
# @executed			as & at the player
#
# @description		Mark the keyframe they selected, or the last one, as reached by teleport, or unmark it.
#					A teleport has no line leading to it.
#

function {ns}:v{version}/editor/target
execute store result score #first {ns}.data run data get storage {ns}:editor keyframes[0].id
execute if score #target {ns}.data = #first {ns}.data run return run title @s actionbar {{text:"A teleport needs a keyframe to leave from",color:"red"}}
function {ns}:v{version}/editor/flip_teleport with storage {ns}:editor target
function {ns}:v{version}/editor/refresh
execute if score #teleport {ns}.data matches 0 run {said("Keyframe ", " is flown to again")}
execute if score #teleport {ns}.data matches 0 run playsound minecraft:ui.button.click master @s ~ ~ ~ 0.5 0.8
execute if score #teleport {ns}.data matches 1 run {said("Keyframe ", " is reached by teleport", "aqua")}
execute if score #teleport {ns}.data matches 1 run playsound minecraft:entity.enderman.teleport master @s ~ ~ ~ 0.4 1.4
""")

	write_versioned_function("editor/flip_teleport", f"""
$execute store success score #teleport {ns}.data unless data storage {ns}:editor keyframes[{{id:$(id)}}].tp
$execute if score #teleport {ns}.data matches 0 run data remove storage {ns}:editor keyframes[{{id:$(id)}}].tp
$execute if score #teleport {ns}.data matches 1 run data modify storage {ns}:editor keyframes[{{id:$(id)}}].tp set value true
""")


def write_selection(ns: str, version: str) -> None:
	""" Picking the keyframe the next clicks act on, by aiming at its number. """
	write_versioned_function("editor/select", f"""
#> select
#
# @executed			as & at the player
#
# @description		Select the keyframe whose number they aim at, or unselect theirs when they aim at it again or at none.
#

scoreboard players add @s {ns}.selected 0
scoreboard players set #target {ns}.data 0
function {ns}:v{version}/editor/aim
execute if score #target {ns}.data matches 0 if score @s {ns}.selected matches 0 run return run title @s actionbar {{text:"Aim at the number of a keyframe to select it",color:"red"}}
execute if score #target {ns}.data = @s {ns}.selected run scoreboard players set #target {ns}.data 0
scoreboard players operation @s {ns}.selected = #target {ns}.data
function {ns}:v{version}/editor/refresh

# A number whose keyframe was cleared while its chunk was unloaded selects nothing
execute if score #target_n {ns}.data matches 0 run scoreboard players set @s {ns}.selected 0
execute if score #target_n {ns}.data matches 0 run title @s actionbar {{text:"No keyframe selected",color:"gold"}}
execute if score #target_n {ns}.data matches 0 run return run playsound minecraft:ui.button.click master @s ~ ~ ~ 0.5 0.8
title @s actionbar [{{score:{{name:"#target_n",objective:"{ns}.data"}},color:"green"}},{{text:" selected. ",color:"green"}},{{keybind:"key.use",color:"yellow"}},{{text:": move it here, ",color:"white"}},{{keybind:"key.attack",color:"yellow"}},{{text:": remove it, ",color:"white"}},{{keybind:"key.swapOffhand",color:"yellow"}},{{text:": teleport",color:"white"}}]
playsound minecraft:ui.button.click master @s ~ ~ ~ 0.5 1.2
""")

	write_versioned_function("editor/aim", f"""
#> aim
#
# @executed			as & at the player
#
# @output score		#target {ns}.data : the id of the first number along their line of sight, left as it is when there is none
#

""" + "\n".join(
		f"execute anchored eyes positioned ^ ^ ^{distance} as @e[type=text_display,tag={ns}.keyframe,distance=..{radius},sort=nearest,limit=1] "
		f"run return run scoreboard players operation #target {ns}.data = @s {ns}.data"
		for distance, radius in aim_steps()
	))


def write_display(ns: str, version: str) -> None:
	""" What the editors see of the path: a number on each keyframe, and a dotted line flowing from each to the next. """
	write_versioned_function("editor/refresh", f"""
#> refresh
#
# @input score		#target {ns}.data : the id of a keyframe
# @output score		#target_n {ns}.data : its number in the path, 0 when it is not in it
#
# @description		Number the keyframes again and rebuild the trail, once the path changed.
#

data modify storage {ns}:editor trail set value []
data modify storage {ns}:editor iter set from storage {ns}:editor keyframes
scoreboard players set #n {ns}.data 0
scoreboard players set #target_n {ns}.data 0
execute if data storage {ns}:editor iter[0] run function {ns}:v{version}/editor/refresh_next
""")

	write_versioned_function("editor/refresh_next", f"""
scoreboard players add #n {ns}.data 1
execute store result score #id {ns}.data run data get storage {ns}:editor iter[0].id
execute if score #id {ns}.data = #target {ns}.data run scoreboard players operation #target_n {ns}.data = #n {ns}.data

data modify storage {ns}:editor number set value {{suffix:"",color:"gold"}}
execute if data storage {ns}:editor iter[0].tp run data modify storage {ns}:editor number set value {{suffix:" TP",color:"aqua"}}
execute as @a[tag={ns}.editor] if score @s {ns}.selected = #id {ns}.data run data modify storage {ns}:editor number.color set value "green"
execute store result storage {ns}:editor number.n int 1 run scoreboard players get #n {ns}.data
data modify storage {ns}:editor number.id set from storage {ns}:editor iter[0].id
function {ns}:v{version}/editor/write_number with storage {ns}:editor number

execute if score #n {ns}.data matches 2.. unless data storage {ns}:editor iter[0].tp run function {ns}:v{version}/editor/trail/add
data modify storage {ns}:editor previous set from storage {ns}:editor iter[0].pos
data remove storage {ns}:editor iter[0]
execute if data storage {ns}:editor iter[0] run function {ns}:v{version}/editor/refresh_next
""")

	write_versioned_function("editor/write_number", f"""
$data modify entity @e[type=text_display,tag={ns}.keyframe,scores={{{ns}.data=$(id)}},limit=1] text set value {{text:"$(n)$(suffix)",color:"$(color)",bold:true}}
""")

	ends: str = "\n".join(
		f"data modify storage {ns}:editor segment.{key}{axis} set from storage {ns}:editor {source}[{index}]"
		for key, source in (("", "previous"), ("t", "iter[0].pos")) for index, axis in enumerate("xyz")
	)
	write_versioned_function("editor/trail/add", f"""
#> add
#
# @description		Store the segment between two keyframes, so drawing never has to pair them up.
#

data modify storage {ns}:editor segment set value {{}}
{ends}
data modify storage {ns}:editor trail append from storage {ns}:editor segment
""")

	write_versioned_function("editor/trail/draw", f"""
#> draw
#
# @description		Each dot lives for {TRAIL_PERIOD * 4} ticks while it travels its segment, so four of them
#					are always on the way and the line reads as flowing from the first keyframe to the last.
#

scoreboard players set #trail_clock {ns}.data 0
execute unless data storage {ns}:editor trail[0] run return 0
data modify storage {ns}:editor drawing set from storage {ns}:editor trail
function {ns}:v{version}/editor/trail/loop
""")

	write_versioned_function("editor/trail/loop", f"""
function {ns}:v{version}/editor/trail/dot with storage {ns}:editor drawing[0]
data remove storage {ns}:editor drawing[0]
execute if data storage {ns}:editor drawing[0] run function {ns}:v{version}/editor/trail/loop
""")

	write_versioned_function("editor/trail/dot", f"""
$particle minecraft:trail{{target:[$(tx),$(ty),$(tz)],color:{TRAIL_COLOR},duration:{TRAIL_PERIOD * 4}}} $(x) $(y) $(z) 0 0 0 0 1 force @a[tag={ns}.editor]
""")

