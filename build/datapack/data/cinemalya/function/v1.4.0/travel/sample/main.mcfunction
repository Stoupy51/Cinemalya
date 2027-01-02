
#> cinemalya:v1.4.0/travel/sample/main
#
# @within	cinemalya:v1.4.0/travel/pieces/build
#			cinemalya:v1.4.0/travel/build_frames
#
# @input score		#spare cinemalya.data : the samples this piece may take on top of one per segment
# @output storage	cinemalya:work samples, cinemalya:work rot_samples
# @output score		#sample_step cinemalya.data : the distance between two samples, in thousandths of a segment
# 
# @description		Sample the curve into a polyline about as fine as the frames. Frames are interpolated
# 				between samples, so a denser one would only cost more commands.
#

execute if score #spare cinemalya.data matches ..-1 run return run function cinemalya:v1.4.0/travel/sample/straight

## One sample per frame, 32 at least for the curve of a short travel, or fewer when the launch has less to spend on this piece
scoreboard players operation #samples cinemalya.data = #duration cinemalya.data
scoreboard players operation #samples cinemalya.data /= #smoothing cinemalya.data
execute if score #samples cinemalya.data matches ..32 run scoreboard players set #samples cinemalya.data 32
execute if score #samples cinemalya.data matches 400.. run scoreboard players set #samples cinemalya.data 400
scoreboard players operation #n cinemalya.data = #segments cinemalya.data
scoreboard players operation #n cinemalya.data += #spare cinemalya.data
scoreboard players operation #samples cinemalya.data < #n cinemalya.data

## Sampling step in thousandths of a segment, the unit Bookshelf reads it back in
# Rounded up, so it never comes out as zero, on which the sampler would recurse until the watchdog kills the server.
# Bookshelf gives one sample per segment at the least, so a longer step would only put the waypoints in the wrong place.
scoreboard players operation #sample_step cinemalya.data = #segments cinemalya.data
scoreboard players operation #sample_step cinemalya.data *= #1000 cinemalya.data
scoreboard players operation #sample_step cinemalya.data += #samples cinemalya.data
scoreboard players remove #sample_step cinemalya.data 1
scoreboard players operation #sample_step cinemalya.data /= #samples cinemalya.data
execute if score #sample_step cinemalya.data matches 1001.. run scoreboard players set #sample_step cinemalya.data 1000
execute store result storage cinemalya:work control.step double 0.001 run scoreboard players get #sample_step cinemalya.data
data modify storage cinemalya:work rot_control.step set from storage cinemalya:work control.step

execute if score #curve cinemalya.data matches 0 run function cinemalya:v1.4.0/travel/sample/bezier
execute if score #curve cinemalya.data matches 1 run function cinemalya:v1.4.0/travel/sample/catmull_rom

## Land exactly on the destination, whatever the sampler's own last step happened to be
data modify storage cinemalya:work samples append from storage cinemalya:work args.waypoints[-1].pos
data modify storage cinemalya:work rot_samples append from storage cinemalya:work args.waypoints[-1].rot
function cinemalya:v1.4.0/travel/sample/measure

