# -*- coding: utf-8 -*-
__title__ = "Material CompoundSTR"
__doc__   = """Date    = 14.08.2024
_____________________________________________________________________
Description:
Tool: Get Elements with certain Material used in 
CompoundStructure [Walls, Floors, Roofs, Ceilings]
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


# ░█▀▀░█░█░█▀█░█▀▀░▀█▀░▀█▀░█▀█░█▀█░█▀▀
# ░█▀▀░█░█░█░█░█░░░░█░░░█░░█░█░█░█░▀▀█
# ░▀░░░▀▀▀░▀░▀░▀▀▀░░▀░░▀▀▀░▀▀▀░▀░▀░▀▀▀ FUNCTIONS
# ==================================================
def check_mat(el, mat_name):
    #type: (Element, str) -> bool
    """Function to check if given element has a Material in Structure that matches given material name."""
    # Get Type
    el_type_id = el.GetTypeId()
    el_type = doc.GetElement(el_type_id)

    if type(el_type) not in [WallType, FloorType, CeilingType, RoofType]:
        return False

    #Structure
    structure = el_type.GetCompoundStructure()

    if structure:
        # Get &  Iterate through Layers
        for layer in structure.GetLayers():
            mat_id = layer.MaterialId

            #Ensure material is assigned! ElementId(-1) means No material
            if mat_id != ElementId(-1):
                mat = doc.GetElement(mat_id)

                # Check Material Name
                if mat_name.lower() in mat.Name.lower():
                    return True


# ░█▄█░█▀█░▀█▀░█▀█
# ░█░█░█▀█░░█░░█░█
# ░▀░▀░▀░▀░▀▀▀░▀░▀ MAIN
# ==================================================
mat_name     = 'Hormi'
all_walls    = FilteredElementCollector(doc).OfClass(Wall).ToElements()
all_floors   = FilteredElementCollector(doc).OfClass(Floor).ToElements()
all_ceilings = FilteredElementCollector(doc).OfClass(Ceiling).ToElements()
all_roofs    = FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_Roofs)\
                        .WhereElementIsNotElementType().ToElements()
all_roofs    = [roof for roof in all_roofs if type(roof) != FamilyInstance]


filtered_walls    = [el for el in all_walls     if check_mat(el, mat_name)]
filtered_floors   = [el for el in all_floors    if check_mat(el, mat_name)]
filtered_ceilings = [el for el in all_ceilings  if check_mat(el, mat_name)]
filtered_roofs    = [el for el in all_roofs     if check_mat(el, mat_name)]


# Report
print('Total {}/{} Walls    found with material Name "{}" in CompoundStructure'.format(len(filtered_walls),     len(all_walls),     mat_name))
print('Total {}/{} Floors   found with material Name "{}" in CompoundStructure'.format(len(filtered_floors),    len(all_floors),    mat_name))
print('Total {}/{} Ceilings found with material Name "{}" in CompoundStructure'.format(len(filtered_ceilings),  len(all_ceilings),  mat_name))
print('Total {}/{} Roofs    found with material Name "{}" in CompoundStructure'.format(len(filtered_roofs),     len(all_roofs),     mat_name))