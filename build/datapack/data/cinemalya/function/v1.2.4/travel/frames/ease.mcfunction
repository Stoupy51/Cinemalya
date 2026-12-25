
#> cinemalya:v1.2.4/travel/frames/ease
#
# @within	cinemalya:v1.2.4/travel/frames/frame
#
# @input score		#p cinemalya.data : linear progress, 0 to 10000
# @input score		#ease_1, #ease_2, #ease_3 cinemalya.data : the factors of the easing, see EASES
# @output score		#p cinemalya.data : eased progress, 0 to 10000
# 
# @description		Bend the progress so the camera accelerates, decelerates, or does both.
#

# Two divisions keep the products inside an int
scoreboard players operation #q cinemalya.data = #ease_3 cinemalya.data
scoreboard players operation #q cinemalya.data *= #p cinemalya.data
scoreboard players operation #q cinemalya.data += #ease_2 cinemalya.data
scoreboard players operation #q cinemalya.data *= #p cinemalya.data
scoreboard players operation #q cinemalya.data /= #10000 cinemalya.data
scoreboard players operation #q cinemalya.data += #ease_1 cinemalya.data
scoreboard players operation #p cinemalya.data *= #q cinemalya.data
scoreboard players operation #p cinemalya.data /= #10000 cinemalya.data

