
#> cinemalya:v1.3.0/editor/refresh_next
#
# @within	cinemalya:v1.3.0/editor/refresh
#			cinemalya:v1.3.0/editor/refresh_next
#

scoreboard players add #n cinemalya.data 1
execute store result score #id cinemalya.data run data get storage cinemalya:editor iter[0].id
execute if score #id cinemalya.data = #target cinemalya.data run scoreboard players operation #target_n cinemalya.data = #n cinemalya.data

data modify storage cinemalya:editor number set value {suffix:"",color:"gold"}
execute if data storage cinemalya:editor iter[0].tp run data modify storage cinemalya:editor number set value {suffix:" TP",color:"aqua"}
execute as @a[tag=cinemalya.editor] if score @s cinemalya.selected = #id cinemalya.data run data modify storage cinemalya:editor number.color set value "green"
execute store result storage cinemalya:editor number.n int 1 run scoreboard players get #n cinemalya.data
data modify storage cinemalya:editor number.id set from storage cinemalya:editor iter[0].id
function cinemalya:v1.3.0/editor/write_number with storage cinemalya:editor number

execute if score #n cinemalya.data matches 2.. unless data storage cinemalya:editor iter[0].tp run function cinemalya:v1.3.0/editor/trail/add
data modify storage cinemalya:editor previous set from storage cinemalya:editor iter[0].pos
data remove storage cinemalya:editor iter[0]
execute if data storage cinemalya:editor iter[0] run function cinemalya:v1.3.0/editor/refresh_next

