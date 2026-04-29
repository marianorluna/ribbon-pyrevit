# -*- coding: utf-8 -*-
__title__ = "Instance and Type Params"
__doc__ = """Version = 1.0
Date    = 01.08.2024
_____________________________________________________________________
Description:
This is a button allows to read instance and type parameters.
_____________________________________________________________________
Author: Mariano Luna"""


# ░▀█▀░█▄█░█▀█░█▀█░█▀▄░▀█▀░█▀▀
# ░░█░░█░█░█▀▀░█░█░█▀▄░░█░░▀▀█
# ░▀▀▀░▀░▀░▀░░░▀▀▀░▀░▀░░▀░░▀▀▀ IMPORTS
# ==================================================
# Regular + Autodesk
from Autodesk.Revit.DB import *
from Autodesk.Revit.UI.Selection import ObjectType, Selection, ISelectionFilter

# pyRevit
from pyrevit import revit, forms

# .NET Imports
import clr
clr.AddReference("System")
from System.Collections.Generic import List

# Libraries
from Snippets._convert import convert_internal_units as convert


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


# ░█▀▀░█░█░█▀█░█▀▀░▀█▀░▀█▀░█▀█░█▀█░█▀▀
# ░█▀▀░█░█░█░█░█░░░░█░░░█░░█░█░█░█░▀▀█
# ░▀░░░▀▀▀░▀░▀░▀▀▀░░▀░░▀▀▀░▀▀▀░▀░▀░▀▀▀ FUNCTIONS
# ==================================================
def get_param_value(param):
    """Get a value from a Parameter based on its StorageType."""
    value = None
    if param.StorageType == StorageType.Double:
        value = param.AsDouble()
    elif param.StorageType == StorageType.ElementId:
        value = param.AsElementId()
    elif param.StorageType == StorageType.Integer:
        value = param.AsInteger()
    elif param.StorageType == StorageType.String:
        value = param.AsString()
    return value


# ░█▄█░█▀█░▀█▀░█▀█
# ░█░█░█▀█░░█░░█░█
# ░▀░▀░▀░▀░▀▀▀░▀░▀ MAIN
# ==================================================
# Pick Object
ref_picked_object = selection.PickObject(ObjectType.Element)
elem              = doc.GetElement(ref_picked_object)

#1️⃣ Get Instance Parameters
instance_params   = elem.Parameters

#2️⃣ Get Type Parameters
el_type_id        = elem.GetTypeId()
el_type           = doc.GetElement(el_type_id)
type_params       = el_type.Parameters

count1            = 0
count2            = 0

print('-'*100)
print('INSTANCE PARAMETERS')
print('-'*100)
for el in instance_params:
    print(el.Definition.Name)
    count1 += 1
print('-'*100)
print('Total: {}'.format(count1))
print('-'*100)
print('TYPE PARAMETERS')
print('-'*100)
for tel in type_params:
    print(tel.Definition.Name)
    count2 += 1
print('-'*100)
print('Total: {}'.format(count2))
print('-'*100)
print('TOTAL: {}'.format(count1 + count2))
print('-'*100)