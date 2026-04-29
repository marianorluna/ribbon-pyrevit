# -*- coding: utf-8 -*-
# ╦╔╦╗╔═╗╔═╗╦═╗╔╦╗╔═╗
# ║║║║╠═╝║ ║╠╦╝ ║ ╚═╗
# ╩╩ ╩╩  ╚═╝╩╚═ ╩ ╚═╝ IMPORTS
#==================================================
import contextlib, traceback
from Autodesk.Revit.DB import Transaction

# ╔╦╗╦═╗╔═╗╔╗╔╔═╗╔═╗╔═╗╔╦╗╦╔═╗╔╗╔╔═╗
#  ║ ╠╦╝╠═╣║║║╚═╗╠═╣║   ║ ║║ ║║║║╚═╗
#  ╩ ╩╚═╩ ╩╝╚╝╚═╝╩ ╩╚═╝ ╩ ╩╚═╝╝╚╝╚═╝ TRANSACTIONS
#==================================================
@contextlib.contextmanager
def ef_Transaction(doc, title, debug=False):
    """Context Manager that will initiate Transaction .Start() and .Commit() methods.
    In case of an error - it will .RollBack() transaction and display error message if debug = True.
    :param doc:   Document where Transaction should be created
    :param title: Name of Transaction
    :param debug: True - Display error messages \ False - Suppres error messages.
    Example:
    with ef_Transaction(doc, 'title', debug = True):
        #Changes Here"""

    t = Transaction(doc, title)
    t.Start()
    try:
        yield
        t.Commit()
    except:
        t.RollBack()
        if debug:
            print(traceback.format_exc())

# ╔╦╗╦═╗╦ ╦  ╔═╗═╗ ╦╔═╗╔═╗╔═╗╔╦╗
#  ║ ╠╦╝╚╦╝  ║╣ ╔╩╦╝║  ║╣ ╠═╝ ║
#  ╩ ╩╚═ ╩   ╚═╝╩ ╚═╚═╝╚═╝╩   ╩ TRY EXCEPT
#==================================================
@contextlib.contextmanager
def try_except(debug=False):
    """Context Manager for using Try/Except statements.
    If case of an error it will display error message if debug = True.
    :param debug: True - Display error messages \ False - Suppres error messages.
    Example:
    with try_except(debug = True):
        #Code for Try statement here."""
    try:
        yield
    except:
        if debug:
            print(traceback.format_exc())