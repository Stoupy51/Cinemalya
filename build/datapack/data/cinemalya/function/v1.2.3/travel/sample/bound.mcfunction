
#> cinemalya:v1.2.3/travel/sample/bound
#
# @within	cinemalya:v1.2.3/travel/sample/measure
#			cinemalya:v1.2.3/travel/sample/pass_waypoint
#
# @input score		#k, #at cinemalya.data : a waypoint and the arc length there
#

execute store result storage cinemalya:work sel.i int 1 run scoreboard players get #k cinemalya.data
function cinemalya:v1.2.3/travel/sample/count_shared with storage cinemalya:work sel
data modify storage cinemalya:work bounds append value 0
execute store result storage cinemalya:work bounds[-1] int 1 run scoreboard players get #at cinemalya.data
scoreboard players operation #bound_length cinemalya.data = #at cinemalya.data

