
#> cinemalya:v1.2.5/travel/build
#
# @within	cinemalya:v1.2.5/travel/start
#			cinemalya:v1.2.5/travel/deferred/turn
#
# @input storage	cinemalya:work args : the arguments, with their waypoints normalized
# @input score		#count, #segments, #pieces, #duration, #smoothing, #ease_path, #spare, #last_yaw cinemalya.data
# @output storage	cinemalya:work frames
#

scoreboard players set #frame_offset cinemalya.data 0
scoreboard players set #first_at cinemalya.data 1
scoreboard players set #hold_total cinemalya.data 0
scoreboard players set #wp_offset cinemalya.data 0
execute if score #pieces cinemalya.data matches 2.. run return run function cinemalya:v1.2.5/travel/pieces/main
function cinemalya:v1.2.5/travel/control/main
function cinemalya:v1.2.5/travel/sample/main
function cinemalya:v1.2.5/travel/frames/main

