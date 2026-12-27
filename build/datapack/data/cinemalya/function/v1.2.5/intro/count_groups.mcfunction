
#> cinemalya:v1.2.5/intro/count_groups
#
# @within	cinemalya:v1.2.5/intro/spread
#
# @input score		#players, #group_size cinemalya.data
# @output score		#groups cinemalya.data : as few groups as hold everyone, so 45 players by 12 make 4 groups, of 12, 11, 11 and 11
# @output score		#group cinemalya.data : the group the last player joined, none yet
#

scoreboard players operation #groups cinemalya.data = #players cinemalya.data
scoreboard players operation #groups cinemalya.data += #group_size cinemalya.data
scoreboard players remove #groups cinemalya.data 1
scoreboard players operation #groups cinemalya.data /= #group_size cinemalya.data
scoreboard players set #group cinemalya.data 0

