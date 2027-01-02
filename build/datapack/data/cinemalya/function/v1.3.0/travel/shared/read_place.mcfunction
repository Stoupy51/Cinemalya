
#> cinemalya:v1.3.0/travel/shared/read_place
#
# @within	cinemalya:v1.3.0/travel/shared/find
#

function cinemalya:v1.3.0/travel/waypoints/look_ahead
execute summon marker run function cinemalya:v1.3.0/travel/waypoints/read_here
data modify storage cinemalya:work key.place set from storage cinemalya:work wp

