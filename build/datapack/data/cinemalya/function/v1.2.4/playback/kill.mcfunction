
#> cinemalya:v1.2.4/playback/kill
#
# @executed	at @s
#
# @within	cinemalya:v1.2.4/playback/tick
#			cinemalya:v1.2.4/playback/finish
#			cinemalya:v1.2.4/playback/stop_one
#
# @description		Dispose of the camera and the path it was flying, keeping #entities in step.
#

# A waypoint's function may have stopped this cinematic in the middle of its own frame, which then ends it a second time
execute unless entity @s[tag=cinemalya.cinematic] run return 0
tag @s remove cinemalya.cinematic

scoreboard players remove #entities cinemalya.data 1
execute if entity @s[tag=cinemalya.double] run function cinemalya:v1.2.4/playback/remove_double
execute store result storage cinemalya:work sel.i int 1 run scoreboard players get @s cinemalya.id
function cinemalya:v1.2.4/playback/clear_path with storage cinemalya:work sel
kill @s

# A camera that was never counted, left in a chunk by an older version, takes the count under the cameras still flying
execute if score #entities cinemalya.data matches ..0 store result score #entities cinemalya.data if entity @e[type=item_display,tag=cinemalya.cinematic]

