
#> cinemalya:v1.4.0/travel/shared/keep_frames
#
# @within	cinemalya:v1.4.0/travel/build
#

data modify storage cinemalya:work shared.frames set from storage cinemalya:work frames
execute store result storage cinemalya:work shared.hold int 1 run scoreboard players get #hold_total cinemalya.data

