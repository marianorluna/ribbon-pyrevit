# -*- coding: utf-8 -*-
__title__   = "Task Dialog"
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

# ╦  ╦╔═╗╦═╗╦╔═╗╔╗ ╦  ╔═╗╔═╗
# ╚╗╔╝╠═╣╠╦╝║╠═╣╠╩╗║  ║╣ ╚═╗
#  ╚╝ ╩ ╩╩╚═╩╩ ╩╚═╝╩═╝╚═╝╚═╝ VARIABLES
#==================================================
uidoc  = __revit__.ActiveUIDocument
doc    = __revit__.ActiveUIDocument.Document #type:Document



# ╔╦╗╔═╗╔═╗╦╔═  ╔╦╗╦╔═╗╦  ╔═╗╔═╗
#  ║ ╠═╣╚═╗╠╩╗   ║║║╠═╣║  ║ ║║ ╦
#  ╩ ╩ ╩╚═╝╩ ╩  ═╩╝╩╩ ╩╩═╝╚═╝╚═╝

#🔹 Create TaskDialog
# from Autodesk.Revit.UI import *
from Autodesk.Revit.UI import TaskDialog, TaskDialogCommonButtons,TaskDialogResult,TaskDialogCommandLinkId

task_dialog = TaskDialog('Hello BIM World!')

#🔹Add Heading amd Message
task_dialog.MainInstruction = "This is a taskDialog from Revit API"
task_dialog.MainContent     = ( "This shows you what is possible to create with Revit API\n"
                                "You can even create buttons here!")

#🔹Footer
task_dialog.FooterText = "<a href=\"https://marianorluna.com\"> Visit my web </a>"

#🔹Buttons
task_dialog.CommonButtons = TaskDialogCommonButtons.Yes | TaskDialogCommonButtons.No | TaskDialogCommonButtons.Cancel |  TaskDialogCommonButtons.Retry | TaskDialogCommonButtons.Close | TaskDialogCommonButtons.Ok
task_dialog.DefaultButton = TaskDialogResult.Cancel

# #🔹Command Buttons
task_dialog.AddCommandLink(TaskDialogCommandLinkId.CommandLink1, 'Option A')
task_dialog.AddCommandLink(TaskDialogCommandLinkId.CommandLink2, 'Option B')
task_dialog.AddCommandLink(TaskDialogCommandLinkId.CommandLink3, 'Option C')
task_dialog.AddCommandLink(TaskDialogCommandLinkId.CommandLink4, 'Option D')

# #🔹 Checkboxes
# # task_dialog.ExtraCheckBoxText = 'Check Me'
task_dialog.VerificationText  = 'Verify Me'

#🔸Show TaskDialog
result = task_dialog.Show()


#✅ Check Selected Common Buttons
# if result == TaskDialogResult.Ok:
#     print('You selected Ok')
#
# if result == TaskDialogResult.Cancel:
#     print('You selected Cancel')

#✅ Check Selected Command Buttons
# if result == TaskDialogResult.CommandLink1:
#     print('You selected Option A')
#
# if result == TaskDialogResult.CommandLink2:
#     print('You selected Option B')

# print(task_dialog.WasExtraCheckBoxChecked())
print(task_dialog.WasVerificationChecked())