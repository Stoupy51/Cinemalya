
#> cinemalya:v1.4.0/travel/budget
#
# @within	cinemalya:v1.4.0/travel/prepare
#
# @input score		#count, #pieces, #duration, #timed_count, #timed_ticks, #ease_path cinemalya.data
# @output score		#smoothing cinemalya.data : raised until the travel stays under 600 frames
# @output score		#spare cinemalya.data : the samples each piece may take on top of one per segment, negative without room for a curve
# 
# @description		Share the commands of the launch: the waypoints and the frames come first, the curve gets the rest.
#

## Ticks the travel lasts: the segments without a duration of their own share the total, the others add theirs
scoreboard players operation #flown cinemalya.data = #count cinemalya.data
scoreboard players operation #flown cinemalya.data -= #pieces cinemalya.data
scoreboard players operation #ticks cinemalya.data = #flown cinemalya.data
scoreboard players operation #ticks cinemalya.data -= #timed_count cinemalya.data
scoreboard players operation #ticks cinemalya.data *= #duration cinemalya.data
scoreboard players operation #ticks cinemalya.data /= #flown cinemalya.data
scoreboard players operation #ticks cinemalya.data += #timed_ticks cinemalya.data

## A long travel buys its length with softer steps rather than with a frame list nothing can hold
scoreboard players operation #n cinemalya.data = #ticks cinemalya.data
scoreboard players add #n cinemalya.data 599
scoreboard players operation #n cinemalya.data /= #600 cinemalya.data
scoreboard players operation #smoothing cinemalya.data > #n cinemalya.data

## Samples the commands left can pay for
scoreboard players set #spare cinemalya.data 60000
scoreboard players operation #n cinemalya.data = #count cinemalya.data
scoreboard players operation #n cinemalya.data *= #426 cinemalya.data
scoreboard players operation #spare cinemalya.data -= #n cinemalya.data
scoreboard players set #frame_cost cinemalya.data 47
execute unless score #ease_path cinemalya.data matches 0 run scoreboard players set #frame_cost cinemalya.data 56
execute if data storage cinemalya:work args.waypoints[].ease run scoreboard players set #frame_cost cinemalya.data 56
scoreboard players operation #n cinemalya.data = #ticks cinemalya.data
scoreboard players operation #n cinemalya.data /= #smoothing cinemalya.data
scoreboard players operation #n cinemalya.data *= #frame_cost cinemalya.data
scoreboard players operation #spare cinemalya.data -= #n cinemalya.data
scoreboard players operation #spare cinemalya.data /= #165 cinemalya.data
scoreboard players operation #spare cinemalya.data /= #pieces cinemalya.data

