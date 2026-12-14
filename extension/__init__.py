from pathlib import Path

import bpy
import bpy.utils.previews
import bmesh
from bpy.app.handlers import persistent

class EdgeTallyOperator(bpy.types.Operator):
    """Display the count of selected mesh elements"""
    bl_idname = "mesh.edge_tally_operator"
    bl_label = "Count Selected Elements"

    @classmethod
    def poll(cls, context):
        return context.active_object is not None and context.active_object.type == 'MESH' and context.active_object.mode == 'EDIT'

    def execute(self, context):
        """
        Execute the operator to count the selected mesh elements.

        Returns:
            dict: The result of the operator execution.
        """
        obj = context.edit_object
        me = obj.data
        bm = bmesh.from_edit_mesh(me)

        verts_selected = len([v for v in bm.verts if v.select])
        edges_selected = len([e for e in bm.edges if e.select])
        faces_selected = len([f for f in bm.faces if f.select])

        self.report({'INFO'}, f"Verts: {verts_selected} Edges: {edges_selected} Faces: {faces_selected}")
        return {'FINISHED'}

# Session-only: never store a baseline in the user's blend file.
_pinned = None
_icons = None


@persistent
def clear_baseline(_unused):
    global _pinned
    _pinned = None


def mesh_key(obj):
    return obj.session_uid, obj.data.session_uid


def mesh_counts(obj):
    bm = bmesh.from_edit_mesh(obj.data)
    return (
        len(bm.verts),
        len(bm.edges),
        len(bm.faces),
        sum(len(face.verts) - 2 for face in bm.faces),
    )


class EdgeTallyPinOperator(bpy.types.Operator):
    """Pin the active mesh totals before editing; modifiers are not included"""

    bl_idname = "mesh.edge_tally_pin"
    bl_label = "Pin Mesh Count"

    @classmethod
    def poll(cls, context):
        return EdgeTallyOperator.poll(context)

    def execute(self, context):
        global _pinned
        obj = context.edit_object
        counts = mesh_counts(obj)
        _pinned = mesh_key(obj), counts
        self.report({"INFO"}, f"Pinned {obj.name}: {counts[-1]:,} triangles")
        return {"FINISHED"}


class EdgeTallyCompareOperator(bpy.types.Operator):
    """Compare the active mesh with its pinned count without changing the mesh"""

    bl_idname = "mesh.edge_tally_compare"
    bl_label = "Compare with Pinned Count"

    @classmethod
    def poll(cls, context):
        return EdgeTallyOperator.poll(context)

    def execute(self, context):
        obj = context.edit_object
        if _pinned is None or _pinned[0] != mesh_key(obj):
            self.report({"WARNING"}, "Pin a count for this mesh first")
            return {"CANCELLED"}
        before = _pinned[1]
        after = mesh_counts(obj)
        dv, de, df, dt = (new - old for old, new in zip(before, after))
        self.report(
            {"INFO"},
            f"Triangles: {before[-1]:,} → {after[-1]:,} ({dt:+,}); "
            f"Verts {dv:+,}, Edges {de:+,}, Faces {df:+,}",
        )
        return {"FINISHED"}


def menu_draw(self, context):
    self.layout.operator(EdgeTallyOperator.bl_idname, icon_value=_icons["count"].icon_id)
    self.layout.separator()
    self.layout.operator(EdgeTallyPinOperator.bl_idname, icon_value=_icons["pin"].icon_id)
    self.layout.operator(EdgeTallyCompareOperator.bl_idname, icon_value=_icons["compare"].icon_id)


_classes = (EdgeTallyOperator, EdgeTallyPinOperator, EdgeTallyCompareOperator)


def register():
    global _icons
    _icons = bpy.utils.previews.new()
    icons_dir = Path(__file__).with_name("icons")
    for name in ("count", "pin", "compare"):
        _icons.load(name, str(icons_dir / f"{name}.png"), "IMAGE")
    for cls in _classes:
        bpy.utils.register_class(cls)
    bpy.types.VIEW3D_MT_edit_mesh_context_menu.prepend(menu_draw)
    bpy.app.handlers.load_post.append(clear_baseline)


def unregister():
    global _icons
    bpy.app.handlers.load_post.remove(clear_baseline)
    bpy.types.VIEW3D_MT_edit_mesh_context_menu.remove(menu_draw)
    for cls in reversed(_classes):
        bpy.utils.unregister_class(cls)
    clear_baseline(None)
    bpy.utils.previews.remove(_icons)
    _icons = None
