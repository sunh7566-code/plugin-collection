"""Fold newly opened or fetched multichain structures into PyMOL groups."""

from functools import wraps

from pymol import cmd, importing, invocation

STRUCTURE_FORMATS = {"pdb", "cif", "bcif", "mmcif"}


def _group_molecule(api, model):
    if api.get_type(model) != "object:molecule" or len(api.get_chains(model)) < 2:
        return

    by_chain = {}
    api.iterate("%" + model, "by_chain.setdefault(chain, []).append(index)",
                space={"by_chain": by_chain})

    group = api.get_unused_name(model + "_chains", 0)
    selection = api.get_unused_name("_auto_chain_atoms")
    children = []
    try:
        for chain, indices in sorted(by_chain.items()):
            base = api.get_legal_name(model + "_" + (chain or "blank"))
            child = api.get_unused_name(base, 0)
            api.select_list(selection, model, indices, mode="index")
            children.append(child)
            api.create(child, "%" + selection, zoom=0)
        api.group(group, " ".join(children), action="add")
        api.group(group, action="close")
        api.disable(model)
    except Exception:
        for child in children:
            api.delete(child)
        if group in api.get_names("all"):
            api.delete(group)
        raise
    finally:
        api.delete(selection)


def _group_new_objects(api, before):
    for model in api.get_names("objects"):
        if model in before:
            continue
        try:
            _group_molecule(api, model)
        except Exception as error:
            print(f" Auto Chain Groups: could not group {model}: {error}")


def _schedule_startup_groups():
    from pymol.Qt import QtCore

    # The native launcher passes files as deferred startup arguments.
    pending = {
        importing.filename_to_objectname(filename)
        for filename in invocation.options.deferred
        if filename and not filename.startswith("_do_")
        and importing.filename_to_format(filename)[2] in STRUCTURE_FORMATS
    }
    if not pending:
        return

    def group_when_loaded():
        current = set(cmd.get_names("objects"))
        for model in sorted(pending & current):
            if model + "_chains" not in current:
                try:
                    _group_molecule(cmd, model)
                except Exception as error:
                    print(f" Auto Chain Groups: could not group {model}: {error}")
            pending.remove(model)
        return not pending

    def poll(remaining=100):
        if not group_when_loaded() and remaining:
            QtCore.QTimer.singleShot(100, lambda: poll(remaining - 1))

    QtCore.QTimer.singleShot(0, poll)

def __init_plugin__(app=None):
    from pmg_qt.pymol_qt_gui import PyMOLQtGUI

    # This is the Qt path used by File > Open and recent-file actions.
    load_dialog = PyMOLQtGUI.load_dialog
    if not getattr(load_dialog, "_auto_chain_groups", False):
        @wraps(load_dialog)
        def open_with_groups(window, filename, **kwargs):
            fmt = importing.filename_to_format(filename)[2]
            if fmt not in STRUCTURE_FORMATS:
                return load_dialog(window, filename, **kwargs)
            api = window.cmd
            before = set(api.get_names("objects"))
            result = load_dialog(window, filename, **kwargs)
            if result:
                _group_new_objects(api, before)
            return result

        open_with_groups._auto_chain_groups = True
        PyMOLQtGUI.load_dialog = open_with_groups
        _schedule_startup_groups()

    # Both synchronous and background fetch call this worker. Group only
    # after it finishes any chain filtering requested in the fetch command.
    multifetch = importing._multifetch
    if not getattr(multifetch, "_auto_chain_groups", False):
        @wraps(multifetch)
        def fetch_with_groups(code, name, state, finish, discrete, multiplex,
                              zoom, file_type, path, file, quiet, _self):
            before = set(_self.get_names("objects"))
            result = multifetch(code, name, state, finish, discrete, multiplex,
                                zoom, file_type, path, file, quiet, _self)
            _group_new_objects(_self, before)
            return result

        fetch_with_groups._auto_chain_groups = True
        importing._multifetch = fetch_with_groups
