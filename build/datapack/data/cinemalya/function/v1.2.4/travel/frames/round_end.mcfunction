
#> cinemalya:v1.2.4/travel/frames/round_end
#
# @within	cinemalya:v1.2.4/travel/frames/next_segment
#
# @description		Stretch the last segment to a whole number of frames, so the last one lands on the destination.
#

scoreboard players add #seg_end cinemalya.data 99
scoreboard players operation #seg_end cinemalya.data /= #100 cinemalya.data
scoreboard players operation #seg_end cinemalya.data *= #100 cinemalya.data
scoreboard players operation #seg_span cinemalya.data = #seg_end cinemalya.data
scoreboard players operation #seg_span cinemalya.data -= #seg_start cinemalya.data

