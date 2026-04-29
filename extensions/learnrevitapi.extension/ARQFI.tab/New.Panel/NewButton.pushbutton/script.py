# -*- coding: utf-8 -*-
__title__ = 'Botón Test'
__doc__   = """Versión: 1.0
Fecha: 29/03/2025
---------------------------------------------------------------------
Descripción:
Este botón es para hacer pruebas de scripts en pyRevit.
---------------------------------------------------------------------
Cómo funciona:
-> Clic en el botón
-> Seguir las indicaciones
-> Hacer los cambios
---------------------------------------------------------------------
Última actualización:
- [29/03/2025] - 1.0 RELEASE
---------------------------------------------------------------------
Funciones:
Es un botón con funcionamiento variado, ya que va a depender de la 
funcionalidad que se quiera probar.
---------------------------------------------------------------------
Autor: Mariano Luna"""
__author__        = 'Mariano Luna'
__helpurl__       = 'https://arqfi.com'
__highlight__     = 'new'
__min_revit_ver__ = 2022
__max_revit_ver__ = 2024
# __context__     = [ "selection", "active-section-view"]
# __context__     = ['Walls', 'Floors', 'Roofs']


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
from pyrevit import revit, forms, DB
from pyrevit.forms import SelectFromList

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
view      = doc.ActiveView  # Vista actual


# ░█▄█░█▀█░▀█▀░█▀█
# ░█░█░█▀█░░█░░█░█
# ░▀░▀░▀░▀░▀▀▀░▀░▀ MAIN
# ==================================================

# Crear un colector de elementos filtrados para obtener todos los grids
collector_grids = FilteredElementCollector(doc, view.Id)\
                  .OfClass(DB.Grid)\
                  .WhereElementIsNotElementType()\
                  .ToElements()

# Obtener los nombres de los grids
grid_names = [grid.Name for grid in collector_grids]

# Mostrar una lista de selección al usuario
selected_grids = forms.SelectFromList.show(
    grid_names,
    title='Seleccionar Grids',
    multiselect=True
)

# Procesar la selección del usuario
if selected_grids:
    selected_grid_elements = [grid for grid in collector_grids if grid.Name in selected_grids]
    # Aquí puedes realizar las acciones que necesites con los grids seleccionados
    for grid in selected_grid_elements:
        print('Se seleccionó el grid: {}'.format(grid.Name))
else:
    print('No se seleccionaron grids.')