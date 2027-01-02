
#> cinemalya:v1.3.0/editor/flip_teleport
#
# @executed	at @s
#
# @within	cinemalya:v1.3.0/editor/toggle_teleport with storage cinemalya:editor target
#
# @args		id (unknown)
#

$execute store success score #teleport cinemalya.data unless data storage cinemalya:editor keyframes[{id:$(id)}].tp
$execute if score #teleport cinemalya.data matches 0 run data remove storage cinemalya:editor keyframes[{id:$(id)}].tp
$execute if score #teleport cinemalya.data matches 1 run data modify storage cinemalya:editor keyframes[{id:$(id)}].tp set value true

