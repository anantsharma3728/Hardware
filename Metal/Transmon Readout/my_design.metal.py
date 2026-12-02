
from qiskit_metal.qlibrary.tlines.pathfinder import RoutePathfinder

from qiskit_metal.qlibrary.qubits.transmon_pocket import TransmonPocket

from qiskit_metal.qlibrary.terminations.launchpad_wb import LaunchpadWirebond

from qiskit_metal.qlibrary.couplers.coupled_line_tee import CoupledLineTee

from qiskit_metal.qlibrary.tlines.meandered import RouteMeander

import qiskit_metal
from qiskit_metal import designs, Dict

design = designs.DesignPlanar()

# Chips and design variables as they were when this script was written.
design.chips.clear()
design.chips.update(Dict({'main': {'layer_end': '2048',
          'layer_start': '0',
          'material': 'silicon',
          'size': {'center_x': '0.0mm',
                   'center_y': '0.0mm',
                   'center_z': '0.0mm',
                   'sample_holder_bottom': '1650um',
                   'sample_holder_top': '890um',
                   'size_x': '9mm',
                   'size_y': '6mm',
                   'size_z': '-750um'}}}))
design.variables.clear()
design.variables.update({'cpw_gap': '6 um', 'cpw_width': '10 um'})

# qiskit_metal.gui() opens the Qt MetalGUI when PySide6 and a display are
# available and falls back to the headless viewer otherwise.
gui = qiskit_metal.gui(design)


Q1 = TransmonPocket(
design,
name='Q1',
options={'connection_pads': {'readout': {'cpw_extend': '100um',
                                 'cpw_gap': 'cpw_gap',
                                 'cpw_width': 'cpw_width',
                                 'loc_H': 1,
                                 'loc_W': 1,
                                 'pad_cpw_extent': '25um',
                                 'pad_cpw_shift': '5um',
                                 'pad_gap': '15um',
                                 'pad_height': '30um',
                                 'pad_width': '125um',
                                 'pocket_extent': '5um',
                                 'pocket_rise': '65um'}},
 'pad_width': '425um',
 'pos_x': '0mm',
 'pos_y': '0mm'}
)




clt = CoupledLineTee(
design,
name='clt',
options={'coupling_length': '350um',
 'down_length': '300um',
 'fillet': '90um',
 'open_termination': False,
 'pos_x': '0mm',
 'pos_y': '1.5mm'},

component_template=None,
)




LP1 = LaunchpadWirebond(
design,
name='LP1',
options={'orientation': '0',
 'pos_x': '-4mm',
 'pos_y': '1.5mm'},

component_template=None,
)




LP2 = LaunchpadWirebond(
design,
name='LP2',
options={'orientation': '180',
 'pos_x': '4mm',
 'pos_y': '1.5mm'},

component_template=None,
)




feed_R = RoutePathfinder(
design,
name='feed_R',
options={'_actual_length': '3.625 mm',
 'fillet': '90um',
 'pin_inputs': {'end_pin': {'component': 'LP2',
                            'pin': 'tie'},
                'start_pin': {'component': 'clt',
                              'pin': 'prime_end'}},
 'trace_gap': 'cpw_gap'},

type='CPW',
)




feed_L = RoutePathfinder(
design,
name='feed_L',
options={'_actual_length': '3.625 mm',
 'fillet': '90um',
 'pin_inputs': {'end_pin': {'component': 'clt',
                            'pin': 'prime_start'},
                'start_pin': {'component': 'LP1',
                              'pin': 'tie'}},
 'trace_gap': 'cpw_gap'},

type='CPW',
)




readout_res = RouteMeander(
design,
name='readout_res',
options={'_actual_length': '6.999999999999999 '
                   'mm',
 'fillet': '90um',
 'lead': {'end_jogged_extension': '',
          'end_straight': '100um',
          'start_jogged_extension': '',
          'start_straight': '100um'},
 'pin_inputs': {'end_pin': {'component': 'Q1',
                            'pin': 'readout'},
                'start_pin': {'component': 'clt',
                              'pin': 'second_end'}},
 'trace_gap': 'cpw_gap'},

type='CPW',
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
