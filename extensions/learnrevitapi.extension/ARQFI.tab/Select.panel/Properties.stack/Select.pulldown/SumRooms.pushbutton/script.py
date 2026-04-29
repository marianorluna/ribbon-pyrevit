# -*- coding: utf-8 -*-
__title__ = "Sum Rooms"
__doc__ = """Date    = 21.07.2023
_____________________________________________________________________
Description:
Tool to Sum selected Rooms.
If no rooms selected, you will be asked to select them.
_____________________________________________________________________
Author: Mariano Luna"""


# ░▀█▀░█▄█░█▀█░█▀█░█▀▄░▀█▀░█▀▀
# ░░█░░█░█░█▀▀░█░█░█▀▄░░█░░▀▀█
# ░▀▀▀░▀░▀░▀░░░▀▀▀░▀░▀░░▀░░▀▀▀ IMPORTS
# ==================================================
from Autodesk.Revit.DB import *
from Autodesk.Revit.DB.Architecture import Room
from Autodesk.Revit.UI.Selection import (ObjectType,          
                                        PickBoxStyle,
                                        Selection)
#📥 Custom Import
from Snippets._selection import ISelectionFilter_Classes
from Snippets._convert import convert_internal_units


# ░█░█░█▀█░█▀▄░▀█▀░█▀█░█▀▄░█░░░█▀▀░█▀▀
# ░▀▄▀░█▀█░█▀▄░░█░░█▀█░█▀▄░█░░░█▀▀░▀▀█
# ░░▀░░▀░▀░▀░▀░▀▀▀░▀░▀░▀▀░░▀▀▀░▀▀▀░▀▀▀ VARIABLES
# ==================================================
uidoc = __revit__.ActiveUIDocument
doc   = __revit__.ActiveUIDocument.Document

selection = uidoc.Selection # type: Selection


# ░█▄█░█▀█░▀█▀░█▀█
# ░█░█░█▀█░░█░░█░█
# ░▀░▀░▀░▀░▀▀▀░▀░▀ MAIN
# ==================================================
# STEP 1: GET ROOMS

#1️⃣ GET SELECTED ROOMS
selected_elements = [doc.GetElement(e_id) for e_id in selection.GetElementIds()]
selected_rooms    = [el for el in selected_elements if type(el) == Room]

#2️⃣ Pick Rooms if none selected
if not selected_rooms:
    filter_types     = ISelectionFilter_Classes([Room])
    ref_picked_rooms = selection.PickObjects(ObjectType.Element, filter_types)
    selected_rooms   = [doc.GetElement(ref) for ref in ref_picked_rooms]

#3️⃣ Ensure Rooms Selected
if not selected_rooms:
    # print('There were no Rooms selected. Please Try Again.')
    # import sys
    # sys.exit()

    # 👀 Alternative to Exit script with an Alert.
    from pyrevit import forms
    forms.alert('There were no Rooms selected. \nPlease Try Again', 
                exitscript = True)

# STEP 2: GET VALUES

total = 0
total_b = 0
for room in selected_rooms:
    room_name       = room.get_Parameter(BuiltInParameter.ROOM_NAME).AsString()
    area_m2         = convert_internal_units(room.Area, get_internal=False, units='m2')
    area_m2_rounded = round(area_m2, 2)
    
    total           += area_m2_rounded
    print("{}: {}m²".format(room_name, area_m2_rounded))

# STEP 3: CALCULATE SUMS

# PRINT RESULTS
print('-'*20)
print("Total: {}m²".format(total))
print('Selected {} Rooms.'.format(len(selected_rooms)))