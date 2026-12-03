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
         ('', '', 'family.kfb'):
           [1779358398.698276, 'family.fbc'],
         ('', '', 'relations.krb'):
           [1779358398.700788, 'relations_bc.py'],
        },
        compiler_version)

