
#> cinemalya:v1.3.0/travel/pieces/main
#
# @within	cinemalya:v1.3.0/travel/build_frames
#
# @input storage	cinemalya:work args.waypoints : the normalized list, some waypoints carrying `tp:true`
# @input score		#pieces cinemalya.data
# @output storage	cinemalya:work frames : the frames of every piece one after the other, plus `cuts`
# 
# @description		A waypoint carrying `tp:true` is reached by teleport: nothing is flown from the one before it.
# 				Each piece in between runs the usual pipeline on its own, so the spline never bends across a cut.
# 				The duration is shared between the pieces in proportion to the segments each one flies.
#

data modify storage cinemalya:work rest set from storage cinemalya:work args.waypoints
data modify storage cinemalya:work acc set value {points:[],rotations:[],events:[],cuts:[]}

scoreboard players set #wp_offset cinemalya.data 0
scoreboard players set #hold_total cinemalya.data 0
scoreboard players operation #total_duration cinemalya.data = #duration cinemalya.data
scoreboard players operation #total_segments cinemalya.data = #count cinemalya.data
scoreboard players operation #total_segments cinemalya.data -= #pieces cinemalya.data
execute if score #total_segments cinemalya.data matches ..0 run scoreboard players set #total_segments cinemalya.data 1

# The pieces take the place of the whole list one by one, and the camera starts on its first waypoint
data modify storage cinemalya:work whole set from storage cinemalya:work args.waypoints
function cinemalya:v1.3.0/travel/pieces/next
data modify storage cinemalya:work args.waypoints set from storage cinemalya:work whole
data modify storage cinemalya:work frames set from storage cinemalya:work acc

