# A low-height selector has an occupation entropy bound for every order below one

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **SDO32**, version 1.
Status: restricted actual-law consequence of the audited square-Dini
entropy theorem; independent audit requested. No native color communication
inequality is closed.

## 1. Exact refinement of FSR32

FSR32 v1, `native_fractional_selector_regularizer_and_square_action.md`,
blob `e902634da45d332d37d2bb5cf6a71edfc9b4d89a`, proves the low-height
bound, with metric fixed and `sigma<kappa<1`,

    |q_U(t,z,w)-m|
      <=C min(1,(L_(H+1)/epsilon)|w|^(1-kappa)),
    m=(Lambda+lambda)/2,        |w|<1, U(t,z)<=H+1.    (SDO1)

Here `L_(H+1)=4 sqrt((H+1)A_Q)+2A_Q`, and
`A_Q=b+S^2/(2delta)`. The source cost of this selector is exactly FSR2,
finite because kappa>sigma. Its full unweighted Levy Hellinger comparison
requires sigma<2/3. The weaker CRITICAL LOGARITHMIC square measure in the
actual-law entropy theorem below only requires kappa<1. Thus that premise
can be verified for every 0<sigma<1.

Let zeta be the continuous height cutoff of FSR12 and define the full row

    qbar=m+zeta(U)(q_U-m),
    zeta=1 on [0,H], zeta=0 on [H+1,infinity).          (SDO2)

On all original sending states, including outside the low-height region,

    int_(|w|<1) |qbar-m|^2 |w|^(-d)dw
       <= C_(d,lambda,Lambda)
             (L_(H+1)/epsilon)^2/[2(1-kappa)]
       =:D_H<infinity.                               (SDO3)

Indeed the radial integral is `int_0^1 r^(1-2kappa)dr`.
Every coefficient remains increment-even and in
`[lambda/2,Lambda+lambda/2]`. On all outer marks the row difference is
bounded, so

    int |qbar-m|^2 min(1,|w|^sigma)nu(dw)
                         <=C(D_H+1).                 (SDO4)

All constants are uniform in the native exponent alpha and classical
index j at fixed H, metric, epsilon, kappa and physical strip.

## 2. The actual-law theorem used, with its correct measure

The source is EAD,
`research/2026-10-28-window/entropy_approximation_square_dini.md`,
blob `c768eb6483a15983af4500de266b21f73296f129`, with matching complete
audit `98eacc08d2872bed4f008be97ed77cd23c348f98`. Both were read in full
for this application. EAD1.2 requires the ACTUAL-law occupation budget

    E_R=E int_0^T int |qbar(t,Z_t,w)-m|^2
                          min(1,|w|^sigma)nu(dw)dt.

It is not the unweighted Levy square action used by Girsanov. Its rank-one
reference is the constant m, so its Hilbert factor bound is structural.
By (SDO4), `E_R<=C T(D_H+1)` for ANY conservative full qbar kinetic law
with the stipulated even drift convention and a finite initial positive
beta moment. EAD therefore proves that its phase-time occupation has a
density rho and

    int_0^T int rho log_+rho <=C_T(1+D_H).             (SDO5)

The actual law is not replaced by a reference process. This statement
does not assert a density at every separately fixed terminal time, and
does not assert weak uniqueness when 2/3<=sigma<1.

At each fixed native classical stage a full qbar law exists by the usual
bounded-row, continuous-generator finite-annulus tightness construction.
One may use the established all-birth selection to continue the honest
UGL source law after its first true domain/height exit. Before that exit
qbar=q_U, and all original source, curvature and receiving-gap payments
remain exactly those of UGL/FSR. The continued full law obeys (SDO4),
regardless of which admissible continuation is selected, so (SDO5)
applies to that ACTUAL pasted law. Stopped occupation is dominated by
the full occupation and inherits its absolute continuity.

## 3. Conditional restarts and kinetic changes of scale

The pointwise bound (SDO3) survives conditioning on an initial tag or
any positive-probability past event at a deterministic time. A compact
conditional entrance gives the required moment bound without a factor
equal to the inverse event probability. For a kinetic dilation by
0<r<=1, EAD6.2 gives directly

    int |qbar(t,z,rw)-m|^2 min(1,|w|^sigma)nu(dw)
      =int_(|u|<r)|qbar(t,z,u)-m|^2 |u|^(-d)du
         +r^sigma int_(|u|>=r)|qbar(t,z,u)-m|^2 nu(du)
      <=C(D_H+1).                                    (SDO6)

In the annulus r<=|u|<1 use `(r/|u|)^sigma<=1`; the exterior tail is
finite by boundedness. Time-dependent Galilean translations only change
the sending base. Thus this fixed modified row has one restart- and
scale-uniform occupation modulus, depending on D_H, of the type used in
RGL/RCE. Its dependence on the sharp envelope metric is retained.

The distinction from an unconditional EXPECTED row budget matters:
TBE, source `9cebf8197fc83966993828eaef66c716821f5cbe`, explicitly
requires a deterministic locally integrable envelope when conditioning
on rare entrances. Here (SDO3) is a deterministic pointwise envelope,
so that specific rare-entrance problem is absent for a fixed metric.

## 4. No color contradiction follows yet

NUI32 only provides constant-accuracy active-color retention at a metric
fixed before alpha tends to zero. Its available error is

    2 B/H+2 C_gap B/(L-2H),     L>2H,

and the metric displacement is at most exp(-L). This makes A_Q, D_H and
the constants in (SDO5)--(SDO6) depend strongly on L. The saved RGL/TBE
rigidity theorems apply to an EXACT immutable spatial tag under their
actual law. A decoder with the displayed positive error is not such a
tag. Nor do these entropy estimates alone establish that quantitative
common receiving mass exceeds that error.

Consequently (SDO5) is a real additional regularity property of the
modified union selector for all orders below one, but it is not an
extension of the unrestricted target theorem to that entire range.
Any use in a native contradiction must still supply the exact
source-sensitive color comparison or a compatible quantitative
parameter choice. At orders sigma>=1, (SDO1) has no source-integrable
choice kappa<1, so this argument also stops at a precise order boundary.
