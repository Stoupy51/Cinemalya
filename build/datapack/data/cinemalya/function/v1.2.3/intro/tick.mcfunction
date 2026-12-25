
#> cinemalya:v1.2.3/intro/tick
#
# @executed	at @s
#
# @within	cinemalya:v1.2.3/tick [ at @s ]
#
# @description		Play the life of one line: grow in, sound, shrink away, then go once the interpolation has finished playing.
#

# Read here, since no selector finds a line on the tick it is summoned in a chunk still loading
execute unless score @s cinemalya.frame matches 1.. store result score @s cinemalya.delay run data get entity @s data.cinemalya.display_time
scoreboard players add @s cinemalya.frame 1
scoreboard players remove @s cinemalya.delay 1

# The subtitle trails the title
execute if score @s cinemalya.frame matches 30 if entity @s[tag=cinemalya.intro.title] run data merge entity @s {interpolation_duration:12,start_interpolation:0,transformation:{scale:[1.0f,1.0f,1.0f],translation:[0.0f,0.0f,0.0f]}}
execute if score @s cinemalya.frame matches 30 if entity @s[tag=cinemalya.intro.subtitle] run data merge entity @s {interpolation_duration:6,start_interpolation:20,transformation:{scale:[1.0f,1.0f,1.0f]}}
execute if score @s cinemalya.frame matches 40 if entity @s[tag=cinemalya.intro.title] run function cinemalya:v1.2.3/intro/play with entity @s data.cinemalya

execute if score @s cinemalya.delay matches 0 run data merge entity @s {text_opacity:-127b,interpolation_duration:12,start_interpolation:0,transformation:{scale:[0.69f,0.0f,1.0f]}}
execute if score @s cinemalya.delay matches ..-15 run function cinemalya:v1.2.3/intro/remove_line

