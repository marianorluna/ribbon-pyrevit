# -*- coding: utf-8 -*-
__title__ = "Level Rooms"
__doc__ = """Date    = 22.07.2023
_____________________________________________________________________
Description:
Tool to Count selected Rooms for Level.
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
from collections import defaultdict


# ░█░█░█▀█░█▀▄░▀█▀░█▀█░█▀▄░█░░░█▀▀░█▀▀
# ░▀▄▀░█▀█░█▀▄░░█░░█▀█░█▀▄░█░░░█▀▀░▀▀█
# ░░▀░░▀░▀░▀░▀░▀▀▀░▀░▀░▀▀░░▀▀▀░▀▀▀░▀▀▀ VARIABLES
# ==================================================
uidoc     = __revit__.ActiveUIDocument
doc       = __revit__.ActiveUIDocument.Document

selection = uidoc.Selection # type: Selection
counts     = defaultdict(int)


# ░█▄█░█▀█░▀█▀░█▀█
# ░█░█░█▀█░░█░░█░█
# ░▀░▀░▀░▀░▀▀▀░▀░▀ MAIN
# ==================================================
# STEP 1: GET ROOMS

#1️⃣ GET SELECTED ROOMS
selected_rooms = FilteredElementCollector(doc) \
                    .OfCategory(BuiltInCategory.OST_Rooms) \
                    .WhereElementIsNotElementType() \
                    .ToElements()

#3️⃣ Ensure Rooms Selected
if not selected_rooms:
    # print('There were no Rooms selected. Please Try Again.')
    # import sys
    # sys.exit()

    # 👀 Alternative to Exit script with an Alert.
    from pyrevit import forms
    forms.alert('There were no Rooms selected. \nPlease Try Again', 
                exitscript = True)

# STEP 2: GET ASSOCIATED VALUES
# STEP 3: COUNT HOW MANY ROOMS ASSOCIATED WITH UNIQUE LEVEL

for room in selected_rooms:
    room_level_name         =  room.Level.Name
    counts[room_level_name] += 1

# STEP 4: PRINT RESULTS
for k,v in counts.items():
    print('Level {} has {} Rooms'.format(k, v))