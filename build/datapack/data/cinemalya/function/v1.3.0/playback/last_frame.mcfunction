
#> cinemalya:v1.3.0/playback/last_frame
#
# @executed	at @s
#
# @within	cinemalya:v1.3.0/playback/pop
#
# @description		Give the client the time to glide to the last frame before the camera goes.
#

execute if score @s cinemalya.smoothing matches ..1 run return run function cinemalya:v1.3.0/playback/finish
tag @s add cinemalya.landing
scoreboard players operation @s cinemalya.delay = @s cinemalya.smoothing
scoreboard players remove @s cinemalya.delay 2

