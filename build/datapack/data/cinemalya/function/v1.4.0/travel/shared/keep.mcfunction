
#> cinemalya:v1.4.0/travel/shared/keep
#
# @within	cinemalya:v1.4.0/travel/prepare
#
# @description		Keep a path just normalized and budgeted. Its frames join it once `travel/build` made them.
#

scoreboard players add #shared cinemalya.data 1
scoreboard players operation #path cinemalya.data = #shared cinemalya.data
data modify storage cinemalya:work shared set value {}
data modify storage cinemalya:work shared.key set from storage cinemalya:work key
data modify storage cinemalya:work shared.args set from storage cinemalya:work args
execute store result storage cinemalya:work shared.scores.count int 1 run scoreboard players get #count cinemalya.data
execute store result storage cinemalya:work shared.scores.segments int 1 run scoreboard players get #segments cinemalya.data
execute store result storage cinemalya:work shared.scores.pieces int 1 run scoreboard players get #pieces cinemalya.data
execute store result storage cinemalya:work shared.scores.duration int 1 run scoreboard players get #duration cinemalya.data
execute store result storage cinemalya:work shared.scores.smoothing int 1 run scoreboard players get #smoothing cinemalya.data
execute store result storage cinemalya:work shared.scores.ease_path int 1 run scoreboard players get #ease_path cinemalya.data
execute store result storage cinemalya:work shared.scores.spare int 1 run scoreboard players get #spare cinemalya.data
execute store result storage cinemalya:work shared.scores.last_yaw int 1 run scoreboard players get #last_yaw cinemalya.data
execute store result storage cinemalya:work shared.scores.path int 1 run scoreboard players get #path cinemalya.data

