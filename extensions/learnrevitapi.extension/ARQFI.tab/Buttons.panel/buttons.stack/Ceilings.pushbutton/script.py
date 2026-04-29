# -*- coding: utf-8 -*-
__title__ = "Ceiling Creator"
__doc__ = """Version = 1.0
Date    = 24.06.2024
_____________________________________________________________________
Description:
This is a buttons than create a default ceiling.
_____________________________________________________________________
Author: Mariano Luna"""


# ░▀█▀░█▄█░█▀█░█▀█░█▀▄░▀█▀░█▀▀
# ░░█░░█░█░█▀▀░█░█░█▀▄░░█░░▀▀█
# ░▀▀▀░▀░▀░▀░░░▀▀▀░▀░▀░░▀░░▀▀▀ IMPORTS
# ==================================================
# Regular + Autodesk
from Autodesk.Revit.DB import *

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
doc   = __revit__.ActiveUIDocument.Document
uidoc = __revit__.ActiveUIDocument
app   = __revit__.Application


# ░█▄█░█▀█░▀█▀░█▀█
# ░█░█░█▀█░░█░░█░█
# ░▀░▀░▀░▀░▀▀▀░▀░▀ MAIN
# ==================================================
if __name__ == '__main__':
    # START CODE HERE
    def CreateCeilingAtElevation(doc, level, elevation):
        # It creates 4 points
        # Use these points for creating Lines
        # Add this lines to CurveLoop()
        # Gets default Ceiling Type
        # Create a Ceiling

        first    = XYZ(0, 0, 0)
        second   = XYZ(3.28084, 0, 0)
        third    = XYZ(3.28084, 3.28084, 0)
        fourth   = XYZ(0, 3.28084, 0)

        profile  = CurveLoop()
        profile.Append(Line.CreateBound(first, second))
        profile.Append(Line.CreateBound(second, third))
        profile.Append(Line.CreateBound(third, fourth))
        profile.Append(Line.CreateBound(fourth, first))

        list_curve_loops = List[CurveLoop]()
        list_curve_loops.Add(profile)
        
        ceil_type_id = doc.GetDefaultElementTypeId(ElementTypeGroup.CeilingType)

        ceiling = Ceiling.Create(doc, 
                                list_curve_loops, 
                                ceil_type_id, 
                                level.Id)
        
        param = ceiling.get_Parameter(BuiltInParameter.CEILING_HEIGHTABOVELEVEL_PARAM)
        param.Set(elevation)

        return ceiling
    
    random_level = FilteredElementCollector(doc)\
                    .OfClass(Level)\
                    .WhereElementIsNotElementType()\
                    .FirstElement()
    
    elevation = 9.84252

    t = Transaction(doc, 'Create ceiling')

    t.Start()  # <- Transaction Start 🔓
    
    CreateCeilingAtElevation(doc, random_level, elevation)
    
    t.Commit()  # <- Transaction End 🔒

    # Notify user that script is complete.
    print('-' * 50)
    print('Script is finished.')
    print('-' * 50)