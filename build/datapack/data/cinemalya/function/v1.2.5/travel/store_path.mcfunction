
#> cinemalya:v1.2.5/travel/store_path
#
# @executed	as the cinematic entity
#
# @within	cinemalya:v1.2.5/travel/spawn with storage cinemalya:work sel
#			cinemalya:v1.2.5/travel/deferred/turn with storage cinemalya:work sel
#
# @args		i (unknown)
#
# @input macro		i : int - the cinematic id
# 
# @description		Move the freshly built frame lists into this cinematic's own storage slot, then arm its first teleport and its first waypoint event.
#

$data modify storage cinemalya:work paths.i$(i) set value {}
$data modify storage cinemalya:work paths.i$(i).points set from storage cinemalya:work frames.points
$data modify storage cinemalya:work paths.i$(i).rotations set from storage cinemalya:work frames.rotations
$data modify storage cinemalya:work paths.i$(i).events set from storage cinemalya:work frames.events
$execute if data storage cinemalya:work frames.cuts[0] run data modify storage cinemalya:work paths.i$(i).cuts set from storage cinemalya:work frames.cuts

scoreboard players set @s cinemalya.popped 0
execute store result score @s cinemalya.cut run data get storage cinemalya:work frames.cuts[0].at
execute store result score @s cinemalya.event run data get storage cinemalya:work frames.events[0].at

