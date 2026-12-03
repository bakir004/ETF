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
         ('', '', 'weather_rules.krb'):
           [1779358626.662915, 'weather_rules_bc.py'],
         ('', '', 'weather.kfb'):
           [1779358626.6653051, 'weather.fbc'],
        },
        compiler_version)

