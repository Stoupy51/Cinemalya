# Imports
from stewbeet import Mem, write_versioned_function

# Constants
SYNC_TICKS: int = 40
""" A camera sends its rider's client everything again at this interval, each camera on a tick of its own.
Each time, the 44 other spectators of a 45 player intro receive the rider and lose it again.
"""

FIRST_SYNCS: int = 10
""" Ticks after the launch on which it does so every time, as the client ignores a camera whose chunk it has not received yet. """


def write_tick(ns: str, version: str) -> None:
	""" The per-tick loop: find the rider, keep them looking through the camera, advance a frame. """
	write_versioned_function("playback/tick", f"""
#> tick
#
# @executed			as & at every cinematic entity
#
# @description		Resolve the player riding this cinematic, then advance it by one tick.
#

# Whether the client gets everything again on this tick: 0 when it does
scoreboard players add @s {ns}.age 1
scoreboard players operation #sync {ns}.data = @s {ns}.age
scoreboard players operation #sync {ns}.data += @s {ns}.id
scoreboard players operation #sync {ns}.data %= #{SYNC_TICKS} {ns}.data
execute if score @s {ns}.age matches ..{FIRST_SYNCS} run scoreboard players set #sync {ns}.data 0

# The client learns a new camera with a quantised rotation, corrected while it holds still. In flight, every frame does it
execute if score #sync {ns}.data matches 0 if score @s {ns}.delay matches 1.. if entity @s[tag={ns}.precise] run function {ns}:v{version}/playback/precise_rotation

# A free flying camera has nobody to carry along
execute if entity @s[tag={ns}.detached] run return run function {ns}:v{version}/playback/advance

# Tag the rider, storing success so the same selector also tells us whether they are still online
scoreboard players operation #player_id {ns}.id = @s {ns}.id
execute store success score #found {ns}.data run tag @a[predicate={ns}:has_same_id,limit=1] add {ns}.temp
execute if score #found {ns}.data matches 0 run return run function {ns}:v{version}/playback/kill

function {ns}:v{version}/playback/hold_player
tag @a[tag={ns}.temp,limit=1] remove {ns}.temp
""")

	write_versioned_function("playback/hold_player", f"""
#> hold_player
#
# @executed			as & at the cinematic entity, with the rider tagged {ns}.temp
#
# @input score		#sync {ns}.data : 0 on the ticks the client gets its position and its camera again
#
# @description		Keep the player glued to the camera. Re-issuing /spectate every tick is what
#					survives a death, a dimension change, or the player pressing a movement key.
#					It costs and sends nothing while they are still attached, which the server moves along by itself.
#					A teleport detaches them, so the /spectate after it reaches the client again.
#

execute if entity @s[tag={ns}.ride] run return run function {ns}:v{version}/playback/hold_rider
execute if score #sync {ns}.data matches 0 run tp @a[tag={ns}.temp,limit=1] @s
execute unless score @s {ns}.body_height matches 1.. store success score #attached {ns}.data run spectate @s @a[tag={ns}.temp,limit=1]
execute if score @s {ns}.body_height matches 1.. store result storage {ns}:work sel.height int 1 run scoreboard players get @s {ns}.body_height
execute if score @s {ns}.body_height matches 1.. run function {ns}:v{version}/playback/spectate_apart with storage {ns}:work sel
execute if score #attached {ns}.data matches 0 unless score #sync {ns}.data matches 0 run tp @a[tag={ns}.temp,limit=1] @s
execute if entity @s[tag={ns}.double,tag=!{ns}.has_double] at @s run function {ns}:v{version}/travel/double/spawn with entity @s item.components."minecraft:custom_data"
execute if entity @s[tag={ns}.double] run function {ns}:v{version}/playback/move_double
function {ns}:v{version}/playback/advance
""")

	write_versioned_function("playback/spectate_apart", f"""
#> spectate_apart
#
# @executed			as & at the cinematic entity, with the rider tagged {ns}.temp
#
# @input macro		height : int - blocks above the camera where the rider's body waits
#
# @description		Attaching a player sends their client to where the camera is at that instant, and the server
#					puts them back on the camera on its own next tick. So the camera is up there for this one command:
#					the client keeps its body at that height and looks through the camera, which no client saw move.
#					With the `player_movement_check` game rule on, the server takes a body over 10 blocks from its camera
#					for a player moving too quickly, and sends it back there every time the client answers.
#

$tp @s ~ ~$(height) ~
execute store success score #attached {ns}.data run spectate @s @a[tag={ns}.temp,limit=1]
tp @s ~ ~ ~
""")

	write_versioned_function("playback/hold_rider", f"""
#> hold_rider
#
# @executed			as & at the cinematic entity, with the rider tagged {ns}.temp
#
# @description		A rider the camera carries needs no teleport. Sneaking dismounts it, so it is put back on every tick it is not aboard.
#

scoreboard players set #aboard {ns}.data 0
execute on passengers run scoreboard players set #aboard {ns}.data 1
execute if score #aboard {ns}.data matches 0 run ride @a[tag={ns}.temp,limit=1] mount @s
function {ns}:v{version}/playback/advance
""")

	write_versioned_function("playback/advance", f"""
#> advance
#
# @executed			as & at the cinematic entity
#
# @description		Burn a tick of the opening delay, or step onto the next frame once enough ticks
#					have passed for the client to have finished interpolating the previous one.
#

# Hold still while the opening delay runs down
execute if entity @s[tag={ns}.waiting] run function {ns}:v{version}/travel/deferred/turn
execute if score @s {ns}.delay matches 1.. run return run scoreboard players remove @s {ns}.delay 1
execute if entity @s[tag={ns}.landing] run return run function {ns}:v{version}/playback/finish

# Only move once per `smoothing` ticks
scoreboard players add @s {ns}.frame 1
execute if score @s {ns}.frame < @s {ns}.smoothing run return 0
scoreboard players set @s {ns}.frame 0

execute store result storage {ns}:work sel.i int 1 run scoreboard players get @s {ns}.id
function {ns}:v{version}/playback/pop with storage {ns}:work sel
""")

	write_versioned_function("playback/pop", f"""
#> pop
#
# @executed			as & at the cinematic entity
# @input macro		i : int - the cinematic id
#
# @description		Take the next frame off this cinematic's path and move onto it. Popping keeps the
#					work per tick constant no matter how long the path is. The entity is written once,
#					as each write saves and loads it whole.
#

data modify storage {ns}:work frame set value {{}}
$data modify storage {ns}:work frame.Pos set from storage {ns}:work paths.i$(i).points[0]
$data remove storage {ns}:work paths.i$(i).points[0]
$data modify storage {ns}:work frame.Rotation set from storage {ns}:work paths.i$(i).rotations[0]
$data remove storage {ns}:work paths.i$(i).rotations[0]
execute if entity @s[tag={ns}.precise] store success storage {ns}:work frame.OnGround byte 1 store success score @s {ns}.ground unless score @s {ns}.ground matches 1
data modify entity @s {{}} merge from storage {ns}:work frame
execute if entity @s[tag={ns}.particle] run function {ns}:v{version}/playback/particle
function {ns}:v{version}/playback/count_pop with storage {ns}:work sel
$execute unless data storage {ns}:work paths.i$(i).points[0] run function {ns}:v{version}/playback/last_frame
""")

	write_versioned_function("playback/last_frame", f"""
#> last_frame
#
# @executed			as & at the cinematic entity
#
# @description		Give the client the time to glide to the last frame before the camera goes.
#

execute if score @s {ns}.smoothing matches ..1 run return run function {ns}:v{version}/playback/finish
tag @s add {ns}.landing
scoreboard players operation @s {ns}.delay = @s {ns}.smoothing
scoreboard players remove @s {ns}.delay 2
""")

	write_versioned_function("playback/count_pop", f"""
#> count_pop
#
# @executed			as & at the cinematic entity, right after a frame was popped
# @input macro		i : int - the cinematic id
#
# @description		Fire the events of the waypoint just reached. Then, for a teleport: a client glides every position change over `teleport_duration` ticks, which would turn a
#					teleport into a sweep across the map. The server sends a position before the data of the same
#					tick, so the glide has to be switched off while the frame before the jump is popped, and
#					switched back on once the jump itself has landed.
#

scoreboard players add @s {ns}.popped 1
$execute if score @s {ns}.popped = @s {ns}.event run function {ns}:v{version}/playback/fire_events {{i:$(i)}}
scoreboard players operation #left {ns}.data = @s {ns}.cut
scoreboard players operation #left {ns}.data -= @s {ns}.popped
execute if score #left {ns}.data matches 1 run data modify entity @s teleport_duration set value 0
$execute if score #left {ns}.data matches 0 run function {ns}:v{version}/playback/land_jump {{i:$(i)}}
""")

	write_versioned_function("playback/land_jump", f"""
#> land_jump
#
# @executed			as & at the cinematic entity, on the frame that jumped
# @input macro		i : int - the cinematic id
#
# @description		Restore the glide, hold the camera for the ticks the jump asked for, then arm the next jump if any.
#					The client is there at once, so the next frame leaves without waiting for the ticks of a glide.
#

execute store result entity @s teleport_duration int 1 run scoreboard players get @s {ns}.smoothing
scoreboard players operation @s {ns}.frame = @s {ns}.smoothing
scoreboard players remove @s {ns}.frame 1
$execute store result score @s {ns}.delay run data get storage {ns}:work paths.i$(i).cuts[0].delay
$data remove storage {ns}:work paths.i$(i).cuts[0]
$execute store result score @s {ns}.cut run data get storage {ns}:work paths.i$(i).cuts[0].at
""")

	write_versioned_function("playback/fire_events", f"""
#> fire_events
#
# @executed			as & at the cinematic entity, on a frame that reaches a waypoint with something to fire
# @input macro		i : int - the cinematic id
#
# @description		Run the oldest pending event as the rider, at the camera, then the next one if it lands on this same frame.
#					A free flying camera has no rider, so it runs them itself.
#

$data modify storage {ns}:work fire set from storage {ns}:work paths.i$(i).events[0]
$data remove storage {ns}:work paths.i$(i).events[0]
execute store result score #waypoint {ns}.data run data get storage {ns}:work fire.wp
execute if entity @s[tag={ns}.detached] run function {ns}:v{version}/playback/event_signal
execute unless entity @s[tag={ns}.detached] at @s as @a[tag={ns}.temp,limit=1] run function {ns}:v{version}/playback/event_signal
$execute store result score @s {ns}.event run data get storage {ns}:work paths.i$(i).events[0].at
$execute if score @s {ns}.popped = @s {ns}.event run function {ns}:v{version}/playback/fire_events {{i:$(i)}}
""")

	write_versioned_function("playback/event_signal", f"""
#> event_signal
#
# @input score		#waypoint {ns}.data : the index of the waypoint reached, from 0
# @input storage	{ns}:work fire.function : optional, the function this waypoint asked for
#

function #{ns}:v1/signals/on_waypoint
execute if data storage {ns}:work fire.function run function {ns}:v{version}/playback/event_function with storage {ns}:work fire
""")

	write_versioned_function("playback/event_function", """
$function $(function)
""")

	write_versioned_function("playback/particle", f"""
#> particle
#
# @executed			as the cinematic entity
#

data modify storage {ns}:work trail set from entity @s item.components."minecraft:custom_data"
execute at @s run function {ns}:v{version}/playback/spawn_particle with storage {ns}:work trail
""")

	write_versioned_function("playback/spawn_particle", """
$particle $(particle) ~ ~ ~ 0.2 0.2 0.2 0 2
""")

	write_versioned_function("playback/precise_rotation", f"""
#> precise_rotation
#
# @description	Rotations normally reach the client quantised to steps of 360/256 = 1.40625 degrees,
#				which is what makes a spectator camera turn in visible notches (MC-184359).
#				Flipping OnGround to the opposite of last tick's value makes the server send the
#				rotation at full precision instead (MC-278440), and display entities are not living
#				entities so nothing else reacts to the flag.
#				Discovered by the community while investigating MC-278440.
#				This is the flip of a camera holding still: `pop` writes its own along with the frame.
#

execute store success entity @s OnGround byte 1 store success score @s {ns}.ground unless score @s {ns}.ground matches 1
""")


def write_ending(ns: str, version: str) -> None:
	""" Everything that ends a cinematic: reaching the end, aborting it, and cleaning up after it. """
	write_versioned_function("playback/finish", f"""
#> finish
#
# @executed			as & at the cinematic entity
#
# @description		The path ran out: put the rider down and dispose of the camera.
#

execute unless entity @s[tag={ns}.detached] run function {ns}:v{version}/playback/release
function {ns}:v{version}/playback/kill
""")

	write_versioned_function("playback/release", f"""
#> release
#
# @executed			as & at the cinematic entity, with the rider tagged {ns}.temp
#
# @description		Drop the player where the camera stopped, at their feet rather than their eyes,
#					give them their gamemode back, then let other datapacks react.
#

execute if entity @s[tag={ns}.protect] run effect clear @a[tag={ns}.temp,limit=1] minecraft:resistance
execute if entity @s[tag={ns}.ride] run ride @a[tag={ns}.temp,limit=1] dismount
execute if entity @s[tag={ns}.ride] at @s run tp @a[tag={ns}.temp,limit=1] ~ ~-0.6 ~ ~ ~
execute unless entity @s[tag={ns}.ride] at @s run tp @a[tag={ns}.temp,limit=1] ~ ~-1.6 ~ ~ ~
function {ns}:v{version}/playback/restore_gamemode
execute as @a[tag={ns}.temp,limit=1] at @s run function #{ns}:v1/signals/on_finish
""")

	write_versioned_function("playback/restore_gamemode", f"""
#> restore_gamemode
#
# @executed			as the cinematic entity, with the rider tagged {ns}.temp
#
# @description		Put the player back in whatever gamemode they were in when the cinematic started.
#

execute if entity @s[tag={ns}.keep_gamemode] run return 0

# As the rider: a gamemode set by anyone else is announced in their chat
execute if entity @s[tag={ns}.was_survival] as @a[tag={ns}.temp,limit=1] run gamemode survival @s
execute if entity @s[tag={ns}.was_adventure] as @a[tag={ns}.temp,limit=1] run gamemode adventure @s
execute if entity @s[tag={ns}.was_creative] as @a[tag={ns}.temp,limit=1] run gamemode creative @s
""")

	write_versioned_function("playback/kill", f"""
#> kill
#
# @executed			as the cinematic entity
#
# @description		Dispose of the camera and the path it was flying, keeping #entities in step.
#

# A waypoint's function may have stopped this cinematic in the middle of its own frame, which then ends it a second time
execute unless entity @s[tag={ns}.cinematic] run return 0
tag @s remove {ns}.cinematic

scoreboard players remove #entities {ns}.data 1
execute if entity @s[tag={ns}.double] run function {ns}:v{version}/playback/remove_double
execute store result storage {ns}:work sel.i int 1 run scoreboard players get @s {ns}.id
function {ns}:v{version}/playback/clear_path with storage {ns}:work sel
kill @s

# A camera that was never counted, left in a chunk by an older version, takes the count under the cameras still flying
execute if score #entities {ns}.data matches ..0 store result score #entities {ns}.data if entity @e[type=item_display,tag={ns}.cinematic]
""")

	write_versioned_function("playback/clear_path", f"""
$data remove storage {ns}:work paths.i$(i)
""")


def write_stop(ns: str, version: str) -> None:
	""" The public abort, plus the silent one a fresh launch uses to clear the way. """
	write_versioned_function("playback/stop", f"""
#> stop
#
# @executed			as the player
#
# @input macro		with : compound - {{restore: bool}}, whether to hand the gamemode back (default: true)
#
# @description		End the cinematic the player is riding, if any. The player is left exactly where
#					the camera was, so the caller decides where they actually belong.
#

$data modify storage {ns}:work stop set value $(with)
scoreboard players set #restore {ns}.data 1
execute if data storage {ns}:work stop{{restore:false}} run scoreboard players set #restore {ns}.data 0
function {ns}:v{version}/playback/stop_for_player
""")

	write_versioned_function("playback/stop_silent", f"""
#> stop_silent
#
# @executed			as the player
#
# @description		Clear any cinematic still running for this player, leaving their gamemode alone:
#					the launch about to happen is what decides where they end up.
#

scoreboard players set #restore {ns}.data 0
function {ns}:v{version}/playback/stop_for_player
""")

	write_versioned_function("playback/stop_for_player", f"""
#> stop_for_player
#
# @executed			as the player
#
# @description		A player who never rode a cinematic has no id at all, and copying an unset score
#					leaves #player_id on its previous value, which would target somebody else's camera.
#

execute unless score @s {ns}.id = @s {ns}.id run return 0
scoreboard players operation #player_id {ns}.id = @s {ns}.id
tag @s add {ns}.temp
execute as @e[type=item_display,tag={ns}.cinematic,predicate={ns}:has_same_id] run function {ns}:v{version}/playback/stop_one
tag @s remove {ns}.temp
""")

	write_versioned_function("playback/stop_one", f"""
# Until the server's next tick, a body kept apart is where the last attach sent it
execute if score @s {ns}.body_height matches 1.. run tp @a[tag={ns}.temp,limit=1] @s
execute if entity @s[tag={ns}.protect] run effect clear @a[tag={ns}.temp,limit=1] minecraft:resistance
execute if score #restore {ns}.data matches 1 run function {ns}:v{version}/playback/restore_gamemode
execute if score #restore {ns}.data matches 0 run function {ns}:v{version}/playback/carry_gamemode
function {ns}:v{version}/playback/kill
""")

	write_versioned_function("playback/carry_gamemode", f"""
#> carry_gamemode
#
# @executed			as the cinematic entity, with the rider tagged {ns}.temp
#
# @description		The rider is still a spectator and the camera is about to be killed: park the gamemode it remembered on the player,
#					so that a cinematic launched right after still knows what to give back.
#

execute if entity @s[tag={ns}.was_survival] run tag @a[tag={ns}.temp,limit=1] add {ns}.carry_survival
execute if entity @s[tag={ns}.was_adventure] run tag @a[tag={ns}.temp,limit=1] add {ns}.carry_adventure
execute if entity @s[tag={ns}.was_creative] run tag @a[tag={ns}.temp,limit=1] add {ns}.carry_creative
""")


def main() -> None:
	""" Write the playback loop and every way a cinematic can end. """
	ns: str = Mem.ctx.project_id
	version: str = Mem.ctx.project_version

	write_tick(ns, version)
	write_ending(ns, version)
	write_stop(ns, version)

