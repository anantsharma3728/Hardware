
from qiskit_metal.qlibrary.qubits.transmon_pocket_6 import TransmonPocket6

import qiskit_metal
from qiskit_metal import designs, Dict

design = designs.MultiPlanar()

# Chips and design variables as they were when this script was written.
design.chips.clear()
design.chips.update(Dict({'main': {'size': {'center_x': '0.0mm',
                   'center_y': '0.0mm',
                   'size_x': '9mm',
                   'size_y': '7mm'}}}))
design.variables.clear()
design.variables.update({'cpw_gap': '6 um', 'cpw_width': '10 um'})

# qiskit_metal.gui() opens the Qt MetalGUI when PySide6 and a display are
# available and falls back to the headless viewer otherwise.
gui = qiskit_metal.gui(design)


Q1 = TransmonPocket6(
design,
name='Q1',
options={'connection_pads': {'coupler1': {'cpw_extend': '100um',
                                  'cpw_gap': '6um',
                                  'cpw_width': '10um',
                                  'loc_H': 1,
                                  'loc_W': -1,
                                  'pad_cpw_extent': '25um',
                                  'pad_cpw_shift': '0um',
                                  'pad_gap': '15um',
                                  'pad_height': '30um',
                                  'pad_width': '125um',
                                  'pocket_extent': '5um',
                                  'pocket_rise': '0um'},
                     'coupler2': {'cpw_extend': '100um',
                                  'cpw_gap': '6um',
                                  'cpw_width': '10um',
                                  'loc_H': 1,
                                  'loc_W': 1,
                                  'pad_cpw_extent': '25um',
                                  'pad_cpw_shift': '0um',
                                  'pad_gap': '15um',
                                  'pad_height': '30um',
                                  'pad_width': '125um',
                                  'pocket_extent': '5um',
                                  'pocket_rise': '0um'},
                     'readout': {'cpw_extend': '100um',
                                 'cpw_gap': '6um',
                                 'cpw_width': '10um',
                                 'loc_H': -1,
                                 'loc_W': 0,
                                 'pad_cpw_extent': '25um',
                                 'pad_cpw_shift': '0um',
                                 'pad_gap': '15um',
                                 'pad_height': '30um',
                                 'pad_width': '125um',
                                 'pocket_extent': '5um',
                                 'pocket_rise': '0um'}}}
)



gui.rebuild()
gui.autoscale()

# Keep the MetalGUI window open when this file is run as a standalone script
# (``python my_chip_design.py``). Without an event loop the process exits
# immediately and the window disappears.
#
# Guarded on __main__ so that importing this file -- or executing it inside a
# session that already runs a Qt loop (Jupyter/IPython with ``%gui qt``) --
# does not block the caller. The headless viewer has no ``qApp``, and
# ``gui.qApp`` may be None if no QApplication could be created, so check
# before calling into it.
if __name__ == "__main__" and getattr(gui, "qApp", None) is not None:
    gui.qApp.exec()
