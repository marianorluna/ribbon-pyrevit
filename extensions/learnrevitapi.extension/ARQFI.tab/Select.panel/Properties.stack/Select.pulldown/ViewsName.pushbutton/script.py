# -*- coding: utf-8 -*-
__title__ = "Rename Views"
__doc__ = """Version = 1.0
Date    = 27.07.2024
_____________________________________________________________________
Description:
This is a button that allows you to rename views.
_____________________________________________________________________
Author: Mariano Luna"""


# ░▀█▀░█▄█░█▀█░█▀█░█▀▄░▀█▀░█▀▀
# ░░█░░█░█░█▀▀░█░█░█▀▄░░█░░▀▀█
# ░▀▀▀░▀░▀░▀░░░▀▀▀░▀░▀░░▀░░▀▀▀ IMPORTS
# ==================================================
# Regular + Autodesk
from Autodesk.Revit.DB import *
from Autodesk.Revit.DB.Architecture import Room, RoomTag
from Autodesk.Revit.UI.Selection import ObjectType, Selection, ISelectionFilter
from Autodesk.Revit.DB import ForgeTypeId

# pyRevit
from pyrevit import revit, forms

# .NET Imports
import clr
clr.AddReference("System")
from System.Collections.Generic import List

# Libraries
from Snippets._convert import convert_internal_units as convert
from Snippets._selection import get_selected_elements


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



# ░█▄█░█▀█░▀█▀░█▀█
# ░█░█░█▀█░░█░░█░█
# ░▀░▀░▀░▀░▀▀▀░▀░▀ MAIN
# ==================================================
# 1️⃣ GET VIEWS
selected_elements = get_selected_elements()
selected_views    = [el for el in selected_elements if issubclass(type(el), View)]

if not selected_views:
    selected_views = forms.select_views()

    if not selected_views:
        forms.alert('There were no Views selected. \n'
                    'Please Try Again.', exitscript=True)

# 2️⃣ GET USER INPUT - Temp
# prefix  = ""
# find    = "B"
# replace = "A"
# suffix  = ""

# https://revitpythonwrapper.readthedocs.io/en/latest/ui/forms.html#flexform
from rpw.ui.forms import (FlexForm, Label, TextBox, Separator, Button)
components =   [Label('Prefix:'),  TextBox('prefix'),
                Label('Find:'),    TextBox('find'),
                Label('Replace:'), TextBox('replace'),
                Label('Suffix:'),  TextBox('suffix'),
                Separator(),       Button('Rename Views')]

form = FlexForm('Rename Views', components)
form.show()

user_inputs = form.values           #type: dict
prefix  = user_inputs['prefix']
find    = user_inputs['find']
replace = user_inputs['replace']
suffix  = user_inputs['suffix']

for view in selected_views:
    # 3️⃣ NEW NAME
    current_name = view.Name
    new_name = prefix + view.Name.replace(find, replace) + suffix

    # 4️⃣ RENAME VIEWS (unique view names)
    with Transaction(doc, __title__) as t:
        t.Start()
        for i in range(20):
            try:
                view.Name = new_name
                print("{} -> {}".format(current_name, new_name))
                break
            except:
                new_name += "*"
        t.Commit()