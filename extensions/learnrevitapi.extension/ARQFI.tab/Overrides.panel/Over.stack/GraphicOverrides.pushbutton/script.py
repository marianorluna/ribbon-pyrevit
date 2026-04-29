# -*- coding: utf-8 -*-
__title__   = "Graphics Overrides"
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

#🖌️ Create Override Settings
override_settings = OverrideGraphicSettings()

#🟠 Define Color
color = Color(255,200,0)

#🧱 GET FILL PATTERNS
all_patterns  = FilteredElementCollector(doc).OfClass(FillPatternElement).ToElements()
solid_pattern = [i for i in all_patterns if i.GetFillPattern().IsSolidFill][0]

#➖ GET LINE PATTERNS AND WEIGHT
line_patterns       = FilteredElementCollector(doc).OfClass(LinePatternElement).ToElements()
random_line_pattern = line_patterns[0]
lineweight          = 5


#⚙️ Modify Override Settings (COLOR, COLOR PATTERN, LINE PATTERN, LINEWEIGHT)
override_settings.SetSurfaceForegroundPatternId(solid_pattern.Id)
override_settings.SetSurfaceForegroundPatternColor(color)
override_settings.SetProjectionLinePatternId(random_line_pattern.Id)
override_settings.SetProjectionLineColor(color)
override_settings.SetProjectionLineWeight(lineweight)

#👀 More Settings
override_settings.SetSurfaceTransparency(45)
override_settings.SetHalftone(True)

# Transaction 🔓
t = Transaction(doc, 'Override Graphics')
t.Start()

active_view = doc.ActiveView
active_view.SetElementOverrides(elem.Id, override_settings)

t.Commit()

# #🧬 FUNCTION
# def pick_el():
#     ref_object = uidoc.Selection.PickObject(ObjectType.Element)
#     return doc.GetElement(ref_object)

# #📦 Variables
# active_view = doc.ActiveView
# main_el  = pick_el()

# #🎨 Override Settings
# while True:
#     try:
#         # Transaction 🔓
#         t = Transaction(doc, 'Clear Override Graphics')
#         t.Start()
#         match_el = pick_el()
#         overrides = active_view.GetElementOverrides(main_el.Id)
#         active_view.SetElementOverrides(match_el.Id, overrides)
#         t.Commit()

#     except:
#         t.RollBack()
#         break