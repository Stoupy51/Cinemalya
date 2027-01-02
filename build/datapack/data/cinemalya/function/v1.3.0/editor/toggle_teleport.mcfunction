
#> cinemalya:v1.3.0/editor/toggle_teleport
#
# @executed	at @s
#
# @within	cinemalya:v1.3.0/editor/on_swap
#
# @description		Mark the keyframe they selected, or the last one, as reached by teleport, or unmark it.
# 				A teleport has no line leading to it.
#

function cinemalya:v1.3.0/editor/target
execute store result score #first cinemalya.data run data get storage cinemalya:editor keyframes[0].id
execute if score #target cinemalya.data = #first cinemalya.data run return run title @s actionbar {text:"A teleport needs a keyframe to leave from",color:"red"}
function cinemalya:v1.3.0/editor/flip_teleport with storage cinemalya:editor target
function cinemalya:v1.3.0/editor/refresh
execute if score #teleport cinemalya.data matches 0 run title @s actionbar [{text:"Keyframe ",color:"gold"},{score:{name:"#target_n",objective:"cinemalya.data"},color:"yellow"},{text:" is flown to again",color:"gold"}]
execute if score #teleport cinemalya.data matches 0 run playsound minecraft:ui.button.click master @s ~ ~ ~ 0.5 0.8
execute if score #teleport cinemalya.data matches 1 run title @s actionbar [{text:"Keyframe ",color:"gold"},{score:{name:"#target_n",objective:"cinemalya.data"},color:"yellow"},{text:" is reached by teleport",color:"aqua"}]
execute if score #teleport cinemalya.data matches 1 run playsound minecraft:entity.enderman.teleport master @s ~ ~ ~ 0.4 1.4

