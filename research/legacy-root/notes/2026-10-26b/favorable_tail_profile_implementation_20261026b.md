# Reusing KP11's favorable tail in the signed physical policy search

Date: 2026-10-26. Author: `/root/entropy_flux`.
Status: implementation/convention note, self-checked. The favorable
tail mechanism is the EXISTING KP11 in `coupling_probe.md`; this file
does not claim a new mechanism or a global generator sign. The changed
reason for testing it is the new whole-remainder signed control class
at sigma=1.5, rather than KP14's older sigma=1 floor controls.

Let m=1+sigma, R>0 and

    psi_R(z)=-z/(R^2+z^2)^((m+1)/2).

The new optional profile is the previous compact-spline log slice plus
A psi_R, A>=0. It is a separate LP column; all older profiles remain
available at A=0. The directly differentiated formulas are

    psi_R'=(m z^2-R^2)(R^2+z^2)^(-(m+3)/2),
    psi_R''=(m+1)z(3R^2-m z^2)(R^2+z^2)^(-(m+5)/2),
    psi_R'''=(m+1)[3R^4-6(m+2)R^2z^2+m(m+2)z^4]
                         (R^2+z^2)^(-(m+7)/2).

Safe global absolute bounds for orders zero through three are

    R^(-m),
    (m+1)R^(-m-1),
    (m+1)(m+3)R^(-m-2),
    (m+1)(m+3)(m+5)R^(-m-3).

These follow by putting z=Rt, bounding each numerator polynomial by
its sum of absolute coefficients times the appropriate power of
1+t^2, and using |t|<=sqrt(1+t^2). They can be added, multiplied by
|A|, to the previous spline derivative bounds. The checker likewise
adds |A|R^(-m) to its global log-growth majorant.

In the numerical convention of the ledger, the added transport is

    -(A/m) z^2 psi_R'(z)
      =-A |z|^(-sigma)(1+o(1))

at both angular ends. This is favorable for A>0; it does not alone
pay the core transition or any jump integral.

For the actual backward dynamics Y'=-W use

    z=-sgn(Y)W/|Y|^(1/m),
    G_beta=|Y|^(beta/m) exp[(beta/m)g(z)].

Outside the compact spline support the base is m log|z|, so the tail
part of this positive cost is exactly

    |W|^beta exp[(beta A/m)
         Y W/(W^2+R^2|Y|^(2/m))^((m+1)/2)].

At Y=0,W!=0 define it by |W|^beta. Its extra logarithm is linear in
Y to first order, with remainder O(|Y|^(1+2/m)) on compact sets away
from W=0. Thus it is C1 in Y through Y=0, and C2 in W there. Its
transport contribution on that axis is

    -(beta A/m)|W|^(beta-sigma).

The global exponential profile remains positive and comparable to
the standard kinetic beta-power for each fixed finite coefficient A.
It therefore fits the regularity/comparability side of GSC's cost
hypothesis. It still needs a strict all-angle full generator margin,
positive-exponent control and quantitative numerical enclosures before
any regularity theorem can use it.

The current run uses R=3. Its finer spline grid preserves the old
compact support by enlarging the fine centers appropriately; with
step .125 it has85 spline columns, plus this tail column. The angle
grid is deduplicated to339 points. Source code and settings are in
`signed_physical_scenario_policy_20261026b.py` and the corresponding
`signed_physical_scenario_favorable_tail_20261026b.json` when the run
has produced a checkpoint. No outcome is presupposed here.
