# @template cinemalya_test:room
# @environment cinemalya_test:camera_counter
# @dummy ~ ~ ~
# @timeout 400
await score #cinemalya.loaded load.status matches 1

# Two cameras, one of them unknown to the counter, as when it was in an unloaded chunk while the live ones were counted
forceload add -8 -8 24 8
execute positioned 0 200 0 run function #cinemalya:v1/launch_path {with:{gamemode:"none",duration:20,tags:["cinemalya_test.short"],waypoints:[{pos:[0.0,200.0,0.0]},{pos:[4.0,200.0,0.0]}]}}
execute positioned 0 200 0 run function #cinemalya:v1/launch_path {with:{gamemode:"none",duration:60,tags:["cinemalya_test.long"],waypoints:[{pos:[0.0,200.0,0.0]},{pos:[4.0,200.0,0.0]}]}}
scoreboard players set #entities cinemalya.data 1

# The end of the first one leaves the counter on the camera still flying, which then ends too
await not entity @e[type=item_display,tag=cinemalya_test.short]
assert score #entities cinemalya.data matches 1
await not entity @e[type=item_display,tag=cinemalya_test.long]
assert score #entities cinemalya.data matches 0
forceload remove -8 -8 24 8
