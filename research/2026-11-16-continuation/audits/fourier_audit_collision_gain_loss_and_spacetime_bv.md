# Audit of bounded observed collision loss and spacetime BV

Date: 2026-11-16 UTC. Reviewer: `/root/fourier_extension`.

CANDIDATE_VERSION: CBV v1,
`../notes/native_collision_gain_loss_and_spacetime_bv.md`,
Git blob `bd13a1dcc45cfee687e7378fe47dd493a7c74241`.

VERDICT: **CHECKED / NO_GAP_FOUND in the finite-rate auxiliary theorem.**
The result bounds the actual observed collision current and gives local
spacetime BV for the live densities. It does not estimate the true exit
measure by the live density or identify its posterior trace.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker written reconstruction,
not formal verification or blinded external review. I previously audited
OAH, LBE, CAP, OPD and LBV, and authored EOF. The author sent the proposed
CBV consequence before this review. I read the complete frozen candidate
and checked its displayed adjoint, hinge-distribution and BV arguments.

## 1. Exact current and bounded loss

At fixed original path and xi, the actual frozen row a(w) is independent
of the auxiliary parameter e and is even. The natural parameter operator
has jump rate a(w)G(e+w)/G(e), G(e)=g_*(v+e). Its reversible measure
is G(e)^2 de. At positive physical cutoff its total rate is uniformly
finite. The detailed-balance change of variables is therefore valid
against the finite mass m, and gives exactly

    F=G^2 L_a^G(m/G^2).

The prefix is the same full-law weight W as in OAH; no trajectory or
receiving physical state has been substituted. The map from (e,xi) to
(y,z) has unit Jacobian, so integrating this expression over the
nonnegative original color-path measure gives the observed signed
density F_i. Its absolute integrability at fixed cutoff follows from
the finite natural rate before the adjoint change and the same rate
after detailed balance.

OAH's pointwise lower adjoint estimate gives F>=-Cm path by path.
Positive mixture yields F_i>=-C g_i. Testing the original natural
generator on one gives zero, and the established absolute integrability
permits this conservation calculation after mixture. Hence

    int F_i=0,
    ||F_i||_1=2||(F_i)_-||_1<=2C||g_i||_1.

This proves CBV3--4. Writing F_i=P_i-Cg_i with P_i>=0 is only a
gain/loss decomposition of this current. It does not supply a common
closed Markov operator for the observed vector. The candidate states
this limitation correctly.

## 2. The direct hinge check retains the boundary distribution

With B=A(e)(Le-xi)_+, ground conjugation gives
F=G L_a B-B L_a G. For each fixed xi>0,

    D_e^2 B=A''(Le-xi)_+ +2L A'1_(e>xi/L)
                                 +L A delta_(xi/L)(de).

As a joint measure in (e,xi), the last term is
L^2 A(e) delta_(Le)(d xi)de, because
delta(e-xi/L)=L delta(xi-Le). This verifies the factor L^2 in CBV6.
It is a positive hinge contribution, and it is not omitted or treated
as a bounded classical second derivative.

Integrating in xi>0 produces respectively
L^2 e^2/2, 2L^2 e and L^2 on e>0. Relative derivative bounds on A,
the uniform prefix bounds and LBV's k=0,1,2 convolution estimates
give CBV7. For small marks, the distributional second-difference
integral formula is legitimate for these finite weighted derivative
measures. Shifting G by at most |w|<=1 changes it by a bounded
factor, so the integral is at most C|w|^2 L^2. This is integrable
against the stable small-mark measure for sigma<2.

For large marks, move the receiving e variable first. The integral
of G(e-w) against the stable large-mark measure is at most C G(e)
by the same Student convolution bound. It pays the full receiving
tail. The ground potential bound |L_a G|<=CG pays the second term
in CBV5. Thus CBV8 is valid without a physical velocity moment or
an omitted shear/mark tail.

## 3. Distributional forward equation and BV consequence

The live observable has y'=z between physical jumps and only z jumps
at collisions. Its forward equation is therefore

    D_r g_i+z D_y g_i=F_i+b_i-l_i.

The birth and true-anchor exit measures are those of the same literal
cohorts; no terminal face has been moved. Their integrated masses are
uniformly bounded. CBV4 controls F_i in global spacetime L1, while
LBV gives integrable bounds for g_i, its observed-velocity derivative
and its spatial BV variation. On a compact phase set, z is bounded,
so z D_y g_i is a finite measure with uniformly bounded variation.
The displayed equation then gives the stated uniform local bound
on D_r g_i. All three coordinate derivatives are locally finite
measures, proving CBV10.

Applying the BV translation estimate after multiplication by a smooth
spacetime cutoff gives an order-h local time-translation bound.
This strengthens, and is consistent with, LBV's earlier h^(1/5)
bound. It also gives the same local L1 subsequential compactness.
There is no need to assume convergence of the coefficient fields or
physical phase densities.

## 4. Scope of the remaining trace problem

The right-hand side still contains l_i as a separate positive measure.
Bounded collision loss F_i>=-Cg_i says nothing of the form l_i<=Cg_i.
BV compactness permits singular derivative measures and does not
make a family of exit measures uniformly absolutely continuous.
In particular the upper-edge measure from LBV's triangular kernel
survives the distributional calculation.

The almost-everywhere bulk representative of a posterior need not
specify the trace selected by such an exit measure. The exact
cross-entropy exit pairing and its terminal-prior Bregman defect
therefore remain independent obligations. CBV is a stronger bulk
input for a future trace argument, not a closure of that argument.

Earlier checked proof versions: OAH v1
`eb2dc051f52601f84d0b8ad0976a5fc6f3d34f87`; LBE v1
`be9aeab9a924aa015c31f7709c6ef603f539b709`; LBV v1
`bfc593a359f1d2b177d291430c2758b09348b1dc`, with joint OPD/LBV
audit `84ffabf573a7d65c46b215a860270c8a1da2b247`.
