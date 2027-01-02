# @template cinemalya_test:room
# @environment cinemalya_test:editor_export
# @dummy ~ ~ ~
# @timeout 700
await score #cinemalya.loaded load.status matches 1

# Ward places tests millions of blocks out, past what launch_path reads from `args` (it scales them by 1000 into an int)
forceload add -8 -8 8 8
await delay 5
fill -4 199 0 4 199 4 minecraft:barrier
function #cinemalya:v1/editor/start
tp @s 1.5 200 0.5 0 0
dummy @s use
await score #keyframes cinemalya.data matches 1
tp @s 3.5 201 1.5 45 10
dummy @s use
await score #keyframes cinemalya.data matches 2
tp @s -3.5 200 3.5 90 20
dummy @s use
await score #keyframes cinemalya.data matches 3

data modify storage cinemalya:editor duration set value 60

# Dropping the item opens the export and hands the item back (a dummy drops nothing out of its test area)
tp @s ~2.5 ~ ~2.5
dummy @s drop
await data storage cinemalya:editor export.rel
await items entity @s weapon.mainhand *[custom_data~{cinemalya:{editor:true}}]

# The export addresses `@a`, and the loader is a second player: two launches in one tick overrun the command chain and only the first camera appears
data modify storage cinemalya:editor export.abs set string storage cinemalya:editor export.abs 18
data modify storage cinemalya:editor export.rel set string storage cinemalya:editor export.rel 14

# The commands last as long as the editor chose, 3 seconds here
data modify storage cinemalya:editor export.start set string storage cinemalya:editor export.abs 42 53
assert data storage cinemalya:editor {export:{start:"duration:60"}}

# Both commands land the camera on the last keyframe, which sets the player down 1.6 blocks under it
tp @s 1.5 200 1.5
function cinemalya_test:run_absolute with storage cinemalya:editor export
await entity @s[gamemode=spectator]
await not entity @s[gamemode=spectator]
execute positioned -3.5 200.02 3.5 run assert entity @s[distance=..0.05,y_rotation=89..91,x_rotation=19..21]

tp @s 1.5 200 1.5
function cinemalya_test:run_relative with storage cinemalya:editor export
await entity @s[gamemode=spectator]
await not entity @s[gamemode=spectator]
execute positioned -3.5 200.02 3.5 run assert entity @s[distance=..0.05,y_rotation=89..91,x_rotation=19..21]

function #cinemalya:v1/editor/stop
fill -4 199 0 4 199 4 minecraft:air
forceload remove -8 -8 8 8
