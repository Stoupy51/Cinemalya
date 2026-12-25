
#> cinemalya:v1.2.3/intro/display
#
# @executed	positioned ~ ~1.6 ~
#
# @within	cinemalya:v1.2.3/intro/start with storage cinemalya:work intro [ positioned ~ ~1.6 ~ ]
#
# @args		display_time (unknown)
#			sound (unknown)
#			title (unknown)
#			title_color (unknown)
#			subtitle (unknown)
#			subtitle_color (unknown)
#
# @input macro		title, subtitle, title_color, subtitle_color, sound : string
# @input macro		display_time : int - ticks to hold the card before fading it out
# 
# @description		Summon the card ahead of the camera, collapsed. Each line carries its own timing, so that
# 				intros running at the same time never touch each other's card.
#

$execute store success score #title cinemalya.data run summon text_display ^ ^0.0 ^1.5 {data:{cinemalya:{display_time:$(display_time),sound:"$(sound)"}},brightness:{block:15,sky:15},billboard:"center",text:{"text":"$(title)","color":"$(title_color)"},background:0,shadow:true,Tags:["cinemalya.intro.title","cinemalya.intro.display"],transformation:{translation:[0.0f,2.0f,0.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],scale:[50.0f,50.0f,1.0f],left_rotation:[0.0f,0.0f,0.0f,1.0f]}}
$execute store success score #subtitle cinemalya.data run summon text_display ^ ^-0.5 ^2.5 {data:{cinemalya:{display_time:$(display_time)}},brightness:{block:15,sky:15},billboard:"center",text:{"text":"$(subtitle)","color":"$(subtitle_color)"},background:0,shadow:true,Tags:["cinemalya.intro.subtitle","cinemalya.intro.display"],transformation:{translation:[0.0f,0.0f,0.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],scale:[0.0f,0.69f,1.0f],left_rotation:[0.0f,0.0f,0.0f,1.0f]}}

scoreboard players operation #lines cinemalya.data += #title cinemalya.data
scoreboard players operation #lines cinemalya.data += #subtitle cinemalya.data

