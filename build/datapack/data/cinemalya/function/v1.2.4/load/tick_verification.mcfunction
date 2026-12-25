
#> cinemalya:v1.2.4/load/tick_verification
#
# @within	#minecraft:tick
#

execute if score #cinemalya.major load.status matches 1 if score #cinemalya.minor load.status matches 2 if score #cinemalya.patch load.status matches 4 run function cinemalya:v1.2.4/tick

