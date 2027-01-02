
#> cinemalya:v1.3.0/editor/on_attack
#
# @executed	as & at the player who left clicked,from the editor item's enchantment
#
# @within	enchantment cinemalya:editor_left_click
#

execute unless entity @s[tag=cinemalya.editor] run return 0
execute unless items entity @s weapon.mainhand *[custom_data~{cinemalya:{editor:true}}] run return 0
execute if predicate {type:"minecraft:entity_properties",entity:"this",predicate:{flags:{is_sneaking:true}}} run return run function cinemalya:v1.3.0/editor/select
function cinemalya:v1.3.0/editor/remove

