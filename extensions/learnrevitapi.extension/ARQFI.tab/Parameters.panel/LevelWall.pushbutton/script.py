#-*- coding: utf-8 -*-
__title__ = "Change Wall Levels"
__doc__ = """Version = 1.0
Date    = 05.08.2024
_____________________________________________________________________
Description:
Tool to change Wall Constraint Levels while keeping the same geometry.
_____________________________________________________________________
Author: Mariano Luna"""

# ╦╔╦╗╔═╗╔═╗╦═╗╔╦╗╔═╗
# ║║║║╠═╝║ ║╠╦╝ ║ ╚═╗
# ╩╩ ╩╩  ╚═╝╩╚═ ╩ ╚═╝ IMPORTS
# ==================================================
from Autodesk.Revit.DB import *
from pyrevit import forms
from Autodesk.Revit.UI.Selection import ObjectType, ISelectionFilter

# ╦  ╦╔═╗╦═╗╦╔═╗╔╗ ╦  ╔═╗╔═╗
# ╚╗╔╝╠═╣╠╦╝║╠═╣╠╩╗║  ║╣ ╚═╗
#  ╚╝ ╩ ╩╩╚═╩╩ ╩╚═╝╩═╝╚═╝╚═╝ VARIABLES
# ==================================================
doc   = __revit__.ActiveUIDocument.Document #type: Document
uidoc = __revit__.ActiveUIDocument
app   = __revit__.Application

# ╔═╗╦ ╦╔╗╔╔═╗╔╦╗╦╔═╗╔╗╔╔═╗
# ╠╣ ║ ║║║║║   ║ ║║ ║║║║╚═╗
# ╚  ╚═╝╝╚╝╚═╝ ╩ ╩╚═╝╝╚╝╚═╝ FUNCTIONS
# ==================================================
class Walls_ISelectionFilter(ISelectionFilter):
    def AllowElement(self, element):
        if type(element) == Wall:
            return True

def get_selected_walls():
    # Get Current Selection
    sel_el_ids = uidoc.Selection.GetElementIds()
    sel_elems  = [doc.GetElement(e_id) for e_id in sel_el_ids]

    # Filters Walls
    selected_walls = [el for el in sel_elems if type(el) == Wall]

    # Prompt PickObjects if No Walls Selected
    if not selected_walls:
        try:
            picked_refs    = uidoc.Selection.PickObjects(ObjectType.Element, Walls_ISelectionFilter())
            selected_walls = [doc.GetElement(ref) for ref in picked_refs]
        except:
            pass

    # Ensure Walls Selected
    if not selected_walls:
        forms.alert('No Walls Selected. \nPlease Try Again', exitscript=True)

    return selected_walls

def get_user_input():
    """Function to get user input.
    :return: dict of selected values.
    dict_keys = 'modify_wall_base' | 'base_level' | 'modify_wall_top' | 'top_level' """
    all_levels = FilteredElementCollector(doc).OfClass(Level).ToElements()
    dict_levels = {lvl.Name: lvl for lvl in all_levels}

    from rpw.ui.forms import (FlexForm, Label, ComboBox, TextBox, Separator, Button, CheckBox)
    components = [CheckBox('modify_base', 'Modify Base:'),
                  ComboBox('base_level', dict_levels),
                  CheckBox('modify_top', 'Modify Top:'),
                  ComboBox('top_level', dict_levels),
                  Separator(),
                  Button('Select')]
    form = FlexForm(__title__, components)
    form.show()

    if not form.values:
        forms.alert("No Levels Selected.\nPlease try Again", exitscript=True)

    return form.values

# ╔╦╗╔═╗╦╔╗╔
# ║║║╠═╣║║║║
# ╩ ╩╩ ╩╩╝╚╝ Main
# ==================================================

# 1️⃣ Get Selected Walls
selected_walls = get_selected_walls()

# for wall in selected_walls:
#     wall_type      = wall.WallType
#     wall_type_name = Element.Name.GetValue(wall_type)
#     print('Wall Type: {}'.format(wall_type_name))

# 2️⃣ Get User's Input (Create UI Form for Levels)
user_input = get_user_input()

new_base_level = user_input['base_level']
new_top_level  = user_input['top_level']
modify_base    = user_input['modify_base']
modify_top     = user_input['modify_top']

#🔓 Start Transaction
t = Transaction(doc, 'Modify Wall levels')
t.Start()

for wall in selected_walls:
    try:
        # 👀 Check if Element is Taken (WorkSharing)
        checkoutStatus = WorksharingUtils.GetCheckoutStatus(doc, wall.Id)
        if checkoutStatus == CheckoutStatus.OwnedByOtherUser:
            print('[{}]Wall is Taken by Another User.'.format(wall.Id))
            continue

        # 3️⃣ Calculate New Offsets for New Levels

        #🔎 Get All Parameters
        p_base_level  = wall.get_Parameter(BuiltInParameter.WALL_BASE_CONSTRAINT)
        p_base_offset = wall.get_Parameter(BuiltInParameter.WALL_BASE_OFFSET)
        p_top_level   = wall.get_Parameter(BuiltInParameter.WALL_HEIGHT_TYPE)
        p_top_offset  = wall.get_Parameter(BuiltInParameter.WALL_TOP_OFFSET)
        p_wall_height = wall.get_Parameter(BuiltInParameter.WALL_USER_HEIGHT_PARAM)

        #👉 Get values
        base_level    = doc.GetElement(p_base_level.AsElementId()) #type: Level
        base_offset   = p_base_offset.AsDouble()
        wall_height   = p_wall_height.AsDouble()

        #🧮 Calculate Elevations
        wall_base_elevation = base_level.Elevation + base_offset
        wall_top_elevation  = wall_base_elevation + wall_height


        # 4️⃣ Modify Base/Top Levels and offsets
        if modify_base:
            new_offset = wall_base_elevation - new_base_level.Elevation

            p_base_level.Set(new_base_level.Id)
            p_base_offset.Set(new_offset)

        if modify_top:
            new_offset = wall_top_elevation - new_top_level.Elevation

            p_top_level.Set(new_top_level.Id)
            p_top_offset.Set(new_offset)

    except:
        import traceback
        print(traceback.format_exc(), wall.Id)

t.Commit()