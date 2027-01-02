
#> cinemalya:v1.4.0/editor/trail/add
#
# @within	cinemalya:v1.4.0/editor/refresh_next
#
# @description		Store the segment between two keyframes, so drawing never has to pair them up.
#

data modify storage cinemalya:editor segment set value {}
data modify storage cinemalya:editor segment.x set from storage cinemalya:editor previous[0]
data modify storage cinemalya:editor segment.y set from storage cinemalya:editor previous[1]
data modify storage cinemalya:editor segment.z set from storage cinemalya:editor previous[2]
data modify storage cinemalya:editor segment.tx set from storage cinemalya:editor iter[0].pos[0]
data modify storage cinemalya:editor segment.ty set from storage cinemalya:editor iter[0].pos[1]
data modify storage cinemalya:editor segment.tz set from storage cinemalya:editor iter[0].pos[2]
data modify storage cinemalya:editor trail append from storage cinemalya:editor segment

