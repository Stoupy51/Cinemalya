# Imports
from beet import Context, Predicate
from stewbeet import set_json_encoder, write_load_file, write_tick_file
from stouputils.typing import JsonDict

from .api import main as api
from .double import main as double
from .editor.main import main as editor
from .intro.main import main as intro
from .playback.main import main as playback
from .travel.main import main as travel


def same_score(objective: str, target: str, score: str) -> JsonDict:
	""" entity_scores predicate where 'objective' equals the fixed score 'target'.'score'.

	A range whose bounds are equal is written as the single value they allow.
	"""
	bound: JsonDict = {"type": "minecraft:score", "target": {"type": "minecraft:fixed", "name": target}, "score": score}
	return {"type": "minecraft:entity_scores", "entity": "this", "scores": {objective: bound}}


# Main function is run just before finalyzing the build process (zip, headers, lang, ...)
def beet_default(ctx: Context) -> None:
	ns: str = ctx.project_id
	version: str = ctx.project_version

	# Links a cinematic entity back to the player riding it, without ever touching a UUID
	ctx.data[ns].predicates["has_same_id"] = set_json_encoder(Predicate(same_score(f"{ns}.id", "#player_id", f"{ns}.id")), max_level=-1)

	write_load_file(f"""
# Objectives initialization
scoreboard objectives add {ns}.data dummy
scoreboard objectives add {ns}.id dummy
scoreboard objectives add {ns}.age dummy
scoreboard objectives add {ns}.delay dummy
scoreboard objectives add {ns}.frame dummy
scoreboard objectives add {ns}.smoothing dummy
scoreboard objectives add {ns}.ground dummy
scoreboard objectives add {ns}.popped dummy
scoreboard objectives add {ns}.cut dummy
scoreboard objectives add {ns}.event dummy
scoreboard objectives add {ns}.body_height dummy
scoreboard objectives add {ns}.click minecraft.used:minecraft.carrot_on_a_stick
scoreboard objectives add {ns}.drop minecraft.dropped:minecraft.carrot_on_a_stick
scoreboard objectives add {ns}.selected dummy

# Raise the live counters to what is loaded, never lower them: a camera in an unloaded chunk is not seen here, and still counts down when it ends
execute store result score #loaded {ns}.data if entity @e[tag={ns}.cinematic]
scoreboard players operation #entities {ns}.data > #loaded {ns}.data
execute store result score #loaded {ns}.data if entity @e[tag={ns}.intro.display]
scoreboard players operation #lines {ns}.data > #loaded {ns}.data
execute unless score #next_id {ns}.id matches 0.. run scoreboard players set #next_id {ns}.id 0

# Another version may build the last path otherwise
data remove storage {ns}:work shared
""")

	write_tick_file(f"""
# Cinematic playback (the score gates keep the selectors out of the tick when nothing is playing)
scoreboard players set #queued {ns}.data 0
execute if score #entities {ns}.data matches 1.. as @e[type=item_display,tag={ns}.cinematic] at @s run function {ns}:v{version}/playback/tick
execute if score #lines {ns}.data matches 1.. as @e[type=text_display,tag={ns}.intro.display] at @s run function {ns}:v{version}/intro/tick
execute if score #editors {ns}.data matches 1.. run function {ns}:v{version}/editor/tick
""")

	# The public entry points, then everything they call into
	api()
	travel()
	playback()
	intro()
	double()
	editor()

