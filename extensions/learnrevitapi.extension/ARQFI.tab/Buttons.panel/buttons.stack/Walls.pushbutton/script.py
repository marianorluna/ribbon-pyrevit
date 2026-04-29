# -*- coding: utf-8 -*-
__title__ = "Wall Creator"
__doc__ = """Version = 1.0
Date    = 24.06.2024
_____________________________________________________________________
Description:
This is a buttons than create a default wall.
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
    def CreateWallUsingCurve(document, level):
        start    = XYZ(0, 0, 0)
        end      = XYZ(3.28084, 3.28084, 0)
        geomLine = Line.CreateBound(start, end)

        return Wall.Create(document, geomLine, level.Id, True)
    
    random_level = FilteredElementCollector(doc)\
                    .OfClass(Level)\
                    .WhereElementIsNotElementType()\
                    .FirstElement()

    t = Transaction(doc, 'Create wall')

    t.Start()  # <- Transaction Start 🔓
    
    CreateWallUsingCurve(doc, random_level)
    
    t.Commit()  # <- Transaction End 🔒

    # Notify user that script is complete.
    print('-' * 50)
    print('Script is finished.')
    print('-' * 50)