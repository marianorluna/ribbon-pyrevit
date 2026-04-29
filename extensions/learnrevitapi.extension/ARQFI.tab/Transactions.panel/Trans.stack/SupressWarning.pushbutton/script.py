# -*- coding: utf-8 -*-
__title__   = "Supress Warning"
__doc__     = """Date    = 13.08.2024
_____________________________________________________________________
Description:
Learn how to Supress Warnings with Revit API.
_____________________________________________________________________
Author: Mariano Luna"""

# ╦╔╦╗╔═╗╔═╗╦═╗╔╦╗╔═╗
# ║║║║╠═╝║ ║╠╦╝ ║ ╚═╗
# ╩╩ ╩╩  ╚═╝╩╚═ ╩ ╚═╝ IMPORTS
#==================================================
from Autodesk.Revit.DB import *
from Autodesk.Revit.UI.Selection import *


# ╦  ╦╔═╗╦═╗╦╔═╗╔╗ ╦  ╔═╗╔═╗
# ╚╗╔╝╠═╣╠╦╝║╠═╣╠╩╗║  ║╣ ╚═╗
#  ╚╝ ╩ ╩╩╚═╩╩ ╩╚═╝╩═╝╚═╝╚═╝
#==================================================
uidoc = __revit__.ActiveUIDocument
doc   = __revit__.ActiveUIDocument.Document

#--------------------------------------------------

#🔬 ISelectionFilter - Walls
class WallFilter(ISelectionFilter):
    def AllowElement(self, elem):
        if type(elem) == Wall:
            return True

#⚠️ Transaction Error Handler
class SupressWarnings(IFailuresPreprocessor):
    def PreprocessFailures(self, failuresAccessor):
        try:
            failures = failuresAccessor.GetFailureMessages()

            for fail in failures: #type: FailureMessageAccessor
                severity    = fail.GetSeverity()
                description = fail.GetDescriptionText()
                fail_id     = fail.GetFailureDefinitionId()

                if severity == FailureSeverity.Warning:

                    if fail_id == BuiltInFailures.GeneralFailures.DuplicateValue:
                        print('Captured: {}'.format(description))
                        failuresAccessor.DeleteWarning(fail)

                    if fail_id == BuiltInFailures.RoomFailures.RoomNotEnclosed:
                        print('Captured: {}'.format(description))
                        failuresAccessor.DeleteWarning(fail)


                    else:
                        print('Warning: {}'.format(description))
        except:
            import traceback
            print(traceback.format_exc())

        return FailureProcessingResult.Continue

#👉 Pick Walls
ref_picked_walls = uidoc.Selection.PickObjects(ObjectType.Element, WallFilter())
picked_walls     = [doc.GetElement(ref) for ref in ref_picked_walls]



#⚠️ Create a Warning
for wall in picked_walls:
    # 🔓 Start Transaction
    t = Transaction(doc, 'Update Mark')
    t.Start()

    #⚠️ Warning 1
    p_mark = wall.get_Parameter(BuiltInParameter.ALL_MODEL_MARK)
    p_mark.Set('Warning 2')

    #⚠️ Warning 2
    doc.Delete(wall.Id)

    #💡 Assign Error Handler
    fail_hand_opts = t.GetFailureHandlingOptions()
    fail_hand_opts.SetFailuresPreprocessor(SupressWarnings())
    t.SetFailureHandlingOptions(fail_hand_opts)

    t.Commit()