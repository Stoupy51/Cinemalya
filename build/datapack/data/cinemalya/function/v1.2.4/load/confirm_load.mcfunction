
#> cinemalya:v1.2.4/load/confirm_load
#
# @within	cinemalya:v1.2.4/load/valid_dependencies
#

# Confirm load
tellraw @a[tag=convention.debug] {"text":"[Loaded Cinemalya v1.2.4]","color":"green"}
scoreboard players set #cinemalya.loaded load.status 1

# Objectives initialization
scoreboard objectives add cinemalya.data dummy
scoreboard objectives add cinemalya.id dummy
scoreboard objectives add cinemalya.delay dummy
scoreboard objectives add cinemalya.frame dummy
scoreboard objectives add cinemalya.smoothing dummy
scoreboard objectives add cinemalya.ground dummy
scoreboard objectives add cinemalya.popped dummy
scoreboard objectives add cinemalya.cut dummy
scoreboard objectives add cinemalya.event dummy
scoreboard objectives add cinemalya.click minecraft.used:minecraft.carrot_on_a_stick
scoreboard objectives add cinemalya.drop minecraft.dropped:minecraft.carrot_on_a_stick

# A /reload keeps the entities and their sampled paths, so only the live counters have to be rebuilt
execute store result score #entities cinemalya.data if entity @e[tag=cinemalya.cinematic]
execute store result score #lines cinemalya.data if entity @e[tag=cinemalya.intro.display]
execute unless score #next_id cinemalya.id matches 0.. run scoreboard players set #next_id cinemalya.id 0

