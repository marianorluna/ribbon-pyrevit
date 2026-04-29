# -*- coding: utf-8 -*-
__title__ = "ARQFI Dynamo Template"
__doc__ = """Version = 1.0
Date    = 20.06.2024
_____________________________________________________________________
Description:
This is a template file for Dynamo Scripts.
_____________________________________________________________________
Author: Mariano Luna"""


# ░▀█▀░█▄█░█▀█░█▀█░█▀▄░▀█▀░█▀▀
# ░░█░░█░█░█▀▀░█░█░█▀▄░░█░░▀▀█
# ░▀▀▀░▀░▀░▀░░░▀▀▀░▀░▀░░▀░░▀▀▀ IMPORTS
# ==================================================
from Autodesk.Revit.DB import *
from Autodesk.Revit.DB.Structure import *
from Autodesk.Revit.UI import *

import clr
clr.AddReference('System')
# from System.Collections.Generic import List


# ░█░█░█▀█░█▀▄░▀█▀░█▀█░█▀▄░█░░░█▀▀░█▀▀
# ░▀▄▀░█▀█░█▀▄░░█░░█▀█░█▀▄░█░░░█▀▀░▀▀█
# ░░▀░░▀░▀░▀░▀░▀▀▀░▀░▀░▀▀░░▀▀▀░▀▀▀░▀▀▀ VARIABLES
# ==================================================
uidoc = __revit__.ActiveUIDocument
doc   = __revit__.ActiveUIDocument.Document

#1️⃣ Create Empty List and Add Items
# empty_list = List[ElementId]()
# empty_list.Add(element_A.Id)
# empty_list.Add(element_B.Id)

#2️⃣ Convert python list in .NET List
# python_list_ids = [element_A.Id, element_B.Id]
# List_el_ids     = List[ElementId](python_list_ids)


# ░█▄█░█▀█░▀█▀░█▀█
# ░█░█░█▀█░░█░░█░█
# ░▀░▀░▀░▀░▀▀▀░▀░▀ MAIN
# ==================================================
t = Transaction(doc, 'Change Name')

t.Start()
# CHANGES HERE
t.Commit()

with Transaction(doc, 'change') as t:
    t.Start()
    # CHANGES HERE
    t.Commit()

OUT = 'Script is finished.'


# ░█▀█░█▀█░▀█▀░▀█▀░█▀▀░█░█
# ░█░█░█░█░░█░░░█░░█▀▀░░█░
# ░▀░▀░▀▀▀░░▀░░▀▀▀░▀░░░░▀░ NOTIFY
# ==================================================
print('-' * 50)
print('Script is finished.')
print('Dynamo Template has been developed by Mariano Luna.')