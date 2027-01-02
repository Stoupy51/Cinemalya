# @template cinemalya_test:room
# @environment cinemalya_test:shared_path
# @timeout 200
await score #cinemalya.loaded load.status matches 1

# One launch of 600 frames nearly fills the 65536 commands Minecraft runs in one go, and here are 20 of the same one
forceload add -8 -8 120 8
await delay 5
execute summon marker run function cinemalya_test:crowd
execute as @e[type=marker,tag=cinemalya_test.crowd] positioned 0 200 0 run function #cinemalya:v1/launch_path {with:{gamemode:"none",tags:["cinemalya_test.same"],ease:"ease_in_out",duration:600,waypoints:[{at:"~ ~ ~",rot:[0,0]},{at:"~20 ~5 ~4",rot:[40,10]},{at:"~40 ~ ~",rot:[90,0]},{at:"~60 ~5 ~4",rot:[20,10]}]}}
kill @e[type=marker,tag=cinemalya_test.crowd]
execute store result score #cameras cinemalya.data if entity @e[type=item_display,tag=cinemalya_test.same]
assert score #cameras cinemalya.data matches 20

# Run from somewhere else, the same command is another path
await delay 1
execute positioned 0 210 0 run function #cinemalya:v1/launch_path {with:{gamemode:"none",tags:["cinemalya_test.same"],ease:"ease_in_out",duration:600,waypoints:[{at:"~ ~ ~",rot:[0,0]},{at:"~20 ~5 ~4",rot:[40,10]},{at:"~40 ~ ~",rot:[90,0]},{at:"~60 ~5 ~4",rot:[20,10]}]}}
execute store result score #y cinemalya.data run data get storage cinemalya:work frames.points[-1][1]
assert score #y cinemalya.data matches 215

kill @e[type=item_display,tag=cinemalya_test.same]
forceload remove -8 -8 120 8
