
#> cinemalya:v1.2.5/load/tick_verification
#
# @within	#minecraft:tick
#

execute if score #cinemalya.major load.status matches 1 if score #cinemalya.minor load.status matches 2 if score #cinemalya.patch load.status matches 5 run function cinemalya:v1.2.5/tick

