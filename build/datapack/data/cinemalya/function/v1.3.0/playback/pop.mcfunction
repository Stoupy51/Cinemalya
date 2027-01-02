
#> cinemalya:v1.3.0/playback/pop
#
# @executed	at @s
#
# @within	cinemalya:v1.3.0/playback/advance with storage cinemalya:work sel
#
# @args		i (unknown)
#
# @input macro		i : int - the cinematic id
# 
# @description		Take the next frame off this cinematic's path and move onto it. Popping keeps the
# 				work per tick constant no matter how long the path is. The entity is written once,
# 				as each write saves and loads it whole.
#

data modify storage cinemalya:work frame set value {}
$data modify storage cinemalya:work frame.Pos set from storage cinemalya:work paths.i$(i).points[0]
$data remove storage cinemalya:work paths.i$(i).points[0]
$data modify storage cinemalya:work frame.Rotation set from storage cinemalya:work paths.i$(i).rotations[0]
$data remove storage cinemalya:work paths.i$(i).rotations[0]
execute if entity @s[tag=cinemalya.precise] store success storage cinemalya:work frame.OnGround byte 1 store success score @s cinemalya.ground unless score @s cinemalya.ground matches 1
data modify entity @s {} merge from storage cinemalya:work frame
execute if entity @s[tag=cinemalya.particle] run function cinemalya:v1.3.0/playback/particle
function cinemalya:v1.3.0/playback/count_pop with storage cinemalya:work sel
$execute unless data storage cinemalya:work paths.i$(i).points[0] run function cinemalya:v1.3.0/playback/last_frame

