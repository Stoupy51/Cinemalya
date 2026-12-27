
#> cinemalya:v1.2.5/playback/stop_one
#
# @executed	as @e[type=item_display,tag=cinemalya.cinematic,predicate=cinemalya:has_same_id]
#
# @within	cinemalya:v1.2.5/playback/stop_for_player [ as @e[type=item_display,tag=cinemalya.cinematic,predicate=cinemalya:has_same_id] ]
#

# Until the server's next tick, a body kept apart is where the last attach sent it
execute if score @s cinemalya.body_height matches 1.. run tp @a[tag=cinemalya.temp,limit=1] @s
execute if entity @s[tag=cinemalya.protect] run effect clear @a[tag=cinemalya.temp,limit=1] minecraft:resistance
execute if score #restore cinemalya.data matches 1 run function cinemalya:v1.2.5/playback/restore_gamemode
execute if score #restore cinemalya.data matches 0 run function cinemalya:v1.2.5/playback/carry_gamemode
function cinemalya:v1.2.5/playback/kill

