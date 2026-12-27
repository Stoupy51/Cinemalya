
#> cinemalya:v1.2.4/travel/deferred/turn
#
# @executed	at @s
#
# @within	cinemalya:v1.2.4/playback/advance
#
# @description		The first camera to come here on a tick builds its path. The others wait, unless they are about to fly.
#

scoreboard players add #queued cinemalya.data 1
execute if score #queued cinemalya.data matches 2.. if score @s cinemalya.delay matches 2.. run return 0
tag @s remove cinemalya.waiting
execute store result storage cinemalya:work sel.i int 1 run scoreboard players get @s cinemalya.id
function cinemalya:v1.2.4/travel/deferred/load with storage cinemalya:work sel
function cinemalya:v1.2.4/travel/build
execute store result storage cinemalya:work sel.i int 1 run scoreboard players get @s cinemalya.id
function cinemalya:v1.2.4/travel/store_path with storage cinemalya:work sel

