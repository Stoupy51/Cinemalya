
#> cinemalya:v1.3.0/editor/move_to
#
# @executed	at @s
#
# @within	cinemalya:v1.3.0/editor/move with storage cinemalya:editor target
#
# @args		id (unknown)
#

$data modify storage cinemalya:editor keyframes[{id:$(id)}].pos set from storage cinemalya:editor eyes
$data modify storage cinemalya:editor keyframes[{id:$(id)}].rot set from entity @s Rotation
$execute anchored eyes positioned ^ ^ ^ run tp @e[type=text_display,tag=cinemalya.keyframe,scores={cinemalya.data=$(id)},limit=1] ~ ~ ~

