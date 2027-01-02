
#> cinemalya:v1.3.0/travel/deferred/store
#
# @executed	as the cinematic entity
#
# @within	cinemalya:v1.3.0/travel/spawn with storage cinemalya:work sel
#
# @args		i (unknown)
#
# @input macro		i : int - the cinematic id
# 
# @description		Put aside everything `travel/build` reads.
#

tag @s add cinemalya.waiting
scoreboard players add #queued cinemalya.data 1
$data modify storage cinemalya:work paths.i$(i) set value {deferred:{}}
$data modify storage cinemalya:work paths.i$(i).deferred.args set from storage cinemalya:work args
$execute store result storage cinemalya:work paths.i$(i).deferred.count int 1 run scoreboard players get #count cinemalya.data
$execute store result storage cinemalya:work paths.i$(i).deferred.segments int 1 run scoreboard players get #segments cinemalya.data
$execute store result storage cinemalya:work paths.i$(i).deferred.pieces int 1 run scoreboard players get #pieces cinemalya.data
$execute store result storage cinemalya:work paths.i$(i).deferred.duration int 1 run scoreboard players get #duration cinemalya.data
$execute store result storage cinemalya:work paths.i$(i).deferred.smoothing int 1 run scoreboard players get #smoothing cinemalya.data
$execute store result storage cinemalya:work paths.i$(i).deferred.ease_path int 1 run scoreboard players get #ease_path cinemalya.data
$execute store result storage cinemalya:work paths.i$(i).deferred.spare int 1 run scoreboard players get #spare cinemalya.data
$execute store result storage cinemalya:work paths.i$(i).deferred.last_yaw int 1 run scoreboard players get #last_yaw cinemalya.data
$execute store result storage cinemalya:work paths.i$(i).deferred.path int 1 run scoreboard players get #path cinemalya.data

