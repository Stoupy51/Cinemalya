
#> cinemalya:v1.4.0/editor/label
#
# @executed	anchored eyes & positioned ^ ^ ^
#
# @within	cinemalya:v1.4.0/editor/place [ anchored eyes & positioned ^ ^ ^ ]
#
# @output storage	cinemalya:editor new : {id:int,pos:[x,y,z]}, the keyframe being placed
#

tag @s add cinemalya.keyframe
scoreboard players operation @s cinemalya.data = #keyframe_id cinemalya.data
data modify entity @s billboard set value "center"
data modify entity @s see_through set value 1b
data modify entity @s transformation.scale set value [2.0f,2.0f,2.0f]
data modify storage cinemalya:editor new set value {}
execute store result storage cinemalya:editor new.id int 1 run scoreboard players get #keyframe_id cinemalya.data
data modify storage cinemalya:editor new.pos set from entity @s Pos

