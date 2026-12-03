# compiled_pyke_files.py

from pyke import target_pkg

pyke_version = '1.1.1'
compiler_version = 1
target_pkg_version = 1

try:
    loader = __loader__
except NameError:
    loader = None

def get_target_pkg():
    return target_pkg.target_pkg(__name__, __file__, pyke_version, loader, {
         ('', '', 'fc_example.krb'):
           [1779358843.307965, 'fc_example_fc.py'],
         ('', '', 'family.kfb'):
           [1779358843.314201, 'family.fbc'],
        },
        compiler_version)

