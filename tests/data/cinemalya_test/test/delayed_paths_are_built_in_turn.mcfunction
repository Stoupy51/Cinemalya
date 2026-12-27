
# @template cinemalya_test:room
# @environment cinemalya_test:delayed_paths
# @dummy ~ ~ ~
# @timeout 200
await score #cinemalya.loaded load.status matches 1

forceload add -8 -8 24 8
await delay 5

# Two ticks to build one path each: the third camera has no turn left, so it builds its own at launch
scoreboard players set #fired cinemalya.data 0
execute summon marker run tag @s add cinemalya_test.source
execute summon marker run tag @s add cinemalya_test.source
execute summon marker run tag @s add cinemalya_test.source
execute as @e[type=marker,tag=cinemalya_test.source] positioned 0 200 0 run function #cinemalya:v1/launch_path {with:{gamemode:"none",delay:2,duration:20,waypoints:[{pos:[0.0,200.0,0.0]},{pos:[4.0,200.0,0.0],function:"cinemalya_test:count_waypoint"}]}}
kill @e[type=marker,tag=cinemalya_test.source]
execute store result score #waiting cinemalya.data if entity @e[type=item_display,tag=cinemalya.waiting]
assert score #waiting cinemalya.data matches 2

# Each one still flies its whole path
await not entity @e[type=item_display,tag=cinemalya.waiting]
assert entity @e[type=item_display,tag=cinemalya.cinematic]
await not entity @e[type=item_display,tag=cinemalya.cinematic]
assert score #fired cinemalya.data matches 3
forceload remove -8 -8 24 8

