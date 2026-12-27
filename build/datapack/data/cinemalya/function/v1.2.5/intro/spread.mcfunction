
#> cinemalya:v1.2.5/intro/spread
#
# @executed	positioned & rotated at the establishing shot
#
# @within	cinemalya:v1.2.5/intro/start with storage cinemalya:work intro
#
# @args		selector (unknown)
#
# @input macro		selector : string - which players the intro plays for
# 
# @description		Macro arguments are resolved when a function is instantiated, all at once, so a
# 				function taking `with` cannot also read a key out of it. This second hop reads the
# 				defaulted arguments back out of storage, where `selector` now sits at the top level.
#

## Voice groups, for more players than one group holds: they are launched in a random order, so that each intro mixes them again
execute store result score #group_size cinemalya.data run data get storage cinemalya:work intro.voice_groups_of
execute store result score #groups_from cinemalya.data run data get storage cinemalya:work intro.voice_groups_from
$execute store result score #players cinemalya.data if entity $(selector)
scoreboard players set #groups cinemalya.data 0
execute if score #group_size cinemalya.data matches 1.. if score #players cinemalya.data > #group_size cinemalya.data if score #players cinemalya.data >= #groups_from cinemalya.data run function cinemalya:v1.2.5/intro/count_groups
$execute if score #groups cinemalya.data matches 1.. run tag $(selector) add cinemalya.intro.grouped
execute as @a[tag=cinemalya.intro.grouped,sort=random] at @s run function cinemalya:v1.2.5/intro/one_player with storage cinemalya:work intro

$execute if score #groups cinemalya.data matches 0 as $(selector) at @s run function cinemalya:v1.2.5/intro/one_player with storage cinemalya:work intro

