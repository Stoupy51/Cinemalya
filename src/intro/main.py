# Imports
from stewbeet import Mem, write_versioned_function

# Constants
VOICE_GAP: int = 100
""" Blocks between the bodies of two voice groups, and between the lowest group and the camera.
Mumble stops a voice at 15 blocks by default and Simple Voice Chat at 48.
"""


def write_start(ns: str, version: str) -> None:
	""" The intro entry point: place the players, fly them in, and show a title card while they travel. """
	write_versioned_function("intro/start", f"""
#> start
#
# @executed			positioned & rotated at the establishing shot the intro opens on
#
# @input macro		with : compound - see the intro documentation in the README
#
# @description		Show a title card at the camera, meanwhile moving every selected player to where
#					they belong, then fly them from the establishing shot down to their own position.
#

$data modify storage {ns}:work intro set value $(with)

## Optional arguments
execute unless data storage {ns}:work intro.target_function run data modify storage {ns}:work intro.target_function set value "{ns}:v{version}/intro/none"
execute unless data storage {ns}:work intro.selector run data modify storage {ns}:work intro.selector set value "@a"
execute unless data storage {ns}:work intro.display_time run data modify storage {ns}:work intro.display_time set value 130
execute unless data storage {ns}:work intro.duration run data modify storage {ns}:work intro.duration set value 50
execute unless data storage {ns}:work intro.smoothing run data modify storage {ns}:work intro.smoothing set value 1
execute unless data storage {ns}:work intro.sound run data modify storage {ns}:work intro.sound set value "minecraft:item.mace.smash_ground_heavy"
execute unless data storage {ns}:work intro.title run data modify storage {ns}:work intro.title set value ""
execute unless data storage {ns}:work intro.subtitle run data modify storage {ns}:work intro.subtitle set value ""
execute unless data storage {ns}:work intro.title_color run data modify storage {ns}:work intro.title_color set value "yellow"
execute unless data storage {ns}:work intro.subtitle_color run data modify storage {ns}:work intro.subtitle_color set value "white"

## Freeze the establishing shot once, so every player's travel opens on the very same camera
function {ns}:v{version}/travel/waypoints/look_ahead
execute summon marker run function {ns}:v{version}/travel/waypoints/read_here
function {ns}:v{version}/travel/waypoints/raise_eyes
data modify storage {ns}:work intro.shot set from storage {ns}:work wp

## Place every player, then start their travel from that shot
function {ns}:v{version}/intro/spread with storage {ns}:work intro

## The card holds for display_time, less the ticks the fade out needs to play through
execute store result score #display {ns}.data run data get storage {ns}:work intro.display_time
scoreboard players remove #display {ns}.data 20
execute if score #display {ns}.data matches ..1 run scoreboard players set #display {ns}.data 1
execute store result storage {ns}:work intro.display_time int 1 run scoreboard players get #display {ns}.data
execute positioned ~ ~1.6 ~ run function {ns}:v{version}/intro/display with storage {ns}:work intro
""")

	write_versioned_function("intro/spread", f"""
#> spread
#
# @executed			positioned & rotated at the establishing shot
#
# @input macro		selector : string - which players the intro plays for
#
# @description		Macro arguments are resolved when a function is instantiated, all at once, so a
#					function taking `with` cannot also read a key out of it. This second hop reads the
#					defaulted arguments back out of storage, where `selector` now sits at the top level.
#

## Voice groups, for more players than one group holds: they are launched in a random order, so that each intro mixes them again
execute store result score #group_size {ns}.data run data get storage {ns}:work intro.voice_groups_of
execute store result score #groups_from {ns}.data run data get storage {ns}:work intro.voice_groups_from
$execute store result score #players {ns}.data if entity $(selector)
scoreboard players set #groups {ns}.data 0
execute if score #group_size {ns}.data matches 1.. if score #players {ns}.data > #group_size {ns}.data if score #players {ns}.data >= #groups_from {ns}.data run function {ns}:v{version}/intro/count_groups
$execute if score #groups {ns}.data matches 1.. run tag $(selector) add {ns}.intro.grouped
execute as @a[tag={ns}.intro.grouped,sort=random] at @s run function {ns}:v{version}/intro/one_player with storage {ns}:work intro

$execute if score #groups {ns}.data matches 0 as $(selector) at @s run function {ns}:v{version}/intro/one_player with storage {ns}:work intro
""")

	write_versioned_function("intro/count_groups", f"""
#> count_groups
#
# @input score		#players, #group_size {ns}.data
# @output score		#groups {ns}.data : as few groups as hold everyone, so 45 players by 12 make 4 groups, of 12, 11, 11 and 11
# @output score		#group {ns}.data : the group the last player joined, none yet
#

scoreboard players operation #groups {ns}.data = #players {ns}.data
scoreboard players operation #groups {ns}.data += #group_size {ns}.data
scoreboard players remove #groups {ns}.data 1
scoreboard players operation #groups {ns}.data /= #group_size {ns}.data
scoreboard players set #group {ns}.data 0
""")

	write_versioned_function("intro/join_group", f"""
#> join_group
#
# @executed			as one selected player
#
# @output storage	{ns}:input intro_launch.body_height : where the body of this player waits, one group every {VOICE_GAP} blocks above the camera
#
# @description		Each player joins the group after the one the previous player joined, which keeps the groups even.
#

tag @s remove {ns}.intro.grouped
scoreboard players add #group {ns}.data 1
execute if score #group {ns}.data > #groups {ns}.data run scoreboard players set #group {ns}.data 1
execute store result storage {ns}:input intro_launch.body_height int {VOICE_GAP} run scoreboard players get #group {ns}.data
""")

	write_versioned_function("intro/none", """
#> none
#
# @description		Default target_function: the players stay wherever they already are.
#
""")

	write_versioned_function("intro/one_player", f"""
#> one_player
#
# @executed			as & at one selected player
#
# @input macro		target_function : string - the function that moves @s to where they belong
#
# @description		Move the player into place, then fly them there from the establishing shot,
#					held back by the delay so the card finishes before the camera starts moving.
#

$function $(target_function)

## Where this player lands, at eye height so they are set back down exactly where they now stand
data modify storage {ns}:work wp set value {{pos:[0.0d,0.0d,0.0d],rot:[0.0f,0.0f]}}
data modify storage {ns}:work wp.pos set from entity @s Pos
data modify storage {ns}:work wp.rot set from entity @s Rotation
function {ns}:v{version}/travel/waypoints/raise_eyes
execute if data storage {ns}:work intro.yaw store result score #n {ns}.data run data get storage {ns}:work intro.yaw 1000
execute if data storage {ns}:work intro.yaw store result storage {ns}:work wp.rot[0] float 0.001 run scoreboard players get #n {ns}.data
execute if data storage {ns}:work intro.pitch store result score #n {ns}.data run data get storage {ns}:work intro.pitch 1000
execute if data storage {ns}:work intro.pitch store result storage {ns}:work wp.rot[1] float 0.001 run scoreboard players get #n {ns}.data

## A two waypoint path: the shared establishing shot, then this player's own spot
data modify storage {ns}:input intro_launch set from storage {ns}:work intro
data modify storage {ns}:input intro_launch.delay set from storage {ns}:work intro.display_time
data modify storage {ns}:input intro_launch.waypoints set value []
data modify storage {ns}:input intro_launch.waypoints append from storage {ns}:work intro.shot
data modify storage {ns}:input intro_launch.waypoints append from storage {ns}:work wp
execute if score #groups {ns}.data matches 1.. run function {ns}:v{version}/intro/join_group

data modify storage {ns}:input wrap set value {{}}
data modify storage {ns}:input wrap.with set from storage {ns}:input intro_launch
function {ns}:v{version}/travel/from_waypoints with storage {ns}:input wrap
""")


def write_display(ns: str, version: str) -> None:
	""" The title card itself: two text displays that grow in, hold, then shrink away. """
	write_versioned_function("intro/display", f"""
#> display
#
# @executed			positioned & rotated at the establishing shot
#
# @input macro		title, subtitle, title_color, subtitle_color, sound : string
# @input macro		display_time : int - ticks to hold the card before fading it out
#
# @description		Summon the card ahead of the camera, collapsed. Each line carries its own timing, so that
#					intros running at the same time never touch each other's card.
#

$execute store success score #title {ns}.data run summon text_display ^ ^0.0 ^1.5 {{data:{{{ns}:{{display_time:$(display_time),sound:"$(sound)"}}}},brightness:{{block:15,sky:15}},billboard:"center",text:{{"text":"$(title)","color":"$(title_color)"}},background:0,shadow:true,Tags:["{ns}.intro.title","{ns}.intro.display"],transformation:{{translation:[0.0f,2.0f,0.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],scale:[50.0f,50.0f,1.0f],left_rotation:[0.0f,0.0f,0.0f,1.0f]}}}}
$execute store success score #subtitle {ns}.data run summon text_display ^ ^-0.5 ^2.5 {{data:{{{ns}:{{display_time:$(display_time)}}}},brightness:{{block:15,sky:15}},billboard:"center",text:{{"text":"$(subtitle)","color":"$(subtitle_color)"}},background:0,shadow:true,Tags:["{ns}.intro.subtitle","{ns}.intro.display"],transformation:{{translation:[0.0f,0.0f,0.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],scale:[0.0f,0.69f,1.0f],left_rotation:[0.0f,0.0f,0.0f,1.0f]}}}}

scoreboard players operation #lines {ns}.data += #title {ns}.data
scoreboard players operation #lines {ns}.data += #subtitle {ns}.data
""")

	write_versioned_function("intro/tick", f"""
#> tick
#
# @executed			as & at every line of a title card
#
# @description		Play the life of one line: grow in, sound, shrink away, then go once the interpolation has finished playing.
#

# Read here, since no selector finds a line on the tick it is summoned in a chunk still loading
execute unless score @s {ns}.frame matches 1.. store result score @s {ns}.delay run data get entity @s data.{ns}.display_time
scoreboard players add @s {ns}.frame 1
scoreboard players remove @s {ns}.delay 1

# The subtitle trails the title
execute if score @s {ns}.frame matches 30 if entity @s[tag={ns}.intro.title] run data merge entity @s {{interpolation_duration:12,start_interpolation:0,transformation:{{scale:[1.0f,1.0f,1.0f],translation:[0.0f,0.0f,0.0f]}}}}
execute if score @s {ns}.frame matches 30 if entity @s[tag={ns}.intro.subtitle] run data merge entity @s {{interpolation_duration:6,start_interpolation:20,transformation:{{scale:[1.0f,1.0f,1.0f]}}}}
execute if score @s {ns}.frame matches 40 if entity @s[tag={ns}.intro.title] run function {ns}:v{version}/intro/play with entity @s data.{ns}

execute if score @s {ns}.delay matches 0 run data merge entity @s {{text_opacity:-127b,interpolation_duration:12,start_interpolation:0,transformation:{{scale:[0.69f,0.0f,1.0f]}}}}
execute if score @s {ns}.delay matches ..-15 run function {ns}:v{version}/intro/remove_line
""")

	write_versioned_function("intro/play", """
$playsound $(sound) ambient @a
""")

	write_versioned_function("intro/remove_line", f"""
scoreboard players remove #lines {ns}.data 1
kill @s
""")


def main() -> None:
	""" Write the title card intro built on top of the travel primitive. """
	ns: str = Mem.ctx.project_id
	version: str = Mem.ctx.project_version

	write_start(ns, version)
	write_display(ns, version)

