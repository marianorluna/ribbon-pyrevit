# -*- coding: utf-8 -*-
__title__ = "ISelectionFilter"
__doc__ = """Version = 1.0
Date    = 18.07.2024
_____________________________________________________________________
Description:
This is a button to filter only rooms elements.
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
class CustomFilter(ISelectionFilter):
    def AllowElement(self, element):
        if element.Category.Name == "Rooms":
            return True

# custom_filter = CustomFilter()
# selected_elements = selection.PickElementsByRectangle(custom_filter, "Select rooms")

# print(selected_elements)

class ISelectionFilter_Classes(ISelectionFilter):
    def __init__(self, allowed_types):
        """ ISelectionFilter made to filter with types
        :param allowed_types: list of allowed Types"""
        self.allowed_types = allowed_types
    
    def AllowElement(self, element):
        if type(element) in self.allowed_types:
            return True


# filter_classes = ISelectionFilter_Classes([Room, RoomTag])
# selected_elements = selection.PickObjects(ObjectType.Element, filter_classes)


class ISelectionFilter_Categories(ISelectionFilter):
    def __init__(self, allowed_categories):
        """ ISelectionFilter made to filter with categories
        :param allowed_categories: list of allowed Categories"""
        self.allowed_categories = allowed_categories
    
    def AllowElement(self, element):
        if element.Category.BuiltInCategory in self.allowed_categories:
            return True


filter_cats = ISelectionFilter_Categories([BuiltInCategory.OST_RoomTags])
selected_elements = selection.PickObjects(ObjectType.Element, filter_cats)
for ref in selected_elements:
    if len(selected_elements) > 0:
        el = doc.GetElement(ref)
        if el.Room:  # Verificar si el tag tiene una habitación asociada
            room = el.Room
            number = room.Number
            room_name = room.LookupParameter("Name").AsString()  # Nombre de la habitación

            print("Habitación {}: {}".format(number, room_name))
        else:
            print("¡Advertencia: RoomTag no asociado a una habitación!")
    else:
        import sys
        sys.exit()

forms.save_excel_file('etiquetas')

# ░█▄█░█▀█░▀█▀░█▀█
# ░█░█░█▀█░░█░░█░█
# ░▀░▀░▀░▀░▀▀▀░▀░▀ MAIN
# ==================================================


# filter_classes    = ISelectionFilter_Classes([Room, RoomTag])
# selected_elements = selection.PickObjects(ObjectType.Element, filter_classes)