
#> cinemalya:v1.2.5/tick
#
# @within	cinemalya:v1.2.5/load/tick_verification
#

# Cinematic playback (the score gates keep the selectors out of the tick when nothing is playing)
scoreboard players set #queued cinemalya.data 0
execute if score #entities cinemalya.data matches 1.. as @e[type=item_display,tag=cinemalya.cinematic] at @s run function cinemalya:v1.2.5/playback/tick
execute if score #lines cinemalya.data matches 1.. as @e[type=text_display,tag=cinemalya.intro.display] at @s run function cinemalya:v1.2.5/intro/tick
execute if score #editors cinemalya.data matches 1.. run function cinemalya:v1.2.5/editor/tick

