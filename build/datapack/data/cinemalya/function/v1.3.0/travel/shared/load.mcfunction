
#> cinemalya:v1.3.0/travel/shared/load
#
# @within	cinemalya:v1.3.0/travel/start
#
# @description		Take the arguments and the scores of the path kept, in place of working them out again.
#

data modify storage cinemalya:work args set from storage cinemalya:work shared.args
execute store result score #count cinemalya.data run data get storage cinemalya:work shared.scores.count
execute store result score #segments cinemalya.data run data get storage cinemalya:work shared.scores.segments
execute store result score #pieces cinemalya.data run data get storage cinemalya:work shared.scores.pieces
execute store result score #duration cinemalya.data run data get storage cinemalya:work shared.scores.duration
execute store result score #smoothing cinemalya.data run data get storage cinemalya:work shared.scores.smoothing
execute store result score #ease_path cinemalya.data run data get storage cinemalya:work shared.scores.ease_path
execute store result score #spare cinemalya.data run data get storage cinemalya:work shared.scores.spare
execute store result score #last_yaw cinemalya.data run data get storage cinemalya:work shared.scores.last_yaw
execute store result score #path cinemalya.data run data get storage cinemalya:work shared.scores.path

