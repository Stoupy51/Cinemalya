# @template cinemalya_test:room
# @environment cinemalya_test:editor_selection
# @dummy ~ ~ ~
# @timeout 200
await score #cinemalya.loaded load.status matches 1

function #cinemalya:v1/editor/start
tp @s ~1.5 ~ ~1.5 0 0
dummy @s use
await score #keyframes cinemalya.data matches 1
tp @s ~2.5 ~ ~1.5 10 0
dummy @s use
await score #keyframes cinemalya.data matches 2
tp @s ~3.5 ~ ~1.5 20 0
dummy @s use
await score #keyframes cinemalya.data matches 3

# The swap makes the selected keyframe a teleport, and leaves the last one alone
execute store result score @s cinemalya.selected run data get storage cinemalya:editor keyframes[1].id
dummy @s swap
await data storage cinemalya:editor keyframes[1].tp
assert not data storage cinemalya:editor keyframes[2].tp

# The use brings it here, as a teleport still, and unselects it: the next use places a keyframe
tp @s ~2.5 ~ ~3.5 90 30
dummy @s use
await data storage cinemalya:editor keyframes[{rot:[90.0f,30.0f]}]
assert data storage cinemalya:editor keyframes[1].tp
assert score #keyframes cinemalya.data matches 3
execute positioned ~2.5 ~1.62 ~3.5 run assert entity @e[type=text_display,tag=cinemalya.keyframe,distance=..0.01]
execute positioned ~2.5 ~1.62 ~1.5 run assert not entity @e[type=text_display,tag=cinemalya.keyframe,distance=..0.5]
dummy @s use
await score #keyframes cinemalya.data matches 4

function #cinemalya:v1/editor/stop
