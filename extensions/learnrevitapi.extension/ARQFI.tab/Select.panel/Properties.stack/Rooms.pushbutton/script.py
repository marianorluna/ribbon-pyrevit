# -*- coding: utf-8 -*-
__title__ = "Room Properties"
__doc__ = """Version = 1.0
Date    = 14.07.2024
_____________________________________________________________________
Description:
This is a button get rooms' properties selected.
_____________________________________________________________________
Author: Mariano Luna"""


# ░▀█▀░█▄█░█▀█░█▀█░█▀▄░▀█▀░█▀▀
# ░░█░░█░█░█▀▀░█░█░█▀▄░░█░░▀▀█
# ░▀▀▀░▀░▀░▀░░░▀▀▀░▀░▀░░▀░░▀▀▀ IMPORTS
# ==================================================
# Regular + Autodesk
from Autodesk.Revit.DB import *
from Autodesk.Revit.DB.Architecture import Room
from Autodesk.Revit.UI.Selection import ObjectType, Selection
from Autodesk.Revit.DB import ForgeTypeId

# pyRevit
from pyrevit import revit, forms

# .NET Imports
import clr
clr.AddReference("System")
from System.Collections.Generic import List

# Libraries
from Snippets._convert import convert_internal_units as convert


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
#👉 Pick an Element
ref  = selection.PickObject(ObjectType.Element)
elem = doc.GetElement(ref) 

#🔎 Check if that's a Room
if type(elem) != Room:
    print("This is not a Room selected. Please Try Again.")
    import sys
    sys.exit()

#🔎 Room variables
level_id = elem.LevelId
level    = doc.GetElement(level_id)
group    = "None" if elem.GroupId == ElementId(-1) else elem.GroupId

# Get Special Properties like .Name
room_name  = elem.get_Parameter(BuiltInParameter.ROOM_NAME).AsString() # Option A (Just RoomName)
room_name_ = Element.Name.GetValue(elem)
# room_cat   = Element.Category.GetValue(elem)

# Boundary Segments
opts              = SpatialElementBoundaryOptions()
boundary_segments = elem.GetBoundarySegments(opts)

# Builtin Category
# elem.GetBuiltInCategory

#📰 Print statements
print("Name: {}             ".format(room_name))
print("ElementId: {}        ".format(elem.Id))
print("GroupId: {}          ".format(group))
print("CategoryName: {}     ".format(elem.Category.Name))
#print("BuiltInCategory: {}  ".format(elem.Category.Id))
print("Level: {}            ".format(level.Name))
print("XYZ: {}              ".format(elem.Location.Point))
print("Area: {}sqf          ".format(elem.Area))
print("Area: {}m2           ".format(round(convert(elem.Area, False, 'm2'), 2)))
print("Number: {}           ".format(elem.Number))
print("Perimeter: {}feet    ".format(elem.Perimeter))
print("Perimeter: {}m       ".format(round(convert(elem.Perimeter, False, 'm'), 2)))
print("GUID: {}             ".format(elem.UniqueId))
print('='*51)
print("Boundary Segments: {}".format(boundary_segments))

# class CustomFilter(ISelectionFilter):

#     def AllowElement(self, element):
#         if element.Category.Id == ElementId(BuiltInCategory.OST_Rooms):
#             return True