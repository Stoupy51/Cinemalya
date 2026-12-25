
#> cinemalya:v1.2.3/travel/sample/straight
#
# @within	cinemalya:v1.2.3/travel/sample/main
#
# @description		Without room for a curve, the waypoints are the samples: the camera flies straight from one to the next.
#

data modify storage cinemalya:work samples set value []
data modify storage cinemalya:work samples append from storage cinemalya:work args.waypoints[].pos
data modify storage cinemalya:work rot_samples set value []
data modify storage cinemalya:work rot_samples append from storage cinemalya:work args.waypoints[].rot
scoreboard players set #sample_step cinemalya.data 1000
function cinemalya:v1.2.3/travel/sample/measure

