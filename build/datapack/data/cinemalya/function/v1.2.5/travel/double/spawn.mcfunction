
#> cinemalya:v1.2.5/travel/double/spawn
#
# @executed	at @s
#
# @within	cinemalya:v1.2.5/playback/hold_player with entity @s item.components."minecraft:custom_data" [ at @s ]
#
# @args		pose (unknown)
#
# @input macro		pose : string - the pose of the mannequin
# 
# @description		Called by the playback rather than the launch: a player teleported and launched in the same tick
# 				stands in a chunk where no selector finds the new mannequin yet.
#

tag @s add cinemalya.has_double
$summon mannequin ~ ~ ~ {Tags:["cinemalya.new","cinemalya.pose_$(pose)"],pose:"$(pose)",hide_description:1b,immovable:1b,NoGravity:1b,Invulnerable:1b,Silent:1b}
execute as @a[tag=cinemalya.temp,limit=1] run function cinemalya:v1.2.5/travel/double/dress

