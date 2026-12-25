
# @template cinemalya_test:room
# @timeout 200
await score #cinemalya.loaded load.status matches 1

# Two intros 20 ticks apart, for nobody: only their cards play
forceload add ~ ~
execute positioned ~2 ~2 ~2 run function #cinemalya:v1/intro {with:{selector:"@a[name=nobody]",title:"First",subtitle:"one",display_time:70}}
await delay 20t
execute positioned ~2 ~2 ~2 run function #cinemalya:v1/intro {with:{selector:"@a[name=nobody]",title:"Second",subtitle:"two",display_time:70}}
execute as @e[type=text_display,tag=cinemalya.intro.title,distance=..8] if data entity @s text{text:"First"} run tag @s add intro_test.first
execute as @e[type=text_display,tag=cinemalya.intro.title,distance=..8] if data entity @s text{text:"Second"} run tag @s add intro_test.second

# The first title grows in 30 ticks after its own start, whatever started since
await delay 13t
assert data entity @n[tag=intro_test.first] {transformation:{translation:[0.0f,0.0f,0.0f]}}
assert data entity @n[tag=intro_test.second] {transformation:{translation:[0.0f,2.0f,0.0f]}}

# It holds until display_time less 20 ticks, goes 15 ticks later, and leaves the second card in place
await delay 35t
assert not entity @e[tag=intro_test.first]
assert not data entity @n[tag=intro_test.second] {transformation:{translation:[0.0f,2.0f,0.0f]}}
await delay 20t
assert not entity @e[type=text_display,tag=cinemalya.intro.display,distance=..8]
forceload remove ~ ~

