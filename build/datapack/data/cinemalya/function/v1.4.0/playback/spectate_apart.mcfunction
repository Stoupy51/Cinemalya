
#> cinemalya:v1.4.0/playback/spectate_apart
#
# @executed	at @s
#
# @within	cinemalya:v1.4.0/playback/hold_player with storage cinemalya:work sel
#
# @args		height (unknown)
#
# @input macro		height : int - blocks above the camera where the rider's body waits
# 
# @description		Attaching a player sends their client to where the camera is at that instant, and the server
# 				puts them back on the camera on its own next tick. So the camera is up there for this one command:
# 				the client keeps its body at that height and looks through the camera, which no client saw move.
# 				With the `player_movement_check` game rule on, the server takes a body over 10 blocks from its camera
# 				for a player moving too quickly, and sends it back there every time the client answers.
#

$tp @s ~ ~$(height) ~
execute store success score #attached cinemalya.data run spectate @s @a[tag=cinemalya.temp,limit=1]
tp @s ~ ~ ~

