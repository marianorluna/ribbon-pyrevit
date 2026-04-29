# -*- coding: utf-8 -*-
__title__ = "Doors Concrete"
__doc__ = """Date    = 22.07.2023
_____________________________________________________________________
Description:
Tool to selected Doors in concrete walls.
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
from Snippets._selection import ISelectionFilter_Classes, ISelectionFilter_Categories
from Snippets._convert import convert_internal_units

import clr                                 
clr.AddReference("System")                 
from System.Collections.Generic import List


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
selected_doors = FilteredElementCollector(doc) \
                    .OfCategory(BuiltInCategory.OST_Doors) \
                    .WhereElementIsNotElementType() \
                    .ToElements()
# Ensure Rooms Selected
if not selected_doors:
    # # # print('There were no Rooms selected. Please Try Again.')
    # # # import sys
    # # # sys.exit()
    # 👀 Alternative to Exit script with an Alert.
    from pyrevit import forms
    forms.alert('There were no Doors selected. \nPlease Try Again', 
                exitscript = True)

# STEP 2: GET DOOR'S HOST
doors_concrete = List[ElementId]()
for door in selected_doors:
    if 'Concreto' in door.Host.Name:
        doors_concrete.Add(door.Id)
    else:
        continue

# STEP 3: SELECT DOORS IN CONCRETE WALLS
selection.SetElementIds(doors_concrete)