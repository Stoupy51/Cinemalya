
#> cinemalya:v1.3.0/intro/join_group
#
# @executed	at @s
#
# @within	cinemalya:v1.3.0/intro/one_player
#
# @output storage	cinemalya:input intro_launch.body_height : where the body of this player waits, one group every 100 blocks above the camera
# 
# @description		Each player joins the group after the one the previous player joined, which keeps the groups even.
#

tag @s remove cinemalya.intro.grouped
scoreboard players add #group cinemalya.data 1
execute if score #group cinemalya.data > #groups cinemalya.data run scoreboard players set #group cinemalya.data 1
execute store result storage cinemalya:input intro_launch.body_height int 100 run scoreboard players get #group cinemalya.data

