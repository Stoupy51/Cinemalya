# @template cinemalya_test:room
# @environment cinemalya_test:editor_keyframes
# @timeout 200
await score #cinemalya.loaded load.status matches 1

# 100 blocks in 100 frames: a quarter of the way at half time with ease_in, three quarters with ease_out
forceload add -8 -8 128 8
execute positioned 0 200 0 run function #cinemalya:v1/launch_path {with:{gamemode:"none",ease:"ease_in",duration:100,waypoints:[{pos:[0.0,200.0,0.0]},{pos:[100.0,200.0,0.0]}]}}
execute store result score #x cinemalya.data run data get storage cinemalya:work frames.points[49][0] 100
assert score #x cinemalya.data matches 2470..2530
execute positioned 0 200 0 run function #cinemalya:v1/launch_path {with:{gamemode:"none",ease:"ease_out",duration:100,waypoints:[{pos:[0.0,200.0,0.0]},{pos:[100.0,200.0,0.0]}]}}
execute store result score #x cinemalya.data run data get storage cinemalya:work frames.points[49][0] 100
assert score #x cinemalya.data matches 7470..7530

# ease_in_out, here on the waypoint, is at 5/32 of the way at a quarter of the time, and at 27/32 at three quarters
execute positioned 0 200 0 run function #cinemalya:v1/launch_path {with:{gamemode:"none",duration:100,waypoints:[{pos:[0.0,200.0,0.0]},{pos:[100.0,200.0,0.0],ease:"ease_in_out"}]}}
execute store result score #x cinemalya.data run data get storage cinemalya:work frames.points[24][0] 100
assert score #x cinemalya.data matches 1532..1592
execute store result score #x cinemalya.data run data get storage cinemalya:work frames.points[74][0] 100
assert score #x cinemalya.data matches 8408..8468

# On a path of three equal segments it shapes the two ends: 3/8 then 5/8 of a segment at half time, and one speed in the middle
execute positioned 0 200 0 run function #cinemalya:v1/launch_path {with:{gamemode:"none",ease:"ease_in_out",duration:90,waypoints:[{pos:[0.0,200.0,0.0]},{pos:[30.0,200.0,0.0]},{pos:[60.0,200.0,0.0]},{pos:[90.0,200.0,0.0]}]}}
execute store result score #x cinemalya.data run data get storage cinemalya:work frames.points[14][0] 100
assert score #x cinemalya.data matches 1095..1155
execute store result score #x cinemalya.data run data get storage cinemalya:work frames.points[44][0] 100
assert score #x cinemalya.data matches 4470..4530
execute store result score #x cinemalya.data run data get storage cinemalya:work frames.points[74][0] 100
assert score #x cinemalya.data matches 7845..7905

await not entity @e[type=item_display,tag=cinemalya.cinematic]
forceload remove -8 -8 128 8
