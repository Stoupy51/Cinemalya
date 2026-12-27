
# @template cinemalya_test:room
# @environment cinemalya_test:voice_groups
# @dummy ~ ~ ~
# @timeout 200
await score #cinemalya.loaded load.status matches 1

dummy voice_a spawn
dummy voice_b spawn
tag @s add cinemalya_test.voice
tag voice_a add cinemalya_test.voice
tag voice_b add cinemalya_test.voice
forceload add ~ ~

# Three players are too many for one group of 2: two bodies wait 100 blocks over the camera, the third 200 blocks over it
execute positioned ~2 ~2 ~2 run function #cinemalya:v1/intro {with:{selector:"@a[tag=cinemalya_test.voice]",voice_groups_of:2,tags:["cinemalya_test.voice"],display_time:40,duration:10}}
execute store result score #low cinemalya.data if entity @e[type=item_display,tag=cinemalya_test.voice,scores={cinemalya.body_height=100}]
execute store result score #high cinemalya.data if entity @e[type=item_display,tag=cinemalya_test.voice,scores={cinemalya.body_height=200}]
assert score #low cinemalya.data matches 2
assert score #high cinemalya.data matches 1

# The server still reads every player on their camera
await delay 15t
execute as @e[type=item_display,tag=cinemalya_test.voice] at @s run assert entity @a[tag=cinemalya_test.voice,distance=..1]

# Under the player count asked for, the same players stay on their camera
execute positioned ~2 ~2 ~2 run function #cinemalya:v1/intro {with:{selector:"@a[tag=cinemalya_test.voice]",voice_groups_of:2,voice_groups_from:4,tags:["cinemalya_test.voice"],display_time:40,duration:10}}
execute store result score #cameras cinemalya.data if entity @e[type=item_display,tag=cinemalya_test.voice]
assert score #cameras cinemalya.data matches 3
assert not entity @e[type=item_display,tag=cinemalya_test.voice,scores={cinemalya.body_height=1..}]

execute as @a[tag=cinemalya_test.voice] run function #cinemalya:v1/stop {with:{}}
dummy voice_a leave
dummy voice_b leave
forceload remove ~ ~
