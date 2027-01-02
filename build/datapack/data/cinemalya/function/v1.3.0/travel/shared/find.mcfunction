
#> cinemalya:v1.3.0/travel/shared/find
#
# @executed	as & at the player,or anywhere at all for a detached camera
#
# @within	cinemalya:v1.3.0/travel/start
#
# @input storage	cinemalya:work args : the arguments, before their waypoints are normalized
# @output storage	cinemalya:work key : everything the path depends on
# @output score		#new cinemalya.data : 0 when the last path built is the same one
#

data modify storage cinemalya:work key set value {}
data modify storage cinemalya:work key.args set from storage cinemalya:work args

# A first waypoint without a rotation takes the one of the player, and `at` is read from where the command runs
execute unless data storage cinemalya:work args.waypoints[0].rot unless data storage cinemalya:work args.waypoints[0].args[4] run data modify storage cinemalya:work key.facing set from entity @s Rotation
execute if data storage cinemalya:work args.waypoints[].at run function cinemalya:v1.3.0/travel/shared/read_place

# Writing a value over the same one is a failure
data modify storage cinemalya:work compared set value {}
data modify storage cinemalya:work compared set from storage cinemalya:work shared.key
execute store success score #new cinemalya.data run data modify storage cinemalya:work compared set from storage cinemalya:work key

