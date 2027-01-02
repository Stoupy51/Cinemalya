
#> cinemalya:v1.4.0/travel/build
#
# @within	cinemalya:v1.4.0/travel/start
#			cinemalya:v1.4.0/travel/deferred/turn
#
# @input storage	cinemalya:work args : the arguments, with their waypoints normalized
# @input score		#count, #segments, #pieces, #duration, #smoothing, #ease_path, #spare, #last_yaw, #path cinemalya.data
# @output storage	cinemalya:work frames
# 
# @description		Build the path, unless an earlier launch of the same one did.
#

execute if score #path cinemalya.data = #shared cinemalya.data if data storage cinemalya:work shared.frames run return run function cinemalya:v1.4.0/travel/shared/load_frames
function cinemalya:v1.4.0/travel/build_frames
execute if score #path cinemalya.data = #shared cinemalya.data run function cinemalya:v1.4.0/travel/shared/keep_frames

