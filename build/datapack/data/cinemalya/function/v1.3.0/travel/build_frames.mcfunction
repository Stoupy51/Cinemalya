
#> cinemalya:v1.3.0/travel/build_frames
#
# @within	cinemalya:v1.3.0/travel/build
#

scoreboard players set #frame_offset cinemalya.data 0
scoreboard players set #first_at cinemalya.data 1
scoreboard players set #hold_total cinemalya.data 0
scoreboard players set #wp_offset cinemalya.data 0
execute if score #pieces cinemalya.data matches 2.. run return run function cinemalya:v1.3.0/travel/pieces/main
function cinemalya:v1.3.0/travel/control/main
function cinemalya:v1.3.0/travel/sample/main
function cinemalya:v1.3.0/travel/frames/main

