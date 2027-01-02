
#> cinemalya:v1.4.0/editor/move
#
# @executed	at @s
#
# @within	cinemalya:v1.4.0/editor/on_use
#
# @description		Bring the selected keyframe to the player's eyes and rotation, then unselect it.
#

function cinemalya:v1.4.0/editor/target
execute anchored eyes positioned ^ ^ ^ summon marker run function cinemalya:v1.4.0/editor/read_eyes
function cinemalya:v1.4.0/editor/move_to with storage cinemalya:editor target
scoreboard players reset @s cinemalya.selected
function cinemalya:v1.4.0/editor/refresh
title @s actionbar [{text:"Keyframe ",color:"gold"},{score:{name:"#target_n",objective:"cinemalya.data"},color:"yellow"},{text:" moved here",color:"gold"}]
playsound minecraft:ui.button.click master @s ~ ~ ~ 0.5 1.6

