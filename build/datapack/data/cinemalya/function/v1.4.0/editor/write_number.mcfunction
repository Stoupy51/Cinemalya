
#> cinemalya:v1.4.0/editor/write_number
#
# @within	cinemalya:v1.4.0/editor/refresh_next with storage cinemalya:editor number
#
# @args		suffix (string)
#			color (string)
#			id (unknown)
#			n (unknown)
#

$data modify entity @e[type=text_display,tag=cinemalya.keyframe,scores={cinemalya.data=$(id)},limit=1] text set value {text:"$(n)$(suffix)",color:"$(color)",bold:true}

