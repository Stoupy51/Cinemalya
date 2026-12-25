
#> cinemalya:v1.2.4/load/enumerate
#
# @within	#cinemalya:enumerate
#

# If current major is too low, take this whole version, so an older version's minor and patch do not stay
execute unless score #cinemalya.major load.status matches 1.. run scoreboard players set #cinemalya.patch load.status 4
execute unless score #cinemalya.major load.status matches 1.. run scoreboard players set #cinemalya.minor load.status 2
execute unless score #cinemalya.major load.status matches 1.. run scoreboard players set #cinemalya.major load.status 1

# If current minor is too low, take this minor and its patch (only if major is correct)
execute if score #cinemalya.major load.status matches 1 unless score #cinemalya.minor load.status matches 2.. run scoreboard players set #cinemalya.patch load.status 4
execute if score #cinemalya.major load.status matches 1 unless score #cinemalya.minor load.status matches 2.. run scoreboard players set #cinemalya.minor load.status 2

# If current patch is too low, set it to the current patch (only if major and minor are correct)
execute if score #cinemalya.major load.status matches 1 if score #cinemalya.minor load.status matches 2 unless score #cinemalya.patch load.status matches 4.. run scoreboard players set #cinemalya.patch load.status 4

