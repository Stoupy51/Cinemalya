
#> cinemalya:v1.4.0/travel/deferred/load
#
# @executed	at @s
#
# @within	cinemalya:v1.4.0/travel/deferred/turn with storage cinemalya:work sel
#
# @args		i (unknown)
#

$data modify storage cinemalya:work args set from storage cinemalya:work paths.i$(i).deferred.args
$execute store result score #count cinemalya.data run data get storage cinemalya:work paths.i$(i).deferred.count
$execute store result score #segments cinemalya.data run data get storage cinemalya:work paths.i$(i).deferred.segments
$execute store result score #pieces cinemalya.data run data get storage cinemalya:work paths.i$(i).deferred.pieces
$execute store result score #duration cinemalya.data run data get storage cinemalya:work paths.i$(i).deferred.duration
$execute store result score #smoothing cinemalya.data run data get storage cinemalya:work paths.i$(i).deferred.smoothing
$execute store result score #ease_path cinemalya.data run data get storage cinemalya:work paths.i$(i).deferred.ease_path
$execute store result score #spare cinemalya.data run data get storage cinemalya:work paths.i$(i).deferred.spare
$execute store result score #last_yaw cinemalya.data run data get storage cinemalya:work paths.i$(i).deferred.last_yaw
$execute store result score #path cinemalya.data run data get storage cinemalya:work paths.i$(i).deferred.path

