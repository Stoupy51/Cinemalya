# @template cinemalya_test:room
# @environment cinemalya_test:editor_keyframes
# @timeout 200
await score #cinemalya.loaded load.status matches 1

# 10 segments of 1 block and 4 frames, the path lasting exactly their total: 0.25 blocks a frame from end to end
forceload add -8 -8 24 8
execute positioned 0 200 0 run function #cinemalya:v1/launch_path {with:{gamemode:"none",ease:"linear",duration:40,smoothing:1,waypoints:[{pos:[0.0,200.0,0.0]},{pos:[1.0,200.0,0.0],duration:4},{pos:[2.0,200.0,0.0],duration:4},{pos:[3.0,200.0,0.0],duration:4},{pos:[4.0,200.0,0.0],duration:4},{pos:[5.0,200.0,0.0],duration:4},{pos:[6.0,200.0,0.0],duration:4},{pos:[7.0,200.0,0.0],duration:4},{pos:[8.0,200.0,0.0],duration:4},{pos:[9.0,200.0,0.0],duration:4},{pos:[10.0,200.0,0.0],duration:4}]}}

execute store result score #x cinemalya.data run data get storage cinemalya:work frames.points[15][0] 100
assert score #x cinemalya.data matches 395..405
execute store result score #x cinemalya.data run data get storage cinemalya:work frames.points[17][0] 100
assert score #x cinemalya.data matches 445..455
execute store result score #x cinemalya.data run data get storage cinemalya:work frames.points[19][0] 100
assert score #x cinemalya.data matches 495..505
execute store result score #x cinemalya.data run data get storage cinemalya:work frames.points[29][0] 100
assert score #x cinemalya.data matches 745..755
execute store result score #x cinemalya.data run data get storage cinemalya:work frames.points[39][0] 100
assert score #x cinemalya.data matches 1000

# 50 ticks at one frame every 3, so most waypoints fall between two frames: 17 frames, the last one on the destination
execute positioned 0 200 0 run function #cinemalya:v1/launch_path {with:{gamemode:"none",ease:"linear",smoothing:3,waypoints:[{pos:[0.0,200.0,0.0]},{pos:[1.0,200.0,0.0],duration:5},{pos:[2.0,200.0,0.0],duration:5},{pos:[3.0,200.0,0.0],duration:5},{pos:[4.0,200.0,0.0],duration:5},{pos:[5.0,200.0,0.0],duration:5},{pos:[6.0,200.0,0.0],duration:5},{pos:[7.0,200.0,0.0],duration:5},{pos:[8.0,200.0,0.0],duration:5},{pos:[9.0,200.0,0.0],duration:5},{pos:[10.0,200.0,0.0],duration:5}]}}
execute store result score #frames cinemalya.data run data get storage cinemalya:work frames.points
assert score #frames cinemalya.data matches 17
execute store result score #x cinemalya.data run data get storage cinemalya:work frames.points[7][0] 100
assert score #x cinemalya.data matches 470..490
execute store result score #x cinemalya.data run data get storage cinemalya:work frames.points[16][0] 100
assert score #x cinemalya.data matches 1000

await not entity @e[type=item_display,tag=cinemalya.cinematic]
forceload remove -8 -8 24 8
