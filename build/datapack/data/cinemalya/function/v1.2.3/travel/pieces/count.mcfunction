
#> cinemalya:v1.2.3/travel/pieces/count
#
# @within	cinemalya:v1.2.3/travel/start
#
# @input storage	cinemalya:work args.waypoints : the caller's list, some waypoints carrying `tp:true`
# @output score		#pieces cinemalya.data : how many pieces the path is cut into
#

# A teleport to the first waypoint cuts nothing
data modify storage cinemalya:work scan set from storage cinemalya:work args.waypoints
data remove storage cinemalya:work scan[0]
execute store result score #pieces cinemalya.data run execute if data storage cinemalya:work scan[].tp
scoreboard players add #pieces cinemalya.data 1

