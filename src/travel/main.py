# Imports
from stewbeet import Mem, write_versioned_function

from ..limits import (
	CURVE_COST,
	EASE_COST,
	FRAME_COST,
	LAUNCH_BUDGET,
	MAX_DURATION,
	MAX_FRAMES,
	MAX_PIECES,
	MAX_SMOOTHING,
	MAX_TAGS,
	MAX_WAYPOINTS,
	SAMPLE_COST,
	WAYPOINT_COST,
)
from .control import write_control
from .frames import write_frames
from .pieces import write_pieces
from .sampling import write_sampling
from .shared import BUILD_SCORES, as_macro, load_scores, save_scores, write_shared
from .waypoints import write_waypoints


def write_entry_points(ns: str, version: str) -> None:
	""" The three ways to start a travel, each ending on the shared start routine. """
	write_versioned_function("travel/from_coords", f"""
#> from_coords
#
# @executed			as & at the player
#
# @input macro		with : compound - see the launch documentation in the README
#
# @description		Fly the player from where they stand to the given coordinates.
#					x/y/z are where the player ends up standing, not where the camera stops.
#

$data modify storage {ns}:work args set value $(with)
function {ns}:v{version}/travel/defaults
function {ns}:v{version}/travel/waypoints/start_here
function {ns}:v{version}/travel/waypoints/target_from_coords
function {ns}:v{version}/travel/start
""")

	write_versioned_function("travel/from_entity", f"""
#> from_entity
#
# @executed			as & at the player
#
# @input macro		with : compound - see the launch_at_entity documentation in the README
#
# @description		Fly the player from where they stand to another entity's position and rotation.
#

$data modify storage {ns}:work args set value $(with)
function {ns}:v{version}/travel/defaults
function {ns}:v{version}/travel/waypoints/start_here
function {ns}:v{version}/travel/waypoints/target_from_entity
function {ns}:v{version}/travel/start
""")

	write_versioned_function("travel/from_here", f"""
#> from_here
#
# @executed			as the player, positioned & rotated wherever the caller aimed
#
# @input macro		with : compound - see the launch_here documentation in the README
#
# @description		Fly the player to the execution position and rotation, so the destination can be
#					written with `~` and `^` coordinates. A command block never needs absolute numbers.
#

$data modify storage {ns}:work args set value $(with)
function {ns}:v{version}/travel/defaults
function {ns}:v{version}/travel/waypoints/start_here
function {ns}:v{version}/travel/waypoints/target_here
function {ns}:v{version}/travel/start
""")

	write_versioned_function("travel/from_waypoints", f"""
#> from_waypoints
#
# @executed			as & at the player, or anywhere at all for a detached camera
#
# @input macro		with : compound - see the launch_path documentation in the README
#
# @description		Fly along an explicit list of camera waypoints.
#					A single waypoint is completed with the player's own position as the starting one.
#

$data modify storage {ns}:work args set value $(with)
function {ns}:v{version}/travel/defaults
execute unless data storage {ns}:work args.waypoints[0] run return fail
execute unless data storage {ns}:work args.waypoints[1] unless score #mode {ns}.data matches 2 run function {ns}:v{version}/travel/waypoints/prepend_here
execute unless data storage {ns}:work args.waypoints[1] run return fail
function {ns}:v{version}/travel/start
""")


def write_defaults(ns: str, version: str) -> None:
	""" Fill in every optional argument, then turn the string options into scores to branch on. """
	write_versioned_function("travel/defaults", f"""
#> defaults
#
# @output score		#duration, #smoothing, #mode, #ease_path {ns}.data
#
# @description		Complete the caller's arguments so the rest of the pipeline never tests for absence.
#

## Optional arguments
execute unless data storage {ns}:work args.duration run data modify storage {ns}:work args.duration set value 60
execute unless data storage {ns}:work args.smoothing run data modify storage {ns}:work args.smoothing set value 1
execute unless data storage {ns}:work args.delay run data modify storage {ns}:work args.delay set value 0
execute unless data storage {ns}:work args.arc_side run data modify storage {ns}:work args.arc_side set value 0.0
execute unless data storage {ns}:work args.arc_height run data modify storage {ns}:work args.arc_height set value 0.0
execute unless data storage {ns}:work args.tags run data modify storage {ns}:work args.tags set value []

## Easing curve asked for by the whole path, spread across its segments later on
scoreboard players set #ease_path {ns}.data 0
execute if data storage {ns}:work args{{ease:"ease_in"}} run scoreboard players set #ease_path {ns}.data 1
execute if data storage {ns}:work args{{ease:"ease_out"}} run scoreboard players set #ease_path {ns}.data 2
execute if data storage {ns}:work args{{ease:"ease_in_out"}} run scoreboard players set #ease_path {ns}.data 3

## Full precision rotation packets, on unless the caller opted out
scoreboard players set #precise {ns}.data 1
execute if data storage {ns}:work args{{precise_rotation:false}} run scoreboard players set #precise {ns}.data 0

## Where the player rides: spectating the camera (default), or sitting on it with their own body and a free head
scoreboard players set #ride {ns}.data 0
execute if data storage {ns}:work args{{mode:"ride"}} run scoreboard players set #ride {ns}.data 1
scoreboard players set #protect {ns}.data 0
execute if data storage {ns}:work args{{protect:true}} run scoreboard players set #protect {ns}.data 1

## Blocks above the camera where the client of a spectating player keeps their body, which an intro sets for its voice groups
execute store result score #body_height {ns}.data run data get storage {ns}:work args.body_height

## What to do with the player's gamemode (0 = remember and restore, 1 = leave alone, 2 = no player at all)
scoreboard players set #mode {ns}.data 0
execute if data storage {ns}:work args{{gamemode:"keep"}} run scoreboard players set #mode {ns}.data 1
execute if data storage {ns}:work args{{gamemode:"none"}} run scoreboard players set #mode {ns}.data 2

# Riding keeps the player's own gamemode, and a camera with no player has nobody to ride it
execute if score #ride {ns}.data matches 1 if score #mode {ns}.data matches 0 run scoreboard players set #mode {ns}.data 1
execute if score #mode {ns}.data matches 2 run scoreboard players set #ride {ns}.data 0

## A spectating player has no body, so a mannequin can stand in for it
scoreboard players set #double {ns}.data 0
execute if data storage {ns}:work args{{body:"mannequin"}} unless score #mode {ns}.data matches 2 unless score #ride {ns}.data matches 1 run scoreboard players set #double {ns}.data 1
execute if score #double {ns}.data matches 1 run function {ns}:v{version}/travel/double/choose

## Timing, clamped so a zero can never divide anything later on and an absurd value can never be looped over
execute store result score #duration {ns}.data run data get storage {ns}:work args.duration
execute store result score #smoothing {ns}.data run data get storage {ns}:work args.smoothing
execute if score #duration {ns}.data matches ..0 run scoreboard players set #duration {ns}.data 1
execute if score #duration {ns}.data matches {MAX_DURATION + 1}.. run scoreboard players set #duration {ns}.data {MAX_DURATION}
execute if score #smoothing {ns}.data matches ..0 run scoreboard players set #smoothing {ns}.data 1
execute if score #smoothing {ns}.data matches {MAX_SMOOTHING + 1}.. run scoreboard players set #smoothing {ns}.data {MAX_SMOOTHING}
""")


def write_start(ns: str, version: str) -> None:
	""" Turn the resolved arguments into a sampled path and the entity that flies it. """
	write_versioned_function("travel/start", f"""
#> start
#
# @executed			as & at the player, or anywhere at all for a detached camera
#
# @description		Build the path, then summon the display entity that carries the player along it.
#

# The waypoint count drives three separate loops, so an oversized path is refused rather than truncated
execute store result score #count {ns}.data run data get storage {ns}:work args.waypoints
execute if score #count {ns}.data matches {MAX_WAYPOINTS + 1}.. run return run tellraw @s[type=player] {{text:"Cinemalya: a path takes at most {MAX_WAYPOINTS} waypoints",color:"red"}}

# One cinematic per player: a second launch replaces the first instead of fighting over the camera
execute unless score #mode {ns}.data matches 2 run function {ns}:v{version}/playback/stop_silent

## Build the path, cut where a waypoint is reached by teleport
scoreboard players set #pieces {ns}.data 1
execute if data storage {ns}:work args.waypoints[{{tp:true}}] run function {ns}:v{version}/travel/pieces/count
execute if score #pieces {ns}.data matches {MAX_PIECES + 1}.. run return run tellraw @s[type=player] {{text:"Cinemalya: a path takes at most {MAX_PIECES} pieces, which is {MAX_PIECES - 1} teleports",color:"red"}}
function {ns}:v{version}/travel/shared/find
execute if score #new {ns}.data matches 0 run function {ns}:v{version}/travel/shared/load
execute if score #new {ns}.data matches 1 run function {ns}:v{version}/travel/prepare

# A camera that holds long enough before flying builds its path meanwhile. The resistance of `protect` lasts as long as the path, so it needs it now
execute store result score #deferred {ns}.data run data get storage {ns}:work args.delay
scoreboard players operation #deferred {ns}.data -= #queued {ns}.data
execute if score #protect {ns}.data matches 1 run scoreboard players set #deferred {ns}.data 0
execute unless score #deferred {ns}.data matches 1.. run function {ns}:v{version}/travel/build

## Hand over to the entity, tagging the player so the summoned entity can find them
execute unless score #mode {ns}.data matches 2 run function #{ns}:v1/signals/on_launch
execute unless score #mode {ns}.data matches 2 run tag @s add {ns}.temp
execute summon item_display run function {ns}:v{version}/travel/spawn
execute unless score #mode {ns}.data matches 2 run tag @s remove {ns}.temp
""")

	write_versioned_function("travel/prepare", f"""
function {ns}:v{version}/travel/waypoints/normalize
function {ns}:v{version}/travel/budget
function {ns}:v{version}/travel/shared/keep
""")

	write_versioned_function("travel/build", f"""
#> build
#
# @input storage	{ns}:work args : the arguments, with their waypoints normalized
# @input score		{", ".join(f"#{score}" for score in BUILD_SCORES)} {ns}.data
# @output storage	{ns}:work frames
#
# @description		Build the path, unless an earlier launch of the same one did.
#

execute if score #path {ns}.data = #shared {ns}.data if data storage {ns}:work shared.frames run return run function {ns}:v{version}/travel/shared/load_frames
function {ns}:v{version}/travel/build_frames
execute if score #path {ns}.data = #shared {ns}.data run function {ns}:v{version}/travel/shared/keep_frames
""")

	write_versioned_function("travel/build_frames", f"""
scoreboard players set #frame_offset {ns}.data 0
scoreboard players set #first_at {ns}.data 1
scoreboard players set #hold_total {ns}.data 0
scoreboard players set #wp_offset {ns}.data 0
execute if score #pieces {ns}.data matches 2.. run return run function {ns}:v{version}/travel/pieces/main
function {ns}:v{version}/travel/control/main
function {ns}:v{version}/travel/sample/main
function {ns}:v{version}/travel/frames/main
""")

	write_versioned_function("travel/budget", f"""
#> budget
#
# @input score		#count, #pieces, #duration, #timed_count, #timed_ticks, #ease_path {ns}.data
# @output score		#smoothing {ns}.data : raised until the travel stays under {MAX_FRAMES} frames
# @output score		#spare {ns}.data : the samples each piece may take on top of one per segment, negative without room for a curve
#
# @description		Share the commands of the launch: the waypoints and the frames come first, the curve gets the rest.
#

## Ticks the travel lasts: the segments without a duration of their own share the total, the others add theirs
scoreboard players operation #flown {ns}.data = #count {ns}.data
scoreboard players operation #flown {ns}.data -= #pieces {ns}.data
scoreboard players operation #ticks {ns}.data = #flown {ns}.data
scoreboard players operation #ticks {ns}.data -= #timed_count {ns}.data
scoreboard players operation #ticks {ns}.data *= #duration {ns}.data
scoreboard players operation #ticks {ns}.data /= #flown {ns}.data
scoreboard players operation #ticks {ns}.data += #timed_ticks {ns}.data

## A long travel buys its length with softer steps rather than with a frame list nothing can hold
scoreboard players operation #n {ns}.data = #ticks {ns}.data
scoreboard players add #n {ns}.data {MAX_FRAMES - 1}
scoreboard players operation #n {ns}.data /= #{MAX_FRAMES} {ns}.data
scoreboard players operation #smoothing {ns}.data > #n {ns}.data

## Samples the commands left can pay for
scoreboard players set #spare {ns}.data {LAUNCH_BUDGET}
scoreboard players operation #n {ns}.data = #count {ns}.data
scoreboard players operation #n {ns}.data *= #{WAYPOINT_COST + CURVE_COST} {ns}.data
scoreboard players operation #spare {ns}.data -= #n {ns}.data
scoreboard players set #frame_cost {ns}.data {FRAME_COST}
execute unless score #ease_path {ns}.data matches 0 run scoreboard players set #frame_cost {ns}.data {FRAME_COST + EASE_COST}
execute if data storage {ns}:work args.waypoints[].ease run scoreboard players set #frame_cost {ns}.data {FRAME_COST + EASE_COST}
scoreboard players operation #n {ns}.data = #ticks {ns}.data
scoreboard players operation #n {ns}.data /= #smoothing {ns}.data
scoreboard players operation #n {ns}.data *= #frame_cost {ns}.data
scoreboard players operation #spare {ns}.data -= #n {ns}.data
scoreboard players operation #spare {ns}.data /= #{SAMPLE_COST} {ns}.data
scoreboard players operation #spare {ns}.data /= #pieces {ns}.data
""")

	write_versioned_function("travel/spawn", f"""
#> spawn
#
# @executed			as the freshly summoned item_display & at the launch position
#
# @description		Register the cinematic, store its path, then attach the player to it.
#

## Identity and conventions
scoreboard players add #next_id {ns}.id 1
scoreboard players operation @s {ns}.id = #next_id {ns}.id
scoreboard players add #entities {ns}.data 1
tag @s add {ns}.cinematic
tag @s add smithed.entity
tag @s add smithed.strict
tag @s add global.ignore
tag @s add global.ignore.kill
execute if score #precise {ns}.data matches 1 run tag @s add {ns}.precise
function {ns}:v{version}/travel/tags/main

## Timing state, and the client-side interpolation that hides the per-frame jumps
# The first frame leaves at once, as the client takes `smoothing` ticks to glide to it
scoreboard players operation @s {ns}.smoothing = #smoothing {ns}.data
scoreboard players operation @s {ns}.frame = #smoothing {ns}.data
scoreboard players remove @s {ns}.frame 1
scoreboard players set @s {ns}.age 0
execute if score #body_height {ns}.data matches 1.. run scoreboard players operation @s {ns}.body_height = #body_height {ns}.data
execute store result score @s {ns}.delay run data get storage {ns}:work args.delay
execute store result entity @s teleport_duration int 1 run scoreboard players get #smoothing {ns}.data

## Start on the first waypoint, holding an item that renders nothing
data modify entity @s Pos set from storage {ns}:work args.waypoints[0].pos
data modify entity @s Rotation set from storage {ns}:work args.waypoints[0].rot
data modify entity @s item set value {{id:"minecraft:stone",count:1,components:{{"minecraft:item_model":"minecraft:air"}}}}
execute if data storage {ns}:work args.particle run function {ns}:v{version}/travel/set_particle

## Give this cinematic its path, or what it takes to build it later
execute store result storage {ns}:work sel.i int 1 run scoreboard players get @s {ns}.id
execute unless score #deferred {ns}.data matches 1.. run function {ns}:v{version}/travel/store_path with storage {ns}:work sel
execute if score #deferred {ns}.data matches 1.. run function {ns}:v{version}/travel/deferred/store with storage {ns}:work sel

## Attach the player, unless this is a free flying camera
execute if score #mode {ns}.data matches 2 run tag @s add {ns}.detached
execute if score #mode {ns}.data matches 1 run tag @s add {ns}.keep_gamemode
execute if score #ride {ns}.data matches 1 run tag @s add {ns}.ride
execute unless score #mode {ns}.data matches 2 run function {ns}:v{version}/travel/attach
""")

	write_versioned_function("travel/store_path", f"""
#> store_path
#
# @executed			as the cinematic entity
#
# @input macro		i : int - the cinematic id
#
# @description		Move the freshly built frame lists into this cinematic's own storage slot, then arm its first teleport and its first waypoint event.
#

$data modify storage {ns}:work paths.i$(i) set value {{}}
$data modify storage {ns}:work paths.i$(i).points set from storage {ns}:work frames.points
$data modify storage {ns}:work paths.i$(i).rotations set from storage {ns}:work frames.rotations
$data modify storage {ns}:work paths.i$(i).events set from storage {ns}:work frames.events
$execute if data storage {ns}:work frames.cuts[0] run data modify storage {ns}:work paths.i$(i).cuts set from storage {ns}:work frames.cuts

scoreboard players set @s {ns}.popped 0
execute store result score @s {ns}.cut run data get storage {ns}:work frames.cuts[0].at
execute store result score @s {ns}.event run data get storage {ns}:work frames.events[0].at
""")

	write_versioned_function("travel/set_particle", f"""
#> set_particle
#
# @executed			as the cinematic entity
#
# @description		Remember the particle to trail behind the camera. The tag keeps playback from reading NBT for nothing.
#

tag @s add {ns}.particle
data modify entity @s item.components."minecraft:custom_data".particle set from storage {ns}:work args.particle
""")

	write_versioned_function("travel/attach", f"""
#> attach
#
# @executed			as the cinematic entity
#
# @description		Bind the launching player to this cinematic and hand them over to the camera.
#

execute unless entity @s[tag={ns}.keep_gamemode] run function {ns}:v{version}/travel/remember_gamemode
scoreboard players operation @p[tag={ns}.temp] {ns}.id = @s {ns}.id
execute if score #double {ns}.data matches 1 run tag @s add {ns}.double
execute if score #double {ns}.data matches 1 run data modify entity @s item.components."minecraft:custom_data".pose set from storage {ns}:work double.pose
execute if score #protect {ns}.data matches 1 run function {ns}:v{version}/travel/protect
execute if entity @s[tag={ns}.ride] run return run ride @p[tag={ns}.temp] mount @s

# As the player: a gamemode set by anyone else is announced in their chat
execute as @p[tag={ns}.temp] run gamemode spectator @s
spectate @s @p[tag={ns}.temp]
""")

	write_versioned_function("travel/protect", f"""
#> protect
#
# @executed			as the cinematic entity
#
# @description		Make the rider immune to damage for as long as the cinematic can last, plus a margin.
#					The effect is cleared when it ends, which also clears a resistance the player already had.
#

tag @s add {ns}.protect
execute store result score #protect_ticks {ns}.data run data get storage {ns}:work frames.points
scoreboard players operation #protect_ticks {ns}.data *= #smoothing {ns}.data
scoreboard players operation #protect_ticks {ns}.data += #hold_total {ns}.data
scoreboard players operation #protect_ticks {ns}.data /= #20 {ns}.data
scoreboard players add #protect_ticks {ns}.data 3
execute store result storage {ns}:work sel.seconds int 1 run scoreboard players get #protect_ticks {ns}.data
function {ns}:v{version}/travel/protect_rider with storage {ns}:work sel
""")

	write_versioned_function("travel/protect_rider", f"""
$effect give @p[tag={ns}.temp] minecraft:resistance $(seconds) 255 true
""")

	write_versioned_function("travel/remember_gamemode", f"""
#> remember_gamemode
#
# @executed			as the cinematic entity
#
# @description		Store the player's gamemode on the entity, so it survives them disconnecting mid-flight.
#

execute if entity @p[tag={ns}.temp,gamemode=survival] run tag @s add {ns}.was_survival
execute if entity @p[tag={ns}.temp,gamemode=adventure] run tag @s add {ns}.was_adventure
execute if entity @p[tag={ns}.temp,gamemode=creative] run tag @s add {ns}.was_creative

# A player still in spectator was carried over from a cinematic that a launch just replaced
execute if entity @p[tag={ns}.temp,gamemode=spectator,tag={ns}.carry_survival] run tag @s add {ns}.was_survival
execute if entity @p[tag={ns}.temp,gamemode=spectator,tag={ns}.carry_adventure] run tag @s add {ns}.was_adventure
execute if entity @p[tag={ns}.temp,gamemode=spectator,tag={ns}.carry_creative] run tag @s add {ns}.was_creative
tag @p[tag={ns}.temp] remove {ns}.carry_survival
tag @p[tag={ns}.temp] remove {ns}.carry_adventure
tag @p[tag={ns}.temp] remove {ns}.carry_creative
""")


def write_deferred(ns: str, version: str) -> None:
	""" Building the path of a camera while it holds still, one camera per tick, so launching a whole server at once costs no long tick. """
	write_versioned_function("travel/deferred/store", f"""
#> store
#
# @executed			as the cinematic entity
#
# @input macro		i : int - the cinematic id
#
# @description		Put aside everything `travel/build` reads.
#

tag @s add {ns}.waiting
scoreboard players add #queued {ns}.data 1
$data modify storage {ns}:work paths.i$(i) set value {{deferred:{{}}}}
$data modify storage {ns}:work paths.i$(i).deferred.args set from storage {ns}:work args
{as_macro(save_scores(ns, "paths.i$(i).deferred"))}
""")

	write_versioned_function("travel/deferred/turn", f"""
#> turn
#
# @executed			as & at a cinematic entity whose path is not built yet
#
# @description		The first camera to come here on a tick builds its path. The others wait, unless they are about to fly.
#

scoreboard players add #queued {ns}.data 1
execute if score #queued {ns}.data matches 2.. if score @s {ns}.delay matches 2.. run return 0
tag @s remove {ns}.waiting
execute store result storage {ns}:work sel.i int 1 run scoreboard players get @s {ns}.id
function {ns}:v{version}/travel/deferred/load with storage {ns}:work sel
function {ns}:v{version}/travel/build
execute store result storage {ns}:work sel.i int 1 run scoreboard players get @s {ns}.id
function {ns}:v{version}/travel/store_path with storage {ns}:work sel
""")

	write_versioned_function("travel/deferred/load", f"""
$data modify storage {ns}:work args set from storage {ns}:work paths.i$(i).deferred.args
{as_macro(load_scores(ns, "paths.i$(i).deferred"))}
""")


def write_extra_tags(ns: str, version: str) -> None:
	""" Copy the caller's own tags onto the cinematic entity, one macro per tag. """
	write_versioned_function("travel/tags/main", f"""
#> main
#
# @executed			as the cinematic entity
#
# @description		Apply every tag the caller asked for on top of the conventional ones.
#

execute store result score #tag_count {ns}.data run data get storage {ns}:work args.tags
execute if score #tag_count {ns}.data matches {MAX_TAGS + 1}.. run scoreboard players set #tag_count {ns}.data {MAX_TAGS}
scoreboard players set #t {ns}.data 0
function {ns}:v{version}/travel/tags/loop
""")

	write_versioned_function("travel/tags/loop", f"""
execute if score #t {ns}.data < #tag_count {ns}.data run function {ns}:v{version}/travel/tags/one
""")

	write_versioned_function("travel/tags/one", f"""
execute store result storage {ns}:work sel.i int 1 run scoreboard players get #t {ns}.data
function {ns}:v{version}/travel/tags/read with storage {ns}:work sel
function {ns}:v{version}/travel/tags/apply with storage {ns}:work one_tag
scoreboard players add #t {ns}.data 1
function {ns}:v{version}/travel/tags/loop
""")

	write_versioned_function("travel/tags/read", f"""
$data modify storage {ns}:work one_tag.name set from storage {ns}:work args.tags[$(i)]
""")

	write_versioned_function("travel/tags/apply", """
$tag @s add $(name)
""")


def main() -> None:
	""" Write everything that turns a call into a flying camera. """
	ns: str = Mem.ctx.project_id
	version: str = Mem.ctx.project_version

	write_entry_points(ns, version)
	write_defaults(ns, version)
	write_waypoints(ns, version)
	write_control(ns, version)
	write_sampling(ns, version)
	write_frames(ns, version)
	write_pieces(ns, version)
	write_start(ns, version)
	write_shared(ns, version)
	write_deferred(ns, version)
	write_extra_tags(ns, version)

