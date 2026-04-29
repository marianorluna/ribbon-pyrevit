# -*- coding: utf-8 -*-
__title__ = "Get Elements x Level"
__doc__   = """Date    = 13.08.2024
_____________________________________________________________________
Description:
Tool: Get dependant elements to selected levels by using Transaction.RollBack()
You will see how to use transactions by thinking outside of the box.
_____________________________________________________________________
Author: Mariano Luna"""

#⬇IMPORTS
from Autodesk.Revit.DB import *
from pyrevit           import forms

#📦 VARIABLES
uidoc = __revit__.ActiveUIDocument
doc   = __revit__.ActiveUIDocument.Document

all_levels = FilteredElementCollector(doc)\
                .OfCategory(BuiltInCategory.OST_Levels)\
                .WhereElementIsNotElementType()\
                .ToElements()

#MAIN

#1️⃣ Select Levels
selected_levels = forms.SelectFromList.show(all_levels,
                                multiselect=True,
                                name_attr='Name',
                                button_name='Select Levels')


#2️⃣ Attempt to Delete Selected Level to get a list of Dependant Elements.
for level in selected_levels:
    print(level)

    t = Transaction(doc, 'temp')
    t.Start()
    element_ids = doc.Delete(level.Id)
    
    #3️⃣ RollBack so level is not deleted!
    t.RollBack()

    #4️⃣ Convert to Elements
    elements = [doc.GetElement(e_id) for e_id in element_ids]
    
    #5️⃣ Print Unique Types
    unique_types = {type(el) for el in elements}
    print('{} has {} Dependant Elements.'.format(level.Name, len(elements)))
    print('It includes {} unique Types'.format(len(unique_types)))
    for typ in unique_types:
        print(typ)