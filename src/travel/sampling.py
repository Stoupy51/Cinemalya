# Imports
from stewbeet import write_versioned_function


def write_sampling(ns: str, version: str) -> None:
	""" Turn the waypoints into a polyline, through Bookshelf's spline sampler when the launch has room for a curve. """
	write_versioned_function("travel/sample/main", f"""
#> main
#
# @input score		#spare {ns}.data : the samples this piece may take on top of one per segment
# @output storage	{ns}:work samples, {ns}:work rot_samples
# @output score		#sample_step {ns}.data : the distance between two samples, in thousandths of a segment
#
# @description		Sample the curve into a polyline about as fine as the frames. Frames are interpolated
#					between samples, so a denser one would only cost more commands.
#

execute if score #spare {ns}.data matches ..-1 run return run function {ns}:v{version}/travel/sample/straight

## One sample per frame, 32 at least for the curve of a short travel, or fewer when the launch has less to spend on this piece
scoreboard players operation #samples {ns}.data = #duration {ns}.data
scoreboard players operation #samples {ns}.data /= #smoothing {ns}.data
execute if score #samples {ns}.data matches ..32 run scoreboard players set #samples {ns}.data 32
execute if score #samples {ns}.data matches 400.. run scoreboard players set #samples {ns}.data 400
scoreboard players operation #n {ns}.data = #segments {ns}.data
scoreboard players operation #n {ns}.data += #spare {ns}.data
scoreboard players operation #samples {ns}.data < #n {ns}.data

## Sampling step in thousandths of a segment, the unit Bookshelf reads it back in
# Rounded up, so it never comes out as zero, on which the sampler would recurse until the watchdog kills the server.
# Bookshelf gives one sample per segment at the least, so a longer step would only put the waypoints in the wrong place.
scoreboard players operation #sample_step {ns}.data = #segments {ns}.data
scoreboard players operation #sample_step {ns}.data *= #1000 {ns}.data
scoreboard players operation #sample_step {ns}.data += #samples {ns}.data
scoreboard players remove #sample_step {ns}.data 1
scoreboard players operation #sample_step {ns}.data /= #samples {ns}.data
execute if score #sample_step {ns}.data matches 1001.. run scoreboard players set #sample_step {ns}.data 1000
execute store result storage {ns}:work control.step double 0.001 run scoreboard players get #sample_step {ns}.data
data modify storage {ns}:work rot_control.step set from storage {ns}:work control.step

execute if score #curve {ns}.data matches 0 run function {ns}:v{version}/travel/sample/bezier
execute if score #curve {ns}.data matches 1 run function {ns}:v{version}/travel/sample/catmull_rom

## Land exactly on the destination, whatever the sampler's own last step happened to be
data modify storage {ns}:work samples append from storage {ns}:work args.waypoints[-1].pos
data modify storage {ns}:work rot_samples append from storage {ns}:work args.waypoints[-1].rot
function {ns}:v{version}/travel/sample/measure
""")

	write_versioned_function("travel/sample/straight", f"""
#> straight
#
# @description		Without room for a curve, the waypoints are the samples: the camera flies straight from one to the next.
#

data modify storage {ns}:work samples set value []
data modify storage {ns}:work samples append from storage {ns}:work args.waypoints[].pos
data modify storage {ns}:work rot_samples set value []
data modify storage {ns}:work rot_samples append from storage {ns}:work args.waypoints[].rot
scoreboard players set #sample_step {ns}.data 1000
function {ns}:v{version}/travel/sample/measure
""")

	write_versioned_function("travel/sample/measure", f"""
#> measure
#
# @output storage	{ns}:work lengths : the arc length from the start to every sample, in hundredths of a block
# @output storage	{ns}:work bounds : the same at every waypoint
# @output score		#shared_length, #shared_count {ns}.data : the length and number of segments without a duration
#
# @description		Every sample interval also counts one hundredth, so a camera turning on the spot still
#					moves through its samples instead of sitting on a path of length zero.
#

data modify storage {ns}:work measure set from storage {ns}:work samples
data modify storage {ns}:work lengths set value [0]
data modify storage {ns}:work bounds set value [0]
scoreboard players set #length {ns}.data 0
scoreboard players set #bound_length {ns}.data 0
scoreboard players set #shared_length {ns}.data 0
scoreboard players set #shared_count {ns}.data 0
scoreboard players set #root {ns}.data 1
execute store result score #prev_x {ns}.data run data get storage {ns}:work measure[0][0] 100
execute store result score #prev_y {ns}.data run data get storage {ns}:work measure[0][1] 100
execute store result score #prev_z {ns}.data run data get storage {ns}:work measure[0][2] 100

# Where the sample just measured and the next waypoint lie on the curve, in thousandths of a segment
scoreboard players set #sample_at {ns}.data 0
scoreboard players set #waypoint_at {ns}.data 1000
scoreboard players set #k {ns}.data 1
execute if data storage {ns}:work measure[1] run function {ns}:v{version}/travel/sample/measure_step

# The destination is the last sample
scoreboard players operation #at {ns}.data = #length {ns}.data
function {ns}:v{version}/travel/sample/bound
""")

	write_versioned_function("travel/sample/measure_step", f"""
execute store result score #delta_x {ns}.data run data get storage {ns}:work measure[1][0] 100
execute store result score #delta_y {ns}.data run data get storage {ns}:work measure[1][1] 100
execute store result score #delta_z {ns}.data run data get storage {ns}:work measure[1][2] 100
scoreboard players operation #delta_x {ns}.data -= #prev_x {ns}.data
scoreboard players operation #delta_y {ns}.data -= #prev_y {ns}.data
scoreboard players operation #delta_z {ns}.data -= #prev_z {ns}.data
scoreboard players operation #prev_x {ns}.data += #delta_x {ns}.data
scoreboard players operation #prev_y {ns}.data += #delta_y {ns}.data
scoreboard players operation #prev_z {ns}.data += #delta_z {ns}.data
scoreboard players operation #delta_x {ns}.data *= #delta_x {ns}.data
scoreboard players operation #delta_y {ns}.data *= #delta_y {ns}.data
scoreboard players operation #delta_z {ns}.data *= #delta_z {ns}.data
scoreboard players operation #sq {ns}.data = #delta_x {ns}.data
scoreboard players operation #sq {ns}.data += #delta_y {ns}.data
scoreboard players operation #sq {ns}.data += #delta_z {ns}.data
execute if score #sq {ns}.data matches 1.. run function {ns}:v{version}/travel/sample/root
scoreboard players add #length {ns}.data 1
data modify storage {ns}:work lengths append value 0
execute store result storage {ns}:work lengths[-1] int 1 run scoreboard players get #length {ns}.data

data remove storage {ns}:work measure[0]
scoreboard players operation #sample_at {ns}.data += #sample_step {ns}.data
execute if score #waypoint_at {ns}.data <= #sample_at {ns}.data if score #k {ns}.data < #segments {ns}.data run function {ns}:v{version}/travel/sample/pass_waypoint
execute if data storage {ns}:work measure[1] run function {ns}:v{version}/travel/sample/measure_step
""")

	write_versioned_function("travel/sample/root", f"""
#> root
#
# @input score		#sq {ns}.data : the squared length of a sample interval
# @output score		#length {ns}.data : grown by that interval's length, its integer square root
#
# @description		Newton's method, seeded with the previous interval's root since neighbours are close.
#					Its first step lands above the root from any seed, then the rest fall onto it from above.
#

scoreboard players operation #quot {ns}.data = #sq {ns}.data
scoreboard players operation #quot {ns}.data /= #root {ns}.data
scoreboard players operation #root {ns}.data += #quot {ns}.data
scoreboard players operation #root {ns}.data /= #2 {ns}.data
function {ns}:v{version}/travel/sample/root_descend
scoreboard players operation #length {ns}.data += #root {ns}.data
""")

	write_versioned_function("travel/sample/root_descend", f"""
scoreboard players operation #quot {ns}.data = #sq {ns}.data
scoreboard players operation #quot {ns}.data /= #root {ns}.data
scoreboard players operation #quot {ns}.data += #root {ns}.data
scoreboard players operation #quot {ns}.data /= #2 {ns}.data
execute unless score #quot {ns}.data < #root {ns}.data run return 0
scoreboard players operation #root {ns}.data = #quot {ns}.data
function {ns}:v{version}/travel/sample/root_descend
""")

	write_versioned_function("travel/sample/pass_waypoint", f"""
#> pass_waypoint
#
# @description		Waypoint #k lies on the interval ending at this sample: find the arc length there, between the two samples.
#

scoreboard players operation #past {ns}.data = #sample_at {ns}.data
scoreboard players operation #past {ns}.data -= #waypoint_at {ns}.data
execute store result score #at {ns}.data run data get storage {ns}:work lengths[-2]
scoreboard players operation #at {ns}.data -= #length {ns}.data
scoreboard players operation #at {ns}.data *= #past {ns}.data
scoreboard players operation #at {ns}.data /= #sample_step {ns}.data
scoreboard players operation #at {ns}.data += #length {ns}.data
function {ns}:v{version}/travel/sample/bound

scoreboard players add #waypoint_at {ns}.data 1000
scoreboard players add #k {ns}.data 1
""")

	write_versioned_function("travel/sample/bound", f"""
#> bound
#
# @input score		#k, #at {ns}.data : a waypoint and the arc length there
#

execute store result storage {ns}:work sel.i int 1 run scoreboard players get #k {ns}.data
function {ns}:v{version}/travel/sample/count_shared with storage {ns}:work sel
data modify storage {ns}:work bounds append value 0
execute store result storage {ns}:work bounds[-1] int 1 run scoreboard players get #at {ns}.data
scoreboard players operation #bound_length {ns}.data = #at {ns}.data
""")

	write_versioned_function("travel/sample/count_shared", f"""
#> count_shared
#
# @input macro		i : int - the waypoint ending the segment just measured
#

$execute if data storage {ns}:work args.waypoints[$(i)].duration run return 0
scoreboard players add #shared_count {ns}.data 1
scoreboard players operation #shared_length {ns}.data += #at {ns}.data
scoreboard players operation #shared_length {ns}.data -= #bound_length {ns}.data
""")

	write_versioned_function("travel/sample/bezier", f"""
data modify storage bs:in spline.sample_bezier set from storage {ns}:work control
function #bs.spline:sample_bezier
data modify storage {ns}:work samples set from storage bs:out spline.sample_bezier

data modify storage bs:in spline.sample_bezier set from storage {ns}:work rot_control
function #bs.spline:sample_bezier
data modify storage {ns}:work rot_samples set from storage bs:out spline.sample_bezier
""")

	write_versioned_function("travel/sample/catmull_rom", f"""
data modify storage bs:in spline.sample_catmull_rom set from storage {ns}:work control
function #bs.spline:sample_catmull_rom
data modify storage {ns}:work samples set from storage bs:out spline.sample_catmull_rom

data modify storage bs:in spline.sample_catmull_rom set from storage {ns}:work rot_control
function #bs.spline:sample_catmull_rom
data modify storage {ns}:work rot_samples set from storage bs:out spline.sample_catmull_rom
""")

