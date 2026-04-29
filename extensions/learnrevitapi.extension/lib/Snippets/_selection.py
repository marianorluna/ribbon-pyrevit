# -*- coding: utf-8 -*-

# Imports
from Autodesk.Revit.DB import *
from Autodesk.Revit.UI.Selection import ObjectType, Selection, ISelectionFilter

# Variables
uidoc = __revit__.ActiveUIDocument
doc   = __revit__.ActiveUIDocument.Document
selection = uidoc.Selection # type: Selection

# Functions
def get_selected_elements(uidoc=uidoc, filter_types=None, filter_cats=None):
    #type(UIDocument, list, list) -> list
    """Function to get selected elements in Revit UI.
    :param uidoc:        We need to provide uidoc if you want to jump between projects!
    :param filter_types: Option to filter elements by Type
    :param filter_cats:  Option to filter elements by BuiltInCategory
    :return: list of selected elements (Filtered optionally)

    e.g.
    walls_floors = get_selected_elements_(filter_types=[Wall, Floor])
    windows_doors = get_selected_elements_(filter_cats=[BuiltInCategory.OST_Windows, BuiltInCategory.OST_Doors])"""

    selected_el_ids = uidoc.Selection.GetElementIds()
    selected_elems = [doc.GetElement(e_id) for e_id in selected_el_ids]

    if not filter_types and not filter_cats:
        return selected_elems

    elif filter_types:
        return [el for el in selected_elems if type(el) in filter_types]

    elif filter_cats:
        return [el for el in selected_elems if el.Category.BuiltInCategory in filter_cats]
    
# ISelectionFilter
class ISelectionFilter_Classes(ISelectionFilter):
    def __init__(self, allowed_types):
        """ ISelectionFilter made to filter with types
        :param allowed_types: list of allowed Types
        e.g.:
            filter_types    = ISelectionFilter_Classes([Room, RoomTag])
            selected_elements_ = selection.PickObjects(ObjectType.Element, filter_types)
        """
        self.allowed_types = allowed_types

    def AllowElement(self, element):
        if type(element) in self.allowed_types:
            return True

class ISelectionFilter_Categories(ISelectionFilter):
    def __init__(self, allowed_categories):
        """ ISelectionFilter made to filter with categories
        :param allowed_types: list of allowed Categories
        e.g.:
            filter_cats       = ISelectionFilter_Categories([BuiltInCategory.OST_Walls])
            selected_elements = selection.PickObjects(ObjectType.Element, filter_cats)
        """
        self.allowed_categories = allowed_categories

    def AllowElement(self, element):
        if element.Category.BuiltInCategory in self.allowed_categories:
            return True