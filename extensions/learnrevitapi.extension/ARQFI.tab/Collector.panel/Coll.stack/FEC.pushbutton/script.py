# -*- coding: utf-8 -*-
__title__ = "FEC Views"
__doc__   = """Date    = 14.08.2024
_____________________________________________________________________
Description:
Tool: Filter Element Collector.
_____________________________________________________________________
Author: Mariano Luna"""


# ░▀█▀░█▄█░█▀█░█▀█░█▀▄░▀█▀░█▀▀
# ░░█░░█░█░█▀▀░█░█░█▀▄░░█░░▀▀█
# ░▀▀▀░▀░▀░▀░░░▀▀▀░▀░▀░░▀░░▀▀▀ IMPORTS
# ==================================================
from Autodesk.Revit.DB import *
from pyrevit           import forms, script


# ░█░█░█▀█░█▀▄░▀█▀░█▀█░█▀▄░█░░░█▀▀░█▀▀
# ░▀▄▀░█▀█░█▀▄░░█░░█▀█░█▀▄░█░░░█▀▀░▀▀█
# ░░▀░░▀░▀░▀░▀░▀▀▀░▀░▀░▀▀░░▀▀▀░▀▀▀░▀▀▀ VARIABLES
# ==================================================
uidoc      = __revit__.ActiveUIDocument
doc        = __revit__.ActiveUIDocument.Document
all_levels = FilteredElementCollector(doc)\
                .OfCategory(BuiltInCategory.OST_Levels)\
                .WhereElementIsNotElementType()\
                .ToElements()


# ░█▄█░█▀█░▀█▀░█▀█
# ░█░█░█▀█░░█░░█░█
# ░▀░▀░▀░▀░▀▀▀░▀░▀ MAIN
# ==================================================
# IS PREFER TO USE OFCATEGORY, BECAUSE IT WILL EXCLUDE SCHEDULES
# all_views  = FilteredElementCollector(doc)\
#               .OfCategory(BuiltInCategory.OST_Views)\
#               .WhereElementIsNotElementType()\
#               .ToElements()

# views_3D = FilteredElementCollector(doc).OfClass(View3D).ToElements()

# views_3D_= [view for view in all_views if view.ViewType == ViewType.ThreeD]
# views_el_= [view for view in all_views if view.ViewType == ViewType.Elevation]
# views_sc_= [view for view in all_views if view.ViewType == ViewType.Section]

# print('List Comprehension: {} Elements'.format(len(views_3D_)))
# print('OfClass: {} Elements'.format(len(views_3D)))

# all_view_templates = [view for view in all_views if view.IsTemplate]
# no_view_templates  = [view for view in all_views if not view.IsTemplate]


# VIEW TEMPLATES
# all_views  = FilteredElementCollector(doc)\
#               .OfCategory(BuiltInCategory.OST_Views)\
#               .WhereElementIsNotElementType()\
#               .ToElements()
            
# all_view_templates = [view for view in all_views if view.IsTemplate]
# no_view_templates  = [view for view in all_views if not view.IsTemplate]


views_ = FilteredElementCollector(doc).OfClass(View).ToElements()

data = []
for view in views_:
    typ       = str(type(view)).replace('<type','')
    view_type = str(view.ViewType)
    cat       = str(view.Category.BuiltInCategory) if view.Category else 'N/A'
    data.append([typ, view_type, cat])

output = script.get_output()

output.print_table(
    table_data = data,
    title = 'Views Overview',
    columns=['Type', 'ViewType', 'Built-In Category']
)