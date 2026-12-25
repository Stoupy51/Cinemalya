
#> cinemalya:v1.2.3/travel/frames/path_ease
#
# @within	cinemalya:v1.2.3/travel/frames/segment_ease
#

# A single segment is both ends at once, so it runs the path's curve whole
execute if score #segments cinemalya.data matches 1 run return run function cinemalya:v1.2.3/travel/frames/pick_ease with storage cinemalya:work args
execute if score #seg cinemalya.data matches 0 unless score #ease_path cinemalya.data matches 2 run function cinemalya:v1.2.3/travel/frames/eases/ease_in_to_cruise
execute if score #seg cinemalya.data = #last_seg cinemalya.data unless score #ease_path cinemalya.data matches 1 run function cinemalya:v1.2.3/travel/frames/eases/ease_out_of_cruise

