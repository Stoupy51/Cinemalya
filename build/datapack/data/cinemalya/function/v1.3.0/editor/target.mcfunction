
#> cinemalya:v1.3.0/editor/target
#
# @executed	at @s
#
# @within	cinemalya:v1.3.0/editor/move
#			cinemalya:v1.3.0/editor/remove
#			cinemalya:v1.3.0/editor/toggle_teleport
#
# @output score		#target cinemalya.data : the id of the keyframe they selected, or of the last one
# @output storage	cinemalya:editor target.id : the same
#

execute store result score #target cinemalya.data run data get storage cinemalya:editor keyframes[-1].id
execute if score @s cinemalya.selected matches 1.. run scoreboard players operation #target cinemalya.data = @s cinemalya.selected
execute store result storage cinemalya:editor target.id int 1 run scoreboard players get #target cinemalya.data

