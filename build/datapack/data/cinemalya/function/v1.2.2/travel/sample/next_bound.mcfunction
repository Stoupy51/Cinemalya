
#> cinemalya:v1.2.2/travel/sample/next_bound
#
# @within	cinemalya:v1.2.2/travel/sample/measure
#			cinemalya:v1.2.2/travel/sample/bound
#
# @input score		#sample_step cinemalya.data : the sampling step as Bookshelf reads it, in thousandths of a segment
# @output score		#next cinemalya.data : the sample nearest to waypoint #k on the curve, the last one for the destination
#

scoreboard players add #k cinemalya.data 1
scoreboard players operation #next cinemalya.data = #k cinemalya.data
scoreboard players operation #next cinemalya.data *= #1000 cinemalya.data
scoreboard players operation #n cinemalya.data = #sample_step cinemalya.data
scoreboard players operation #n cinemalya.data /= #2 cinemalya.data
scoreboard players operation #next cinemalya.data += #n cinemalya.data
scoreboard players operation #next cinemalya.data /= #sample_step cinemalya.data
execute if score #k cinemalya.data = #segments cinemalya.data run scoreboard players operation #next cinemalya.data = #last cinemalya.data

