# -*- coding: utf-8 -*-
__title__ = "Rename Sheets"
__doc__ = """Version = 1.0
Date    = 27.07.2024
_____________________________________________________________________
Description:
This is a button that allows you to rename sheets.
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
from Autodesk.Revit.UI import DockablePanes, DockablePane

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
selected_sheets    = [el for el in selected_elements if el.Category.BuiltInCategory == BuiltInCategory.OST_Sheets]

if not selected_sheets:
    selected_sheets = forms.select_sheets()

    if not selected_sheets:
        forms.alert('There were no Sheet selected. \n'
                    'Please Try Again.', exitscript=True)

# print(selected_sheets)

# 2️⃣ GET USER INPUT - Temp
# number  = ""
# name    = ""

# https://revitpythonwrapper.readthedocs.io/en/latest/ui/forms.html#flexform
from rpw.ui.forms import (FlexForm, Label, TextBox, Separator, Button)
components =   [Label('Prefix Number:'),  TextBox('pre_number'),
                Label('Find Number:'),    TextBox('find_number'),
                Label('Number:'),         TextBox('number'),
                Label('Replace Number:'), TextBox('rep_number'),
                Label('Suffix Number:'),  TextBox('suf_number'),
                Separator(),
                Label('Prefix:'),         TextBox('prefix'),
                Label('Find:'),           TextBox('find'),
                Label('Name:'),           TextBox('name'),
                Label('Replace:'),        TextBox('replace'),
                Label('Suffix:'),         TextBox('suffix'),
                Separator(),              Button('Rename Views')]

form = FlexForm('Rename Sheets', components)
form.show()

user_inputs = form.values
pre_number  = user_inputs['pre_number']
find_number = user_inputs['find_number']
rep_number  = user_inputs['rep_number']
number      = user_inputs['number']
suf_number  = user_inputs['suf_number']
prefix      = user_inputs['prefix']
find        = user_inputs['find']
replace     = user_inputs['replace']
name        = user_inputs['name']
suffix      = user_inputs['suffix']

for sheet in selected_sheets:
    # 3️⃣ CHANGES
    # NEW NUMBER
    current_number = sheet.SheetNumber
    new_number = pre_number + number + sheet.SheetNumber.replace(find_number, rep_number) + suf_number
    # NEW NAME
    current_name = sheet.Name
    new_name = prefix + name + sheet.Name.replace(find, replace) + suffix

    # 4️⃣ RENAME SHEETS (unique sheet number)
    
    with Transaction(doc, __title__) as t:
        t.Start()
        for i in range(20):
            try:
                project_browser_id = DockablePanes.BuiltInDockablePanes.ProjectBrowser
                project_browser    = DockablePane(project_browser_id)
                project_browser.Hide()

                sheet.Name        = new_name
                sheet.SheetNumber = new_number

                project_browser.Show()
                
                print("{}.{} -> {}.{}".format(current_number, current_name, new_number, new_name))
                break
            except:
                new_number += "*"
        t.Commit()