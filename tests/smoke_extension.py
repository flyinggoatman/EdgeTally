"""Run after installing the built extension into a clean Blender profile."""
import bpy

addons = bpy.context.preferences.addons
assert any(name.startswith("bl_ext.") and name.endswith(".edge_tally") for name in addons.keys())
assert "EdgeTally" not in addons
assert not bpy.ops.mesh.edge_tally_operator.poll(), "Operator must require mesh Edit Mode"
bpy.ops.object.mode_set(mode="EDIT")
assert bpy.ops.mesh.edge_tally_operator.poll()
for action in ("DESELECT", "SELECT"):
    bpy.ops.mesh.select_all(action=action)
    assert bpy.ops.mesh.edge_tally_operator() == {"FINISHED"}

assert bpy.ops.mesh.edge_tally_compare() == {"CANCELLED"}
assert bpy.ops.mesh.edge_tally_pin() == {"FINISHED"}
assert bpy.ops.mesh.edge_tally_compare() == {"FINISHED"}
assert bpy.ops.mesh.quads_convert_to_tris() == {"FINISHED"}
assert bpy.ops.mesh.edge_tally_compare() == {"FINISHED"}
assert bpy.ops.mesh.subdivide(number_cuts=1) == {"FINISHED"}
assert bpy.ops.mesh.edge_tally_compare() == {"FINISHED"}
bpy.ops.object.mode_set(mode="OBJECT")
bpy.ops.mesh.primitive_cube_add()
bpy.ops.object.mode_set(mode="EDIT")
assert bpy.ops.mesh.edge_tally_compare() == {"CANCELLED"}
