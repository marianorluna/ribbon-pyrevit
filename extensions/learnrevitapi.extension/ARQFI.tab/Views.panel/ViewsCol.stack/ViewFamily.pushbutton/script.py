# -*- coding: utf-8 -*-
__title__   = "View Family Types"
__doc__     = """Date = 21.08.2024
_____________________________________________________________________
Description:
_____________________________________________________________________
Author: Mariano Luna"""

# ╦╔╦╗╔═╗╔═╗╦═╗╔╦╗╔═╗
# ║║║║╠═╝║ ║╠╦╝ ║ ╚═╗
# ╩╩ ╩╩  ╚═╝╩╚═ ╩ ╚═╝ IMPORTS
#==================================================
from Autodesk.Revit.DB import *

# ╦  ╦╔═╗╦═╗╦╔═╗╔╗ ╦  ╔═╗╔═╗
# ╚╗╔╝╠═╣╠╦╝║╠═╣╠╩╗║  ║╣ ╚═╗
#  ╚╝ ╩ ╩╩╚═╩╩ ╩╚═╝╩═╝╚═╝╚═╝ VARIABLES
#==================================================
uidoc  = __revit__.ActiveUIDocument
doc    = __revit__.ActiveUIDocument.Document #type:Document

# Get Active Level
active_view  = doc.ActiveView
active_level = active_view.GenLevel #Only for ViewPlans!

# ALL VIEW TYPES
view_types = FilteredElementCollector(doc).OfClass(ViewFamilyType).ToElements()

# FILTER CERTAIN VIEW TYPES
view_types_plans    = [vt for vt in view_types if vt.ViewFamily == ViewFamily.FloorPlan]
view_types_sections = [vt for vt in view_types if vt.ViewFamily == ViewFamily.Section]
view_types_3D       = [vt for vt in view_types if vt.ViewFamily == ViewFamily.ThreeDimensional]
view_types_legends  = [vt for vt in view_types if vt.ViewFamily == ViewFamily.Legend]
view_types_drafting = [vt for vt in view_types if vt.ViewFamily == ViewFamily.Drafting]
view_types_elev     = [vt for vt in view_types if vt.ViewFamily == ViewFamily.Elevation]
view_types_ceil     = [vt for vt in view_types if vt.ViewFamily == ViewFamily.CeilingPlan]
view_types_stru     = [vt for vt in view_types if vt.ViewFamily == ViewFamily.StructuralPlan]
view_types_area     = [vt for vt in view_types if vt.ViewFamily == ViewFamily.AreaPlan]

# We can get the default ViewFamilyType by using doc.GetDefaultElementTypeId
plan_id    = doc.GetDefaultElementTypeId(ElementTypeGroup.ViewTypeFloorPlan)
section_id = doc.GetDefaultElementTypeId(ElementTypeGroup.ViewTypeSection)
elev_id    = doc.GetDefaultElementTypeId(ElementTypeGroup.ViewTypeElevation)
str_id     = doc.GetDefaultElementTypeId(ElementTypeGroup.ViewTypeStructuralPlan)
view3D_id  = doc.GetDefaultElementTypeId(ElementTypeGroup.ViewType3D)
elev_id    = doc.GetDefaultElementTypeId(ElementTypeGroup.ViewTypeElevation)
draft_id   = doc.GetDefaultElementTypeId(ElementTypeGroup.ViewTypeDrafting)

with Transaction(doc, 'Create Views') as t:

    t.Start()

    #1️⃣ CREATE FLOOR PLAN
    view_type_plan_id = doc.GetDefaultElementTypeId(ElementTypeGroup.ViewTypeFloorPlan)
    view_floor        = ViewPlan.Create(doc, view_type_plan_id, active_level.Id)

    #2️⃣ STRUCTURAL PLAN
    view_type_str_id = doc.GetDefaultElementTypeId(ElementTypeGroup.ViewTypeStructuralPlan)
    view_floor        = ViewPlan.Create(doc, view_type_str_id, active_level.Id)

    #3️⃣ CEILING PLAN
    view_type_ceil_id = doc.GetDefaultElementTypeId(ElementTypeGroup.ViewTypeCeilingPlan)
    view_floor        = ViewPlan.Create(doc, view_type_ceil_id, active_level.Id)

    #4️⃣ AREA PLAN
    view_type_area_id = view_types_area[0].Id
    view_floor        = ViewPlan.Create(doc, view_type_area_id, active_level.Id)

    areaSchemeId = FilteredElementCollector(doc).OfClass(AreaScheme).FirstElementId()
    ViewPlan.CreateAreaPlan(doc,areaSchemeId,active_level.Id )

    #*️⃣ RENAME NEW VIEW
    # new_name =  'EF New View'
    # for i in range(10):
    #     try:
    #         view_floor.Name = new_name
    #         break
    #     except:
    #         new_name += '*'

    #5 3D VIEW
    view_type_3D_id = doc.GetDefaultElementTypeId(ElementTypeGroup.ViewType3D)
    view_3d_iso     = View3D.CreateIsometric(doc, view_type_3D_id)
    view_3d_per     = View3D.CreatePerspective(doc, view_type_3D_id)

    #view_3d_iso.SetSectionBox(room_bb_offset)

    #6 DRAFTING VIEW
    view_type_draft_id = doc.GetDefaultElementTypeId(ElementTypeGroup.ViewTypeDrafting)
    view_draft         = ViewDrafting.Create(doc, view_type_draft_id)

    #7 LEGEND VIEW
    #Get All Legends
    all_views   = FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_Views).ToElements()
    all_views   = [view for view in all_views if not view.IsTemplate]
    all_legends = [view for view in all_views if view.ViewType == ViewType.Legend]

    #✅ Check Legend in the Project
    if not all_legends:
        from pyrevit.forms import alert
        alert('There has to be at least 1 legend view in the project! '
            'Please Create a legend and try again', exitscript=True)

    #👉 GET RANDOM LEGEND
    random_legend      = all_legends[0]

    #🆕 CREATE NEW LEGEND VIEW
    new_legend_view_id = random_legend.Duplicate(ViewDuplicateOption.Duplicate)
    new_legend         = doc.GetElement(new_legend_view_id)

    #🔎 Change Scale
    new_legend.Scale   = 100

    t.Commit()

print('Views Created: Floor Plan, Structural Plan, Ceiling Plan, Area Plan, 2 3D Views, Drafting View and Legend')

# Change CropBox
# #📦 GET ROOM BB
# my_room = FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_Rooms).FirstElement()
# room_bb = my_room.get_BoundingBox(view_floor)

# #🔳 Add BB Offset
# O = 5
# room_bb_offset = BoundingBoxXYZ()
# room_bb_offset.Min = XYZ(room_bb.Min.X - O, room_bb.Min.Y -O, room_bb.Min.Z)
# room_bb_offset.Max = XYZ(room_bb.Max.X + O, room_bb.Max.Y +O, room_bb.Max.Z)


# #⏹️ CHANGE VIEW CROP BOX
# view_floor.CropBoxActive  = True
# view_floor.CropBoxVisible = True
# view_floor.CropBox        = room_bb_offset


# CREATE SECTION VIEW
# # # #👉 Pick a Wall
# # # from Autodesk.Revit.UI.Selection import ObjectType
# # # el_ref = uidoc.Selection.PickObject(ObjectType.Element)
# # # wall   = doc.GetElement(el_ref)

# # # if type(wall) == Wall:

# # #     # Get Curve
# # #     curve = wall.Location.Curve

# # #     # Get Origin Point
# # #     pt_start = curve.GetEndPoint(0)
# # #     pt_end   = curve.GetEndPoint(1)
# # #     pt_mid   = (pt_start + pt_end) /2 # Origin

# # #     # Get Direction Vector
# # #     vector   = pt_end - pt_start # XYZ (10,20,0)
# # #     curvedir = vector.Normalize() *-1# To Flip vector -> Multiply by -1

# # #     # Get Dimensions
# # #     W = curve.Length
# # #     H = wall.get_Parameter(BuiltInParameter.WALL_USER_HEIGHT_PARAM).AsDouble() # In Feet
# # #     D = 10
# # #     D_= 5
# # #     O = 1

# # #     # Create Transform
# # #     trans        = Transform.Identity
# # #     trans.Origin = pt_mid

# # #     trans.BasisX = curvedir
# # #     trans.BasisY = XYZ.BasisZ
# # #     trans.BasisZ = curvedir.CrossProduct(XYZ.BasisZ)

# # #     # Create SectionBox
# # #     sectionBox           = BoundingBoxXYZ()
# # #     sectionBox.Transform = trans

# # #     sectionBox.Min = XYZ(-W/2-O  , 0 -O     , -D_)
# # #     sectionBox.Max = XYZ(W/2 +O  , H +O     , D)
# # #                     # Left/Right  Up/Down   Forward/Backwards


# # #     # Create Section
# # #     view_type_section_id = doc.GetDefaultElementTypeId(ElementTypeGroup.ViewTypeSection)
# # #     view_section = ViewSection.CreateSection(doc, view_type_section_id, sectionBox)


# CREATE ELEVATION VIEW
# # # # Get a Room
# # # my_room = FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_Rooms).FirstElement()

# # # # Create Elevation Marker
# # # view_type_el_id = doc.GetDefaultElementTypeId(ElementTypeGroup.ViewTypeElevation)
# # # room_pt         = my_room.Location.Point
# # # scale           = 50

# # # marker = ElevationMarker.CreateElevationMarker(doc, view_type_el_id, room_pt, scale)

# # # elev_view_0 = marker.CreateElevation(doc, active_view.Id, 0)
# # # elev_view_1 = marker.CreateElevation(doc, active_view.Id, 1)
# # # elev_view_2 = marker.CreateElevation(doc, active_view.Id, 2)
# # # elev_view_3 = marker.CreateElevation(doc, active_view.Id, 3)

