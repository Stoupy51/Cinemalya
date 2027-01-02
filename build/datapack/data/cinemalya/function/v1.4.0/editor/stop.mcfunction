
#> cinemalya:v1.4.0/editor/stop
#
# @executed	as the player
#
# @within	cinemalya:v1.4.0/api/editor/stop
#
# @description		Take the editor item back. The last editor to stop also clears the shared path and its duration.
#

execute unless entity @s[tag=cinemalya.editor] run return fail
tag @s remove cinemalya.editor
scoreboard players reset @s cinemalya.selected
scoreboard players remove #editors cinemalya.data 1
clear @s *[custom_data~{cinemalya:{editor:true}}]
execute if score #editors cinemalya.data matches 1.. run return run function cinemalya:v1.4.0/editor/refresh
data remove storage cinemalya:editor duration
function cinemalya:v1.4.0/editor/reset

