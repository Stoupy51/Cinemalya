
#> cinemalya:v1.3.0/editor/remove
#
# @executed	as & at the player
#
# @within	cinemalya:v1.3.0/editor/on_attack
#
# @description		Remove the keyframe they selected, or the last one. The path flies straight on between its neighbours.
#

execute if score #keyframes cinemalya.data matches ..0 run return run title @s actionbar {text:"No keyframe to remove",color:"red"}
function cinemalya:v1.3.0/editor/target
function cinemalya:v1.3.0/editor/take_out with storage cinemalya:editor target
function cinemalya:v1.3.0/editor/refresh
title @s actionbar [{text:"Keyframe removed, ",color:"gold"},{score:{name:"#keyframes",objective:"cinemalya.data"},color:"yellow"},{text:" left",color:"gold"}]
playsound minecraft:ui.button.click master @s ~ ~ ~ 0.5 0.8

