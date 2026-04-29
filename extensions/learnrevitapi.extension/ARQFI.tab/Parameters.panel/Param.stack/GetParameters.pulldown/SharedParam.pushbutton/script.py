# -*- coding: utf-8 -*-
__title__ = "Shared Parameters"
__doc__ = """Date    = 05.08.2024
_____________________________________________________________________
Description:
Learn how to work with Shared Parameters.
How to check if they are loaded in the project?
How to load more Shared Parameters?
How to modify existing Shared Parameter?
_____________________________________________________________________
Author: Mariano Luna"""

# ╦╔╦╗╔═╗╔═╗╦═╗╔╦╗╔═╗
# ║║║║╠═╝║ ║╠╦╝ ║ ╚═╗
# ╩╩ ╩╩  ╚═╝╩╚═ ╩ ╚═╝ IMPORTS
#==================================================
from Autodesk.Revit.DB import *
from Autodesk.Revit.UI.Selection import ObjectType, Selection

# ╦  ╦╔═╗╦═╗╦╔═╗╔╗ ╦  ╔═╗╔═╗
# ╚╗╔╝╠═╣╠╦╝║╠═╣╠╩╗║  ║╣ ╚═╗
#  ╚╝ ╩ ╩╩╚═╩╩ ╩╚═╝╩═╝╚═╝╚═╝ VARIABLES
#==================================================
uidoc     = __revit__.ActiveUIDocument
doc       = __revit__.ActiveUIDocument.Document
app       = __revit__.Application
selection = uidoc.Selection # type: Selection

# ╔═╗╦ ╦╔╗╔╔═╗╔╦╗╦╔═╗╔╗╔╔═╗
# ╠╣ ║ ║║║║║   ║ ║║ ║║║║╚═╗
# ╚  ╚═╝╝╚╝╚═╝ ╩ ╩╚═╝╝╚╝╚═╝ FUNCTIONS
#==================================================
def check_loaded_params(list_p_names):
    """Check if any parameters from provided list are missing in the project
    :param list_p_names: List of Parameter Names
    :return:             List of Missing Parameter Names"""
    # 📃 Get Parameter Bindings Map.
    bm = doc.ParameterBindings

    # 💡 Create a forward iterator
    itor = bm.ForwardIterator()
    itor.Reset()

    #ITerate over the map
    loaded_parameters = []
    while itor.MoveNext():
        try:
            d = itor.Key
            loaded_parameters.append(d.Name)
        except:
            pass

    # ✅ Check if Parameters are loaded:
    missing_params = [p_name for p_name in list_p_names if p_name not in loaded_parameters]
    # missing_params = []
    # for p_name in req_params:
    #     if p_name not in loaded_parameters:
    #         missing_params.append(p_name)

    return missing_params


# if missing_params:
#     print('Missing Parameters:')
#     for p_name in missing_params:
#         print(p_name)

# #📁 Access Shared Paramtere File
# sp_file = app.OpenSharedParameterFile()
# # app.SharedParametersFilename = r'C:\Users\ef\Desktop\LearnRevitAPI - SharedParameters\04.04 - SharedParameters.txt'
#
# #🔍 Find Matching Definition to Missing Parameter Names
# missing_def = []
# if sp_file:
#     for group in sp_file.Groups:
#         # print('\nGroup Name: {}'.format(group.Name))
#         for p_def in group.Definitions:
#             # if p_def.Name in missing_params:
#             if 'B_' in p_def.Name:
#                 missing_def.append(p_def)
#
#
# # Select Categories
# all_cats   = doc.Settings.Categories
# cat_views  = all_cats.get_Item(BuiltInCategory.OST_Views)
# cat_sheets = all_cats.get_Item(BuiltInCategory.OST_Sheets)
#
# # Create Category Set
# cat_set = CategorySet()
# cat_set.Insert(cat_views)
# cat_set.Insert(cat_sheets)
#
# #🎯 Create Binding
# binding = InstanceBinding(cat_set)
# # binding = TypeBinding(cat_set)
#
# #📦 Select ParameterGroup
# param_group = BuiltInParameterGroup.PG_TEXT
#
# #✅ Add parameters
# t = Transaction(doc, 'AddSharedParameters')
# t.Start()
#
# for p_def in missing_def:
#     if not doc.ParameterBindings.Contains(p_def):
#         doc.ParameterBindings.Insert(p_def, binding, param_group)
#         print('Adding SharedParameter: {}'.format(p_def.Name))
#
# t.Commit()





# t = Transaction(doc, 'SetVariesByGroup')
# t.Start()
#
#
# binding_map = doc.ParameterBindings
# it = binding_map.ForwardIterator()
# it.Reset()
#
# while it.MoveNext():
#     p_def = it.Key
#
#     if 'B_' in p_def.Name:
#         try:
#             p_def.SetAllowVaryBetweenGroups(doc, True)
#             print('SetVaryByGroup for: {}'.format(p_def.Name))
#         except:
#             pass
#
# t.Commit()
from pyrevit import forms

def load_params(p_names_to_load,
                bic_cats,
                bind_mode='instance',
                p_group=BuiltInParameterGroup.PG_TEXT,
                set_vary_by_group=True):
    #type: (list, list, str, BuiltInParameterGroup, bool) -> None
    """Function to check Loaded Shared Parameters.
    :param p_names_to_load: List of Parameter names
    :param bic_cats:        List of BuiltInCategories for Parametetrs
    :param bind_mode:       Binding Mode: 'instance' / 'type'
    :param p_group:         BuiltInParameterGroup
    :param set_vary_by_group: Bool to set parameters as VaryByGroup if possible."""

    # 📁 Ensure SharedParameterFile is available
    sp_file = app.OpenSharedParameterFile()
    if not sp_file:
        forms.alert("Couldn not find SharedParameterFile."
                    "\nPlease Set The file in Revit and Try Again", exitscript=True)

    #👉 Get Parameter Definitions
    p_def_to_load = []
    found_params  = []
    for group in sp_file.Groups:
        for p_def in group.Definitions:
            if p_def.Name in p_names_to_load:
                p_def_to_load.append(p_def)
                found_params.append(p_def.Name)

    not_found_params = [p_name for p_name in p_names_to_load if not p_name in found_params]

    if not_found_params:
        print("Couldn't find following Parameters:\n{}".format('\n'.join(not_found_params)))


    #📦 Prepare Categories
    all_cats = doc.Settings.Categories
    cats = [all_cats.get_Item(bic_cat) for bic_cat in bic_cats]

    #📦 Create CategorySet
    cat_set = CategorySet()
    for cat in cats:
        cat_set.Insert(cat)

    #🎭 Binding
    binding = InstanceBinding(cat_set) if bind_mode=='instance' else TypeBinding(cat_set)

    #✅ Add Parameters
    for p_def in p_def_to_load:
        doc.ParameterBindings.Insert(p_def, binding, p_group)

    #🧬 SetVaryByGroup
    if set_vary_by_group:
        binding_map = doc.ParameterBindings
        it = binding_map.ForwardIterator()
        it.Reset()

        while it.MoveNext():
            p_def = it.Key

            if p_def in p_def_to_load:
                try:    p_def.SetAllowVaryBetweenGroups(doc, True)
                except: pass


# ╔╦╗╔═╗╦╔╗╔
# ║║║╠═╣║║║║
# ╩ ╩╩ ╩╩╝╚╝
#==================================================

req_params     = ['EF_Text', 'EF_Material', 'B_Param 1', 'A_Param 3']
missing_params = check_loaded_params(req_params)

t = Transaction(doc, 'Add SharedParameters')
t.Start()

bic_cats = [BuiltInCategory.OST_Walls, BuiltInCategory.OST_Floors]

load_params(missing_params,
            bic_cats,
            bind_mode='instance',
            p_group=BuiltInParameterGroup.PG_DATA,
            set_vary_by_group=True)
t.Commit()