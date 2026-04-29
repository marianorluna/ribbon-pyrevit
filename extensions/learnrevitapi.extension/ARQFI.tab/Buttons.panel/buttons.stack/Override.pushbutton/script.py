# -*- coding: utf-8 -*-
__title__ = "Override Selection"
__doc__ = """Version = 1.0
Date    = 24.06.2024
_____________________________________________________________________
Description:
This is a buttons than override lines of element selection.
_____________________________________________________________________
Author: Mariano Luna"""


# ░▀█▀░█▄█░█▀█░█▀█░█▀▄░▀█▀░█▀▀
# ░░█░░█░█░█▀▀░█░█░█▀▄░░█░░▀▀█
# ░▀▀▀░▀░▀░▀░░░▀▀▀░▀░▀░░▀░░▀▀▀ IMPORTS
# ==================================================
# Regular + Autodesk
from Autodesk.Revit.DB import *
from Autodesk.Revit.UI.Selection import ObjectType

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
    def ElementOverride():
        id = uidoc.Selection.PickObject(ObjectType.Element,"Select an element").ElementId

        ogs = OverrideGraphicSettings()
        ogs.SetProjectionLineColor(Color(50,250,100))

        with Transaction(doc, 'Override Selection') as t:
            t.Start()  # <- Transaction Start 🔓
            doc.ActiveView.SetElementOverrides(id, ogs)
            t.Commit()  # <- Transaction End 🔒
    
    ElementOverride()