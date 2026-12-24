
#> cinemalya:v1.2.2/travel/sample/main
#
# @within	cinemalya:v1.2.2/travel/pieces/build
#			cinemalya:v1.2.2/travel/start
#
# @output storage	cinemalya:work samples, cinemalya:work rot_samples
# @output score		#last cinemalya.data
# 
# @description		Sample the curve into a polyline about as fine as the frames. Frames are interpolated
# 				between samples, so a denser one would only cost more commands.
#

## One sample per frame, or fewer when the frames and waypoints leave less of the launch budget
scoreboard players operation #frames cinemalya.data = #duration cinemalya.data
scoreboard players operation #frames cinemalya.data /= #smoothing cinemalya.data
scoreboard players operation #samples cinemalya.data = #launch_budget cinemalya.data
scoreboard players operation #n cinemalya.data = #frames cinemalya.data
scoreboard players operation #n cinemalya.data *= #48 cinemalya.data
scoreboard players operation #samples cinemalya.data -= #n cinemalya.data
scoreboard players operation #n cinemalya.data = #count cinemalya.data
scoreboard players operation #n cinemalya.data *= #200 cinemalya.data
scoreboard players operation #samples cinemalya.data -= #n cinemalya.data
scoreboard players operation #samples cinemalya.data /= #165 cinemalya.data
execute if score #samples cinemalya.data > #frames cinemalya.data run scoreboard players operation #samples cinemalya.data = #frames cinemalya.data
execute if score #samples cinemalya.data matches ..32 run scoreboard players set #samples cinemalya.data 32
execute if score #samples cinemalya.data matches 400.. run scoreboard players set #samples cinemalya.data 400
# Bookshelf gives one sample per segment at the least, and next_bound finds the waypoints from the step asked for.
execute if score #samples cinemalya.data < #segments cinemalya.data run scoreboard players operation #samples cinemalya.data = #segments cinemalya.data

## Sampling step, in millionths, spread over the whole curve
# The floor is what keeps the sampler terminating: Bookshelf reads the step back as an int, so a smaller
# one arrives as zero, never advances, and recurses on the same point until the watchdog kills the server.
scoreboard players operation #step cinemalya.data = #segments cinemalya.data
scoreboard players operation #step cinemalya.data *= #1000000 cinemalya.data
scoreboard players operation #step cinemalya.data /= #samples cinemalya.data
execute if score #step cinemalya.data matches ..1000 run scoreboard players set #step cinemalya.data 1000
execute store result storage cinemalya:work control.step double 0.000001 run scoreboard players get #step cinemalya.data
execute store result score #sample_step cinemalya.data run data get storage cinemalya:work control.step 1000
data modify storage cinemalya:work rot_control.step set from storage cinemalya:work control.step

execute if score #curve cinemalya.data matches 0 run function cinemalya:v1.2.2/travel/sample/bezier
execute if score #curve cinemalya.data matches 1 run function cinemalya:v1.2.2/travel/sample/catmull_rom

## Land exactly on the destination, whatever the sampler's own last step happened to be
data modify storage cinemalya:work samples append from storage cinemalya:work args.waypoints[-1].pos
data modify storage cinemalya:work rot_samples append from storage cinemalya:work args.waypoints[-1].rot

## Trust the sampler's output length rather than the requested step
execute store result score #last cinemalya.data run data get storage cinemalya:work samples
scoreboard players remove #last cinemalya.data 1
execute if score #last cinemalya.data matches ..0 run scoreboard players set #last cinemalya.data 0
function cinemalya:v1.2.2/travel/sample/measure

