
#> cinemalya:v1.3.0/editor/select
#
# @executed	as & at the player
#
# @within	cinemalya:v1.3.0/editor/on_attack
#
# @description		Select the keyframe whose number they aim at, or unselect theirs when they aim at it again or at none.
#

scoreboard players add @s cinemalya.selected 0
scoreboard players set #target cinemalya.data 0
function cinemalya:v1.3.0/editor/aim
execute if score #target cinemalya.data matches 0 if score @s cinemalya.selected matches 0 run return run title @s actionbar {text:"Aim at the number of a keyframe to select it",color:"red"}
execute if score #target cinemalya.data = @s cinemalya.selected run scoreboard players set #target cinemalya.data 0
scoreboard players operation @s cinemalya.selected = #target cinemalya.data
function cinemalya:v1.3.0/editor/refresh

# A number whose keyframe was cleared while its chunk was unloaded selects nothing
execute if score #target_n cinemalya.data matches 0 run scoreboard players set @s cinemalya.selected 0
execute if score #target_n cinemalya.data matches 0 run title @s actionbar {text:"No keyframe selected",color:"gold"}
execute if score #target_n cinemalya.data matches 0 run return run playsound minecraft:ui.button.click master @s ~ ~ ~ 0.5 0.8
title @s actionbar [{score:{name:"#target_n",objective:"cinemalya.data"},color:"green"},{text:" selected. ",color:"green"},{keybind:"key.use",color:"yellow"},{text:": move it here, ",color:"white"},{keybind:"key.attack",color:"yellow"},{text:": remove it, ",color:"white"},{keybind:"key.swapOffhand",color:"yellow"},{text:": teleport",color:"white"}]
playsound minecraft:ui.button.click master @s ~ ~ ~ 0.5 1.2

