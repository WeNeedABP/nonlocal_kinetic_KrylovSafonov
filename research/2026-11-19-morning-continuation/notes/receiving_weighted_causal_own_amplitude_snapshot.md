# Weighted causal observer: a complete snapshot probe

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **MCD32**, version 1.
Status: finite numerical diagnostic with a checked amplitude derivative.
No universal current inequality, native history, or target theorem is
asserted. This is the targeted follow-up to SCD32 requested by `/root`.

## 1. What is varied and what remains literal

Use the same exact linked-receiver convex minimization, actual Brier
decision, finite physical mark quadrature and soft causal exponent as
SCD32, `receiving_soft_causal_snapshot_and_native_history_test.md`,
blob `fc0ab231ae39f08e4f0ce317b40e1b3a3c2e9023`. Replace its m=0,
h=1 observer by the ACTUAL weighted STC observer exponent

    F_(m,h)(xi,eta)=2b int_0^h (s/h)^m ds int_0^infinity
       exp[-(w/(c s^(1/sigma)))^a]
       {1-cos[(eta+(s-h)xi)w]} dw/w^(1+sigma).       (MCD1)

Throughout, sigma=1.4, a=0.65, b=0.49 and c=1.4. The original
comparison row remains one, with admissible feedback range [1/2,3/2].
In particular the endpoint amplitude has NOT been increased past the
physical lower row. The endpoint row used by the finite calculation is

    b_h(w)=b exp[-(|w|/(c h^(1/sigma)))^a].

For fixed h and m the positive own-amplitude term in the STC current is

    (m/h)D_M E,   D_M E=sum_(i,y) beta_i(y)L_M P_i(y). (MCD2)

The full Fourier multiplier of L_M is -F_(m,h). This sign is material:
the concave Brier risk increases upon adding independent observer
noise. The code evaluates MCD2 by that multiplier and separately
checks it against the central derivative of the same risk with kernel
characteristic function `exp[-(1+epsilon)F_(m,h)]`.

The own-amplitude term depends only on the source population, source
feature values and observer. It does not depend on the receiving
values being optimized. Therefore the exact existing receiver
optimization still minimizes the complete gate

    Res+Gain+(m/h)D_M E-E_b.                         (MCD3)

No new nonconvex fit or different output optimizer has been introduced.

## 2. Executed results

The script is
`../experiments/receiving_soft_causal_endpoint_static_scan.py`.
The three retained outputs are

- `../outputs/receiving_soft_causal_m2_h1_refine513.json`;
- `../outputs/receiving_soft_causal_m2_h3.json`;
- `../outputs/receiving_soft_causal_m8_h9.json`.

All use kappa=100, 64 Gauss--Legendre ages, 4096 logarithmic mark
nodes, and 256 outer aliases in each direction of the physical
periodized lattice. The true mark cutoff in the observer quadrature
is recorded in each file. The small-mark analytic correction now
uses the exact leading coefficient

    b h w_min^(2-sigma)/(2-sigma)
       [eta^2/(m+1)-2h eta xi/((m+1)(m+2))
          +2h^2 xi^2/((m+1)(m+2)(m+3))].           (MCD4)

| m | h | Grid | E | (Res+Gain-E_b)/E | ((m/h)D_M E)/E | Complete gate/E |
| ---: | ---: | --- | ---: | ---: | ---: | ---: |
| 2 | 1 | 513 by 129 | 0.0000819870 | 0.6668265 | 2.2476490 | 2.9144755 |
| 2 | 3 | 65 by 65 | 0.0212624903 | 1.7119846 | 1.0667534 | 2.7787380 |
| 8 | 9 | 65 by 65 | 0.0798457671 | 1.3717748 | 1.1303616 | 2.5021364 |

The finite source/endpoint identity errors are below 6.3 times
10^(-15). The amplitude-derivative discrepancies are respectively
1.1 times 10^(-13), 2.4 times 10^(-11), and 2.1 times 10^(-10), with
central amplitude step 10^(-4). All accepted kernel masses are
strictly positive; the minima are respectively about 2.96 times
10^(-10), 2.86 times 10^(-6), and 9.46 times 10^(-6).

The first m=2,h=1 attempt on a 129 by 129 grid was REJECTED before
evaluating any gate: its finite Fourier inverse had minimum
-4.3857640908835993 times 10^(-7). No negative clipping was used.
The one targeted anisotropic refinement to 513 by 129 resolved that
positivity failure. No further scan was run after the refined result.

The scaling h=m+1 in the latter two rows keeps the integrated weight
`h/(m+1)=1` while b stays physically admissible. It changes the
observation horizon and soft endpoint cap and is not a same-horizon
comparison. The first row is the direct fixed-horizon comparison to
SCD's negative m=0 case. Even its reserve-minus-endpoint expression
is already positive: the repair is partly a change in kernel shape,
not evidence that the isolated own-amplitude term is sufficient.

## 3. Limits of this test and the analytic calibration

Every limitation of SCD remains. In particular these are finite
periodic quadratures, not continuum interval certificates. The
continuous inner mark core and native global PDE history are not
constructed. The original source tangent still violates the exact
pure-spatial sharp-birth future condition: in the first row,
`kappa(LW_low-LW_high)` is approximately 3.59943, strictly positive.
Thus these receiver populations have not passed the native birth
admissibility test merely because their complete gate is positive.

There is an additional transport warning. Periodizing velocity and
position does not preserve the literal full-space kinetic
commutator; velocity aliases can contribute extra transport terms.
The code tests the displayed static reserve, endpoint and Fourier
amplitude quantities. It does not use a periodic kinetic identity as
a substitute for STC's full-space proof.

On the actual full space, at a frozen two-atom birth with one common
velocity, the integrated output transport term is zero. The exact
STC identity then relates the endpoint to its two positive observer
directions:

    E_b=D_A E+(m/h)D_M E.                           (MCD5)

Here D_A is the true age derivative at fixed m. One obtains MCD5
by integrating the common-output transport derivative of the
homogeneous Brier functional and using `C-A=(m/h)M`. Thus the full-
space pure-spatial static gate can also be viewed as
`Res+Gain-D_A E`. This calibration is not assigned as an exact
identity to the finite torus calculation.

OAC32, `native_own_amplitude_endpoint_comparison_calibration.md`,
blob `59b177240a99ab66b44aa179abd97c577d1784e0`, proves that the
isolated own-amplitude term does NOT absorb the endpoint uniformly
over arbitrary actual balanced priors. This test does not contradict
that theorem: it considers one two-atom configuration and retains
the full physical reserve. The substantive remaining obligation is
the same-history, full-reserve inequality under the native source
and geometry. A favorable finite snapshot is not that proof.
