
#> cinemalya:v1.4.0/playback/hold_player
#
# @executed	at @s
#
# @within	cinemalya:v1.4.0/playback/tick
#
# @input score		#sync cinemalya.data : 0 on the ticks the client gets its position and its camera again
# 
# @description		Keep the player glued to the camera. Re-issuing /spectate every tick is what
# 				survives a death, a dimension change, or the player pressing a movement key.
# 				It costs and sends nothing while they are still attached, which the server moves along by itself.
# 				A teleport detaches them, so the /spectate after it reaches the client again.
#

execute if entity @s[tag=cinemalya.ride] run return run function cinemalya:v1.4.0/playback/hold_rider
execute if score #sync cinemalya.data matches 0 run tp @a[tag=cinemalya.temp,limit=1] @s
execute unless score @s cinemalya.body_height matches 1.. store success score #attached cinemalya.data run spectate @s @a[tag=cinemalya.temp,limit=1]
execute if score @s cinemalya.body_height matches 1.. store result storage cinemalya:work sel.height int 1 run scoreboard players get @s cinemalya.body_height
execute if score @s cinemalya.body_height matches 1.. run function cinemalya:v1.4.0/playback/spectate_apart with storage cinemalya:work sel
execute if score #attached cinemalya.data matches 0 unless score #sync cinemalya.data matches 0 run tp @a[tag=cinemalya.temp,limit=1] @s
execute if entity @s[tag=cinemalya.double,tag=!cinemalya.has_double] at @s run function cinemalya:v1.4.0/travel/double/spawn with entity @s item.components."minecraft:custom_data"
execute if entity @s[tag=cinemalya.double] run function cinemalya:v1.4.0/playback/move_double
function cinemalya:v1.4.0/playback/advance

