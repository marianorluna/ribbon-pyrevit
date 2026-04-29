# -*- coding: utf-8 -*-
__title__   = "RPW"
__doc__     = """Date = 20.08.2024
_____________________________________________________________________
Description:
Overview of RPW Forms
https://revitpythonwrapper.readthedocs.io/en/latest/ui/forms.html
_____________________________________________________________________
Author: Mariano Luna"""

# ╦╔╦╗╔═╗╔═╗╦═╗╔╦╗╔═╗
# ║║║║╠═╝║ ║╠╦╝ ║ ╚═╗
# ╩╩ ╩╩  ╚═╝╩╚═ ╩ ╚═╝ IMPORTS
#==================================================
from Autodesk.Revit.DB import *
from rpw.ui.forms import (  FlexForm, Label, ComboBox, TextBox, TextBox,
                            Separator, Button, CheckBox)

# ╦  ╦╔═╗╦═╗╦╔═╗╔╗ ╦  ╔═╗╔═╗
# ╚╗╔╝╠═╣╠╦╝║╠═╣╠╩╗║  ║╣ ╚═╗
#  ╚╝ ╩ ╩╩╚═╩╩ ╩╚═╝╩═╝╚═╝╚═╝ VARIABLES
#==================================================
uidoc  = __revit__.ActiveUIDocument
doc    = __revit__.ActiveUIDocument.Document #type:Document



def action_a(sender, event):
    print('Action A is being executed...')

def action_b(sender, event):
    print('Action B is being executed...')


components = [  Label('Pick Style:', FontSize = 40, Height = 50),
                ComboBox('combobox1', {'Opt 1': 10.0, 'Opt 2': 20.0}),
                Label('Enter Name:'),
                TextBox('textbox1', Text="Default Value"),
                CheckBox('checkbox1', 'Check this'),
                Separator(),
                Button('Button 1', on_click=action_a),
                Button('Button 2', on_click=action_b),

                Button('Submit')]
form = FlexForm('Title', components)
form.show()
# User selects `Opt 1`, types 'Wood' in TextBox, and select Checkbox
results = form.values
print(results)