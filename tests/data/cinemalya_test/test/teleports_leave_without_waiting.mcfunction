# @template cinemalya_test:room
# @environment cinemalya_test:shared_path
# @timeout 400
await score #cinemalya.loaded load.status matches 1

# Both ends of the path are ready once their markers can be selected
forceload add -8 192 120 208
summon marker 0 200 200 {Tags:["cinemalya_test.near"]}
summon marker 104 200 200 {Tags:["cinemalya_test.far"]}
await entity @e[type=marker,tag=cinemalya_test.near]
await entity @e[type=marker,tag=cinemalya_test.far]
kill @e[type=marker,tag=cinemalya_test.near]
kill @e[type=marker,tag=cinemalya_test.far]

# Two pieces of 4 blocks in two frames of 10 ticks each: the client glides to a frame, but lands on a teleport at once
execute positioned 0 200 200 run function #cinemalya:v1/launch_path {with:{gamemode:"none",tags:["cinemalya_test.soft"],duration:40,smoothing:10,waypoints:[{at:"~ ~ ~"},{at:"~4 ~ ~"},{at:"~100 ~ ~",tp:true},{at:"~104 ~ ~"}]}}
execute positioned 0 200 200 run assert entity @e[type=item_display,tag=cinemalya_test.soft,distance=..0.1]
await delay 2
execute positioned 2 200 200 run assert entity @e[type=item_display,tag=cinemalya_test.soft,distance=..0.5]

execute positioned 100 200 200 run await entity @e[type=item_display,tag=cinemalya_test.soft,distance=..0.5]
await delay 2
execute positioned 102 200 200 run assert entity @e[type=item_display,tag=cinemalya_test.soft,distance=..0.5]

# The camera stays on its last frame while the client glides there
execute positioned 104 200 200 run await entity @e[type=item_display,tag=cinemalya_test.soft,distance=..0.5]
await delay 7
assert entity @e[type=item_display,tag=cinemalya_test.soft]
await not entity @e[type=item_display,tag=cinemalya_test.soft]
forceload remove -8 192 120 208
