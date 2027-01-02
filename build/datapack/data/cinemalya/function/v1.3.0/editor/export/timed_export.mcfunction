
#> cinemalya:v1.3.0/editor/export/timed_export
#
# @executed	as & at the player
#
# @within	string in cinemalya:v1.3.0/editor/export/main {seconds:$(seconds)}
#
# @args		seconds (unknown)
#
# @input macro		seconds : int - how long the travel lasts, kept for the next previews and exports
#

$scoreboard players set #seconds cinemalya.data $(seconds)
execute store result storage cinemalya:editor duration int 20 run scoreboard players get #seconds cinemalya.data
function cinemalya:v1.3.0/editor/export/main

