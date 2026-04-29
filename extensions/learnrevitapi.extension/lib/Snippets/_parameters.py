# -*- coding: utf-8 -*-

# Imports
from Autodesk.Revit.DB import *

# Variables
uidoc = __revit__.ActiveUIDocument
doc   = __revit__.ActiveUIDocument.Document
app   = __revit__.Application

rvt_year  = int(app.VersionNumber)

# ╔═╗╦ ╦╔╗╔╔═╗╔╦╗╦╔═╗╔╗╔╔═╗
# ╠╣ ║ ║║║║║   ║ ║║ ║║║║╚═╗
# ╚  ╚═╝╝╚╝╚═╝ ╩ ╩╚═╝╝╚╝╚═╝ FUNCTIONS
#==================================================

def check_loaded_params(list_p_names):
    """Check if any parameters from list are missing 
    :param list_p_names: List of Parameter Names
    :return:             List of Missing Parameter Names
    e.g.:
        # Check Missing Parameters
        req_params     = ['par_Text', 'par_Material', 'B_Param 1', 'A_Param 3', 'Error']
        missing_params = check_loaded_params(req_params)
        
        # Display Missing Parameters
        if missing_params:
            print('Missing Parameters:')
            for p_name in missing_params:
                print(p_name)
    """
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
    missing_params = [  p_name for p_name in list_p_names 
                        if p_name not in loaded_parameters]

    return missing_params