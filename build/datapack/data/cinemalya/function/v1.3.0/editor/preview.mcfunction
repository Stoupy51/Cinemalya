
#> cinemalya:v1.3.0/editor/preview
#
# @executed	at @s
#
# @within	cinemalya:v1.3.0/editor/on_use
#			cinemalya:v1.3.0/editor/export/timed_preview
#
# @description		Fly the player along the keyframes, timed like the exported command.
#

execute if score #keyframes cinemalya.data matches ..1 run return run title @s actionbar {text:"Place at least two keyframes to preview",color:"red"}
execute unless data storage cinemalya:editor duration run data modify storage cinemalya:editor duration set value 200
data modify storage cinemalya:editor preview set value {with:{}}
data modify storage cinemalya:editor preview.with.duration set from storage cinemalya:editor duration
data modify storage cinemalya:editor preview.with.waypoints set from storage cinemalya:editor keyframes
function cinemalya:v1.3.0/travel/from_waypoints with storage cinemalya:editor preview

