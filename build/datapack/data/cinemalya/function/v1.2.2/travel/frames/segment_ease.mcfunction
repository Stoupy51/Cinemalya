
#> cinemalya:v1.2.2/travel/frames/segment_ease
#
# @within	cinemalya:v1.2.2/travel/frames/next_segment with storage cinemalya:work sel
#
# @args		i (unknown)
#
# @input macro		i : int - the waypoint this segment arrives at
# @input score		#ease_path cinemalya.data : the easing asked for by the whole path
# @output score		#ease cinemalya.data : whether this one segment is eased, by the curve #ease_1, #ease_2 and #ease_3
# 
# @description		Easing bends progress from 0 to 1, so running the path's curve inside every segment
# 				would bring the camera to a near stop on each intermediate waypoint. The path's
# 				curve therefore lands on its ends only: it accelerates away from the first
# 				waypoint, cruises through the middle ones, and settles onto the last.
# 				A waypoint carrying its own `ease` overrides that for the segment arriving at it.
#

scoreboard players set #ease cinemalya.data 0
execute unless score #ease_path cinemalya.data matches 0 run function cinemalya:v1.2.2/travel/frames/path_ease
$execute if data storage cinemalya:work args.waypoints[$(i)].ease run function cinemalya:v1.2.2/travel/frames/pick_ease with storage cinemalya:work args.waypoints[$(i)]

