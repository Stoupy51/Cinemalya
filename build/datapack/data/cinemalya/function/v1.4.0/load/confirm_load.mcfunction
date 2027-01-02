
#> cinemalya:v1.4.0/load/confirm_load
#
# @within	cinemalya:v1.4.0/load/valid_dependencies
#

# Confirm load
tellraw @a[tag=convention.debug] {"text":"[Loaded Cinemalya v1.4.0]","color":"green"}
scoreboard players set #cinemalya.loaded load.status 1

# Objectives initialization
scoreboard objectives add cinemalya.data dummy
scoreboard objectives add cinemalya.id dummy
scoreboard objectives add cinemalya.age dummy
scoreboard objectives add cinemalya.delay dummy
scoreboard objectives add cinemalya.frame dummy
scoreboard objectives add cinemalya.smoothing dummy
scoreboard objectives add cinemalya.ground dummy
scoreboard objectives add cinemalya.popped dummy
scoreboard objectives add cinemalya.cut dummy
scoreboard objectives add cinemalya.event dummy
scoreboard objectives add cinemalya.body_height dummy
scoreboard objectives add cinemalya.click minecraft.used:minecraft.carrot_on_a_stick
scoreboard objectives add cinemalya.drop minecraft.dropped:minecraft.carrot_on_a_stick
scoreboard objectives add cinemalya.selected dummy

# Raise the live counters to what is loaded, never lower them: a camera in an unloaded chunk is not seen here, and still counts down when it ends
execute store result score #loaded cinemalya.data if entity @e[tag=cinemalya.cinematic]
scoreboard players operation #entities cinemalya.data > #loaded cinemalya.data
execute store result score #loaded cinemalya.data if entity @e[tag=cinemalya.intro.display]
scoreboard players operation #lines cinemalya.data > #loaded cinemalya.data
execute unless score #next_id cinemalya.id matches 0.. run scoreboard players set #next_id cinemalya.id 0

# Another version may build the last path otherwise
data remove storage cinemalya:work shared

