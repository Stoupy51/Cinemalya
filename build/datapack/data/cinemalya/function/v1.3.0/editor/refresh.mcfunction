
#> cinemalya:v1.3.0/editor/refresh
#
# @within	cinemalya:v1.3.0/editor/stop
#			cinemalya:v1.3.0/editor/place
#			cinemalya:v1.3.0/editor/move
#			cinemalya:v1.3.0/editor/remove
#			cinemalya:v1.3.0/editor/toggle_teleport
#			cinemalya:v1.3.0/editor/select
#
# @input score		#target cinemalya.data : the id of a keyframe
# @output score		#target_n cinemalya.data : its number in the path, 0 when it is not in it
# 
# @description		Number the keyframes again and rebuild the trail, once the path changed.
#

data modify storage cinemalya:editor trail set value []
data modify storage cinemalya:editor iter set from storage cinemalya:editor keyframes
scoreboard players set #n cinemalya.data 0
scoreboard players set #target_n cinemalya.data 0
execute if data storage cinemalya:editor iter[0] run function cinemalya:v1.3.0/editor/refresh_next

