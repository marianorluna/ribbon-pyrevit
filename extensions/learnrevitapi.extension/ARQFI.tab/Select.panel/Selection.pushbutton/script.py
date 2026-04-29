# -*- coding: utf-8 -*-
__title__ = "Selection"
__doc__ = """Version = 1.0
Date    = 02.07.2024
_____________________________________________________________________
Description:
This is a button that provides different selection methods.
_____________________________________________________________________
Author: Mariano Luna"""
#__context__     = ["selection"]
#__highlight__   = "new" 


# ░▀█▀░█▄█░█▀█░█▀█░█▀▄░▀█▀░█▀▀
# ░░█░░█░█░█▀▀░█░█░█▀▄░░█░░▀▀█
# ░▀▀▀░▀░▀░▀░░░▀▀▀░▀░▀░░▀░░▀▀▀ IMPORTS
# ==================================================
# Regular + Autodesk
from Autodesk.Revit.DB import *
from Autodesk.Revit.DB.Architecture import Room
from Autodesk.Revit.UI.Selection import ObjectType, PickBoxStyle, Selection

# pyRevit
from pyrevit import revit, forms

# .NET Imports
import clr
clr.AddReference("System")
from System.Collections.Generic import List


# ░█░█░█▀█░█▀▄░▀█▀░█▀█░█▀▄░█░░░█▀▀░█▀▀
# ░▀▄▀░█▀█░█▀▄░░█░░█▀█░█▀▄░█░░░█▀▀░▀▀█
# ░░▀░░▀░▀░▀░▀░▀▀▀░▀░▀░▀▀░░▀▀▀░▀▀▀░▀▀▀ VARIABLES
# ==================================================
doc       = __revit__.ActiveUIDocument.Document
uidoc     = __revit__.ActiveUIDocument
app       = __revit__.Application
selection = uidoc.Selection # type: Selection


# ░█▄█░█▀█░▀█▀░█▀█
# ░█░█░█▀█░░█░░█░█
# ░▀░▀░▀░▀░▀▀▀░▀░▀ MAIN
# ==================================================
# if __name__ == '__main__':
#     # START CODE HERE
#     print('Template has been developed by Mariano Luna.')

### 1. Get Selected Elements ###

# selected_elements = selection.GetElementIds()

# for e_id in selected_elements:
#     print(e_id)

#     # Convert ElementId to Element
#     e = doc.GetElement(e_id)
#     print(e, e.Category.Name)

#     # Filter Selection
#     if type(e) not in [Wall, Floor]:
#         print('Wrong Element: {}'.format(e))
#     else:
#         print('Wall/Floor: {}'.format(e))

### 2. Pick Elements by Rectangle ###

# selected_elements = selection.PickElementsByRectangle()
# print(selected_elements)

### 3. Pick Object ###

# ref_picked_object = selection.PickObject(ObjectType.Element)
# picked_object = doc.GetElement(ref_picked_object)
# print(picked_object)

### 4. Pick Objects (multiple) ###

ref_picked_objects = selection.PickObjects(ObjectType.Element)
picked_objects     = [doc.GetElement(ref) for ref in ref_picked_objects]
# # this is same that:
# # picked_objects = []
# # for ref in ref_picked_objects:
# #   e = doc.GetElement(ref)
# #   picked_objects.append(e)
for el in picked_objects:
    print (el)

### 5. Pick Point (get coordinates in feet) ###

# selected_pt = selection.PickPoint()
# print(selected_pt, type(selected_pt))

### 6. Pickbox ###

# picked_box = selection.PickBox(PickBoxStyle.Directional)
# print(picked_box)
# print(picked_box.Min) #Bottom Left
# print(picked_box.Max) #Top Right  

### 7. Set Selection in Revit UI ###

# new_selection = List[ElementId]()
# new_selection.Add(ElementId(167402))
# new_selection.Add(ElementId(167374))
# new_selection.Add(ElementId(167387))
# new_selection.Add(ElementId(167389))

# selection.SetElementIds(new_selection)