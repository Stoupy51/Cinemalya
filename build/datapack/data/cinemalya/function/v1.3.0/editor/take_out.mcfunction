
#> cinemalya:v1.3.0/editor/take_out
#
# @within	cinemalya:v1.3.0/editor/remove with storage cinemalya:editor target
#
# @args		id (unknown)
#

$kill @e[type=text_display,tag=cinemalya.keyframe,scores={cinemalya.data=$(id)}]
$data remove storage cinemalya:editor keyframes[{id:$(id)}]
$scoreboard players reset @a[scores={cinemalya.selected=$(id)}] cinemalya.selected
execute store result score #keyframes cinemalya.data run data get storage cinemalya:editor keyframes

# The keyframe that is first now has none to teleport from
data remove storage cinemalya:editor keyframes[0].tp

