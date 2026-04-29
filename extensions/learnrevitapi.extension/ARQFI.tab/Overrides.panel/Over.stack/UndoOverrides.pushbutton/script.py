# -*- coding: utf-8 -*-
__title__   = "Undo Overrides"
__doc__     = """Date    = 22.08.2024
_____________________________________________________________________
Description:

_____________________________________________________________________
Author: Mariano Luna"""

#⬇️ IMPORTS
from Autodesk.Revit.DB import *
from Autodesk.Revit.UI.Selection import ObjectType


#📦 VARIABLES
uidoc  = __revit__.ActiveUIDocument
doc    = __revit__.ActiveUIDocument.Document #type:Document


# 👉 PICK AN ELEMENT
ref_object = uidoc.Selection.PickObject(ObjectType.Element)
elem       = doc.GetElement(ref_object)

# Transaction 🔓
t = Transaction(doc, 'Clear Override Graphics')
t.Start()

override_settings = OverrideGraphicSettings()

active_view = doc.ActiveView
active_view.SetElementOverrides(elem.Id, override_settings)

t.Commit()