
#> cinemalya:v1.2.2/travel/sample/pass_waypoint
#
# @within	cinemalya:v1.2.2/travel/sample/measure_step
#
# @description		Waypoint #k lies on the interval ending at this sample: find the arc length there, between the two samples.
#

scoreboard players operation #past cinemalya.data = #sample_at cinemalya.data
scoreboard players operation #past cinemalya.data -= #waypoint_at cinemalya.data
execute store result score #at cinemalya.data run data get storage cinemalya:work lengths[-2]
scoreboard players operation #at cinemalya.data -= #length cinemalya.data
scoreboard players operation #at cinemalya.data *= #past cinemalya.data
scoreboard players operation #at cinemalya.data /= #sample_step cinemalya.data
scoreboard players operation #at cinemalya.data += #length cinemalya.data
function cinemalya:v1.2.2/travel/sample/bound

scoreboard players add #waypoint_at cinemalya.data 1000
scoreboard players add #k cinemalya.data 1

