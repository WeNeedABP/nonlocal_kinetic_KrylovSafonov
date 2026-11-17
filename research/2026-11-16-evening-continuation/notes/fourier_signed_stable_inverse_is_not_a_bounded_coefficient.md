# Signed stable aggregation need not be a bounded scalar coefficient

Date: 2026-11-17 UTC. Author: `/root/fourier_contrast`.
Identifier: **SAG26**, version 1.
Status: exact finite-head initial-snapshot calibration; independent
audit required. No occupation or target counterexample is claimed.

SMT and MPT show why a positive markwise potential can discard exact
cancellation. A natural next proposal is to integrate the signed
physical mark action first, then apply the inverse of one reference
stable generator. This note tests that specific proposal. Its output
is not a uniformly bounded scalar coefficient, even for arbitrarily
small fixed contrast. The normalized sender symbol remains bounded;
the loss occurs when its frequency dependence is converted into one
scalar adjoint numerator.

The construction is at a genuine smooth initial law for a smooth
finite-head actual row. It makes no statement about a native near-bit
package, positive-time spatial occupation, or the regularity target.

## 1. Full stable rows on the circle

Let 0<sigma<2 and normalize the full even Levy measure

    nu(dw)=c_sigma |w|^(-1-sigma) dw

so the reference operator L0 on the 2pi circle satisfies
L0 cos(nv)=-|n|^sigma cos(nv). Choose a nonzero even function
b in C_c^infinity(R), 0<=b<=1, supported where
1<|w|<3/2. Put n_j=2^j. The supports of b(n_j w) are
pairwise disjoint.

Fix a0>delta>0, and for an arbitrary finite J define

    q_J(v,w)=a0-delta sum_(j=1)^J b(n_j w) cos(n_j v).
                                                               (SAG1)

This is smooth, even in the physical increment w, and has the SAME
full stable bounds

    a0-delta <= q_J <= a0+delta                         (SAG2)

for every J. No physical tail is removed. One can construct the law
by a homogeneous lower baseline plus a finite state-dependent
positive jump channel: subtract delta times the union of the J
annular supports from the a0 baseline, and put the nonnegative
remaining annular row into the finite channel. The latter has finite
intensity for each J. Interlacing gives the ordinary actual process
and its unique finite-channel perturbation semigroup.

Use normalized Haar measure dv/(2pi), so its initial density is f=1.
Let R_J=L_(q_J)^*1 be the exact forward derivative at this initial
law. Define

    B_sigma=int b(z)(1-cos z) nu(dz)>0.

The change of variables z=n_j w and the odd sine cancellation give

    R_J(v)=delta B_sigma sum_(j=1)^J n_j^sigma cos(n_j v).
                                                               (SAG3)

Indeed the contribution of one mark band to the adjoint derivative is

    -delta int b(n_j w)
       [cos(n_j(v-w))-cos(n_j v)] nu(dw)
       =delta B_sigma n_j^sigma cos(n_j v).

All integrals in this calculation are finite annular integrals. The
homogeneous full stable baseline has zero Haar derivative.

## 2. Inverting the reference stable operator

Suppose one records this signed aggregate as

    R_J=L0 H_J,

and fixes the otherwise arbitrary constant of H_J by
int H_J=a0. Fourier inversion is exact and yields

    H_J(v)=a0-delta B_sigma sum_(j=1)^J cos(n_j v).
                                                               (SAG4)

Consequently

    H_J(0)=a0-delta B_sigma J.                         (SAG5)

There is no structural constant C depending only on sigma,a0,delta
such that |H_J|<=C f, or such that H_J>=0, for all these actual
rows and their common initial input. Altering the additive constant
does not produce a uniformly bounded range: the mean-zero part of
H_J has value -delta B_sigma J at zero and mean zero, so its
oscillation is at least delta B_sigma J.

This remains true after a common positive Gaussian observation.
For the circle heat semigroup G_theta=exp(theta partial_v^2),
f_theta=1, R_(J,theta)=G_theta R_J, and

    H_(J,theta)=a0-delta B_sigma
                  sum_(j=1)^J exp(-theta n_j^2) cos(n_j v).
                                                               (SAG6)

Whenever 0<theta<=n_J^(-2),
H_(J,theta)(0)<=a0-exp(-1)delta B_sigma J. Thus the failure
is not caused by taking a zero observation blur before the algebra.

The example is also available from an honest full-real kinetic
initial law. Take independent compactly supported nonnegative smooth
X0,V0 whose periodizations are Haar on the 2pi circle, and use the
periodic row SAG1. Such densities are obtained by convolving the
uniform density on one period with a compact smooth probability.
The wrapped initial phase law is Haar product, and SAG3 is its exact
initial velocity derivative; the kinetic transport derivative of
that initial wrapped density is zero. This statement is only at the
initial snapshot. Unlike the balanced SMT row, SAG1 is not asserted
to preserve Haar at positive physical times.

## 3. What remains bounded: the sender symbol

For every real xi!=0 set

    a_J(v,xi)=|xi|^(-sigma)
               int (1-cos(xi w)) q_J(v,w) nu(dw).
                                                               (SAG7)

The pointwise bounds SAG2 and stable normalization give

    a0-delta <= a_J(v,xi) <= a0+delta.                 (SAG8)

Thus integrating the signed mark action has not destroyed the
ellipticity of the sender symbol. At integer Fourier frequencies the
backward generator is the operator with symbol
-a_J(v,n)|n|^sigma. If Op(a_J) denotes this left-quantized periodic
operator, the adjoint identity is

    L_(q_J)^* f = L0 [Op(a_J)^* f].                    (SAG9)

Its canonical scalar aggregate H is therefore an ADJOINT operator
applied to f, not a bounded pointwise multiplier of f. SAG4 shows
that bounded positive sender symbols do not make this adjoint
operation positive or bounded on constant densities. It is invalid
to replace the frequency-indexed symbol by a scalar conditional
expectation while retaining SAG9.

## 4. Provenance and remaining scope

SMT, source
`research/2026-11-13-continuation/notes/actual_stationary_multiscale_mark_telescope_obstruction.md`,
blob `d89d9d3fd760f6ad426570d90a2baad3838e5df0`, already explains why
the signed mark action must be retained before the positive
coefficient-energy bound. Its balanced annular row has zero actual
Haar current and a divergent positive moving-mark potential. SAG
uses an unbalanced nonnegative annular profile to test the next
single-scalar inverse-generator proposal. Neither calculation
excludes a frequency-indexed or genuinely dynamical potential.

The exact linear signed heat algebra is inherited OCL, source
`research/2026-10-30-second-window/age_old_coefficient_linear_heat_identity.md`,
blob `8001060d2abef3b0f6d9862c37370e3d6d745613`. It retains the small
power factor in matching finite directional coefficient terms and
also retains all adverse auxiliary faces. This note does not claim
that algebra as new or provide its missing nonlocal assembly.

General full-phase positive-power occupation is already excluded by
the inherited AVS actual autonomous-velocity construction. Any
positive occupation objective in the current unrestricted program
must be stated for the actual X-time projection. SAG does not
disprove such an estimate: its row is spatially homogeneous, a class
where much stronger spatial regularity is inherited.

