
#> cinemalya:v1.4.0/playback/tick
#
# @executed	at @s
#
# @within	cinemalya:v1.4.0/tick [ at @s ]
#
# @description		Resolve the player riding this cinematic, then advance it by one tick.
#

# Whether the client gets everything again on this tick: 0 when it does
scoreboard players add @s cinemalya.age 1
scoreboard players operation #sync cinemalya.data = @s cinemalya.age
scoreboard players operation #sync cinemalya.data += @s cinemalya.id
scoreboard players operation #sync cinemalya.data %= #40 cinemalya.data
execute if score @s cinemalya.age matches ..10 run scoreboard players set #sync cinemalya.data 0

# The client learns a new camera with a quantised rotation, corrected while it holds still. In flight, every frame does it
execute if score #sync cinemalya.data matches 0 if score @s cinemalya.delay matches 1.. if entity @s[tag=cinemalya.precise] run function cinemalya:v1.4.0/playback/precise_rotation

# A free flying camera has nobody to carry along
execute if entity @s[tag=cinemalya.detached] run return run function cinemalya:v1.4.0/playback/advance

# Tag the rider, storing success so the same selector also tells us whether they are still online
scoreboard players operation #player_id cinemalya.id = @s cinemalya.id
execute store success score #found cinemalya.data run tag @a[predicate=cinemalya:has_same_id,limit=1] add cinemalya.temp
execute if score #found cinemalya.data matches 0 run return run function cinemalya:v1.4.0/playback/kill

function cinemalya:v1.4.0/playback/hold_player
tag @a[tag=cinemalya.temp,limit=1] remove cinemalya.temp

