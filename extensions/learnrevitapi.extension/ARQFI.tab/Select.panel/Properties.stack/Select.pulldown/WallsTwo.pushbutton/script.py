# -*- coding: utf-8 -*-
__title__ = "Walls 2m"
__doc__ = """Version = 1.0
Date    = 29.07.2024
_____________________________________________________________________
Description:
This is a button that ONLY pick Wall with Height 
between 1-2 meters and 'Beton' in Type Name
_____________________________________________________________________
Author: Mariano Luna"""


# ░▀█▀░█▄█░█▀█░█▀█░█▀▄░▀█▀░█▀▀
# ░░█░░█░█░█▀▀░█░█░█▀▄░░█░░▀▀█
# ░▀▀▀░▀░▀░▀░░░▀▀▀░▀░▀░░▀░░▀▀▀ IMPORTS
# ==================================================
# Regular + Autodesk
from Autodesk.Revit.DB import *
from Autodesk.Revit.UI.Selection import ObjectType, Selection, ISelectionFilter

# .NET Imports
import clr
clr.AddReference("System")
from System.Collections.Generic import List

# Libraries
from Snippets._convert import convert_internal_units


# ░█░█░█▀█░█▀▄░▀█▀░█▀█░█▀▄░█░░░█▀▀░█▀▀
# ░▀▄▀░█▀█░█▀▄░░█░░█▀█░█▀▄░█░░░█▀▀░▀▀█
# ░░▀░░▀░▀░▀░▀░▀▀▀░▀░▀░▀▀░░▀▀▀░▀▀▀░▀▀▀ VARIABLES
# ==================================================
doc       = __revit__.ActiveUIDocument.Document
uidoc     = __revit__.ActiveUIDocument
app       = __revit__.Application
selection = uidoc.Selection # type: Selection


# ░█▀▀░█░░░█▀█░█▀▀░█▀▀
# ░█░░░█░░░█▀█░▀▀█░▀▀█
# ░▀▀▀░▀▀▀░▀░▀░▀▀▀░▀▀▀ CLASS
# ==================================================
#🔻 Define ISelectionFilter
class WallSelectionFilter(ISelectionFilter):
    def AllowElement(self, element):
        if type(element) == Wall:
            #⏹️ Get Type Name
            type_name = element.get_Parameter(BuiltInParameter.ELEM_TYPE_PARAM).AsValueString()

            #⏹️ Get Height
            height_ft = element.get_Parameter(BuiltInParameter.WALL_USER_HEIGHT_PARAM).AsDouble()
            height_m = convert_internal_units(height_ft, get_internal=False, units='m')

            #🔎 Check height and type_name
            if 1 <= height_m <= 2 and '2M' in type_name:
                return True


# ░█▄█░█▀█░▀█▀░█▀█
# ░█░█░█▀█░░█░░█░█
# ░▀░▀░▀░▀░▀▀▀░▀░▀ MAIN
# ==================================================
# 🎯 Pick a Wall matching criteria
ref_wall = uidoc.Selection.PickObject(  ObjectType.Element,
                                        WallSelectionFilter(),
                                        "Select a wall")
wall = doc.GetElement(ref_wall)