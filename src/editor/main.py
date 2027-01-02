""" The keyframe editor: an item that records camera waypoints where its holder stands and looks.

Right click places a keyframe, left click removes the last one, sneaking and right clicking previews the path,
swapping hands makes the last keyframe a teleport, and dropping the item opens the export.
Sneaking and left clicking on the number of a keyframe selects it, for the other clicks to act on it instead.
Every editor shares one path, kept in `<ns>:editor keyframes`.
"""
# Imports
from beet import Enchantment
from stewbeet import Mem, write_versioned_function

from .export import write_export
from .keyframes import TRAIL_PERIOD, write_display, write_keyframes, write_selection

# Constants
LEFT_CLICK_ENCHANTMENT: str = "editor_left_click"
""" Not versioned: its id is baked into every editor item a player holds, only the function it runs is. """

SNEAKING: str = 'if predicate {type:"minecraft:entity_properties",entity:"this",predicate:{flags:{is_sneaking:true}}}'


# Functions
def editor_item(ns: str) -> str:
	""" The editor item, as `give` and `if items` take it.

	A zero reach piercing weapon turns every left click, even at air, into a piercing attack whose
	enchantment effect runs a function. `tool` keeps that click from breaking blocks in creative.
	"""
	plus: str = ',{text:" + ",color:"white",italic:false},'
	lore: str = ",".join(
		"[" + plus.join(f'{{keybind:"{key}",color:"yellow",italic:false}}' for key in keys) + f',{{text:": {action}",color:"white",italic:false}}]'
		for keys, action in (
			(("key.use",), "place a keyframe, or move the selected one here"),
			(("key.attack",), "remove the last one, or the selected one"),
			(("key.swapOffhand",), "reach it by teleport, or fly to it again"),
			(("key.sneak", "key.attack"), "select the keyframe whose number you aim at"),
			(("key.sneak", "key.use"), "preview"),
			(("key.drop",), "export the command"),
		)
	)
	return (
		f"minecraft:carrot_on_a_stick[custom_data={{{ns}:{{editor:true}}}},"
		f'item_name={{text:"Cinemalya Editor",color:"gold"}},item_model="minecraft:spyglass",lore=[{lore}],'
		"piercing_weapon={},attack_range={min_reach:0.0f,max_reach:0.0f,min_creative_reach:0.0f,max_creative_reach:0.0f,hitbox_margin:0.0f},"
		f'enchantments={{"{ns}:{LEFT_CLICK_ENCHANTMENT}":1}},enchantment_glint_override=false,'
		'tooltip_display={hidden_components:["minecraft:enchantments"]},tool={rules:[],can_destroy_blocks_in_creative:false}]'
	)


def write_session(ns: str, version: str, is_editor_item: str) -> None:
	""" Handing the item out and taking it back.

	Args:
		is_editor_item: Item test of the editor, for `if items` and `clear`.
	"""
	write_versioned_function("editor/start", f"""
#> start
#
# @executed			as the player
#
# @description		Give the player the editor item and start reading its clicks.
#					A stale click score from any other carrot on a stick would otherwise place a keyframe at once.
#

execute if entity @s[tag={ns}.editor] run return fail
tag @s add {ns}.editor
scoreboard players add #editors {ns}.data 1
scoreboard players reset @s {ns}.click
scoreboard players reset @s {ns}.drop
execute unless data storage {ns}:editor keyframes run data modify storage {ns}:editor keyframes set value []
execute store result score #keyframes {ns}.data run data get storage {ns}:editor keyframes
give @s {editor_item(ns)}
""")

	write_versioned_function("editor/stop", f"""
#> stop
#
# @executed			as the player
#
# @description		Take the editor item back. The last editor to stop also clears the shared path and its duration.
#

execute unless entity @s[tag={ns}.editor] run return fail
tag @s remove {ns}.editor
scoreboard players reset @s {ns}.selected
scoreboard players remove #editors {ns}.data 1
clear @s {is_editor_item}
execute if score #editors {ns}.data matches 1.. run return run function {ns}:v{version}/editor/refresh
data remove storage {ns}:editor duration
function {ns}:v{version}/editor/reset
""")

	write_versioned_function("editor/reset", f"""
#> reset
#
# @description		Forget every keyframe and take their numbers down.
#

kill @e[type=text_display,tag={ns}.keyframe]
data modify storage {ns}:editor keyframes set value []
data modify storage {ns}:editor trail set value []
scoreboard players set #keyframes {ns}.data 0
scoreboard players reset * {ns}.selected
""")


def write_clicks(ns: str, version: str, is_editor_item: str) -> None:
	""" Reading what the holder does with the item, and what each click does.

	Args:
		is_editor_item: Item test of the editor, for `if items`.
	"""
	write_versioned_function("editor/tick", f"""
#> tick
#
# @description		Runs only while someone is editing, gated by #editors in the tick function.
#

execute as @a[tag={ns}.editor] run function {ns}:v{version}/editor/player
scoreboard players add #trail_clock {ns}.data 1
execute if score #trail_clock {ns}.data matches {TRAIL_PERIOD}.. run function {ns}:v{version}/editor/trail/draw
""")

	write_versioned_function("editor/player", f"""
execute if score @s {ns}.click matches 1.. at @s run function {ns}:v{version}/editor/on_use
execute if score @s {ns}.drop matches 1.. at @s run function {ns}:v{version}/editor/on_drop
execute if items entity @s weapon.offhand {is_editor_item} at @s run function {ns}:v{version}/editor/on_swap
""")

	write_versioned_function("editor/on_use", f"""
#> on_use
#
# @executed			as & at the player
#
# @description		The click score counts every carrot on a stick, so the hand is checked here.
#

scoreboard players reset @s {ns}.click
execute unless items entity @s weapon.mainhand {is_editor_item} run return 0
execute {SNEAKING} run return run function {ns}:v{version}/editor/preview
execute if score @s {ns}.selected matches 1.. run return run function {ns}:v{version}/editor/move
function {ns}:v{version}/editor/place
""")

	write_versioned_function("editor/on_attack", f"""
#> on_attack
#
# @executed			as & at the player who left clicked, from the editor item's enchantment
#

execute unless entity @s[tag={ns}.editor] run return 0
execute unless items entity @s weapon.mainhand {is_editor_item} run return 0
execute {SNEAKING} run return run function {ns}:v{version}/editor/select
function {ns}:v{version}/editor/remove
""")

	write_versioned_function("editor/on_swap", f"""
#> on_swap
#
# @executed			as & at the player who swapped hands with the editor item
#
# @description		The swap key is the teleport toggle, so the hands are swapped back through a display holding one of them.
#

summon item_display ~ ~ ~ {{Tags:["{ns}.swap"]}}
item replace entity @e[type=item_display,tag={ns}.swap,distance=..1,limit=1] contents from entity @s weapon.mainhand
item replace entity @s weapon.mainhand from entity @s weapon.offhand
item replace entity @s weapon.offhand from entity @e[type=item_display,tag={ns}.swap,distance=..1,limit=1] contents
kill @e[type=item_display,tag={ns}.swap,distance=..1]
function {ns}:v{version}/editor/toggle_teleport
""")

	write_versioned_function("editor/on_drop", f"""
#> on_drop
#
# @executed			as & at the player
#
# @description		The drop really happens (there is no key event), so the item is handed back before exporting.
#					It goes back in the hand when that is free, otherwise the player picks it up again.
#

scoreboard players reset @s {ns}.drop
tag @s add {ns}.dropper
execute as @e[type=item,distance=..4] if items entity @s contents {is_editor_item} run function {ns}:v{version}/editor/take_back
tag @s remove {ns}.dropper
function {ns}:v{version}/editor/export/main
""")

	write_versioned_function("editor/take_back", f"""
#> take_back
#
# @executed			as the dropped editor item
#

execute unless items entity @p[tag={ns}.dropper] weapon.mainhand * run return run function {ns}:v{version}/editor/to_hand
data modify entity @s PickupDelay set value 0s
""")

	write_versioned_function("editor/to_hand", f"""
item replace entity @p[tag={ns}.dropper] weapon.mainhand from entity @s contents
kill @s
""")

	Mem.ctx.data[ns].enchantments[LEFT_CLICK_ENCHANTMENT] = Enchantment({
		"description": "",
		"max_level": 1,
		"slots": ["hand"],
		"supported_items": [],
		"weight": 1,
		"anvil_cost": 0,
		"min_cost": {"base": 0, "per_level_above_first": 0},
		"max_cost": {"base": 0, "per_level_above_first": 0},
		"effects": {"minecraft:post_piercing_attack": [
			{"effect": {"type": "minecraft:run_function", "function": f"{ns}:v{version}/editor/on_attack"}},
		]},
	})


def main() -> None:
	""" Write the editor item, its clicks, its keyframes and its export. """
	ns: str = Mem.ctx.project_id
	version: str = Mem.ctx.project_version
	is_editor_item: str = f"*[custom_data~{{{ns}:{{editor:true}}}}]"

	write_session(ns, version, is_editor_item)
	write_clicks(ns, version, is_editor_item)
	write_keyframes(ns, version)
	write_selection(ns, version)
	write_display(ns, version)
	write_export(ns, version)

