# -*- coding: utf-8 -*-
__title__ = "ARQFI Template_min"
__doc__ = """Version = 1.0
Date    = 17.06.2024
_____________________________________________________________________
Description:
This is a mini-template file for pyRevit Scripts.
_____________________________________________________________________
Author: Mariano Luna"""


# ░▀█▀░█▄█░█▀█░█▀█░█▀▄░▀█▀░█▀▀
# ░░█░░█░█░█▀▀░█░█░█▀▄░░█░░▀▀█
# ░▀▀▀░▀░▀░▀░░░▀▀▀░▀░▀░░▀░░▀▀▀ IMPORTS
# ==================================================
# Regular + Autodesk
from Autodesk.Revit.DB import *
from Autodesk.Revit.UI import UIDocument
from Autodesk.Revit.ApplicationServices import Application

# pyRevit
from pyrevit import revit, forms

# .NET Imports
import clr
clr.AddReference("System")
from System.Collections.Generic import List


# ░█░█░█▀█░█▀▄░▀█▀░█▀█░█▀▄░█░░░█▀▀░█▀▀
# ░▀▄▀░█▀█░█▀▄░░█░░█▀█░█▀▄░█░░░█▀▀░▀▀█
# ░░▀░░▀░▀░▀░▀░▀▀▀░▀░▀░▀▀░░▀▀▀░▀▀▀░▀▀▀ VARIABLES
# ==================================================
doc   = __revit__.ActiveUIDocument.Document     #type: Document
uidoc = __revit__.ActiveUIDocument              #type: UIDocument
app   = __revit__.Application                   #type: Application


# ░█▄█░█▀█░▀█▀░█▀█
# ░█░█░█▀█░░█░░█░█
# ░▀░▀░▀░▀░▀▀▀░▀░▀ MAIN
# ==================================================
if __name__ == '__main__':
    # START CODE HERE
    print('Template has been developed by Mariano Luna.')