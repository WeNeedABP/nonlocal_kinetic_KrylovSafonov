"""Reproducible check of CTE1--5; the note contains the analytic proof."""
from pathlib import Path
import json
import mpmath as mp
import sympy as sp

A, z = sp.symbols('A z', positive=True)
integrand = (z*z+A-1)/((z*z+1)*(z*z+A+1))
partial = (A-2)/A/(z*z+1)+2/A/(z*z+A+1)
remainder = sp.factor(integrand-partial)
assert remainder == 0

mp.mp.dps = 70
rows = []
for value in ['0', '0.5', '1', '2', '5', '20', '100']:
    y = mp.mpf(value)
    aa = 1+y*y
    measured = mp.quad(
        lambda zz: (zz+y)**2/(2*mp.pi**2*aa*(zz*zz+1)*(zz*zz+aa+1)),
        [-mp.inf, 0, mp.inf],
    )
    formula = (mp.mpf('0.5')*(1-2/aa+2/(aa*mp.sqrt(aa+1))))/(mp.pi*aa)
    rows.append({
        'y': value,
        'triangular_energy': mp.nstr(measured, 65),
        'ratio_to_cauchy_density': mp.nstr(measured*mp.pi*aa, 65),
        'absolute_error_against_formula': mp.nstr(abs(measured-formula), 12),
    })
result = {
    'purpose': 'Corroborate CTE1--5, not substitute for the analytic proof.',
    'normalization': 'p_1(y)=1/[pi(1+y^2)], nu(dh)=dh/[pi h^2]',
    'symbolic_partial_fraction_remainder': str(remainder),
    'precision_decimal_digits': mp.mp.dps,
    'rows': rows,
    'best_uniform_kernel_ratio_proved_analytically': '1/2',
    'sector_constant_optimality_claimed': False,
}
destination = Path(__file__).resolve().parents[1]/'outputs'/'cauchy_triangular_energy_check.json'
destination.write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps({'output': str(destination), 'symbolic_remainder': str(remainder), 'samples': len(rows)}))
