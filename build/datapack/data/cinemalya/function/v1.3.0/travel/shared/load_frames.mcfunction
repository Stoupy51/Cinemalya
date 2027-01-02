
#> cinemalya:v1.3.0/travel/shared/load_frames
#
# @within	cinemalya:v1.3.0/travel/build
#

data modify storage cinemalya:work frames set from storage cinemalya:work shared.frames
execute store result score #hold_total cinemalya.data run data get storage cinemalya:work shared.hold

