# As a marker: 20 of them in all, which stand for as many players
tag @s add cinemalya_test.crowd
execute store result score #crowd cinemalya.data if entity @e[type=marker,tag=cinemalya_test.crowd]
execute if score #crowd cinemalya.data matches ..19 summon marker run function cinemalya_test:crowd
