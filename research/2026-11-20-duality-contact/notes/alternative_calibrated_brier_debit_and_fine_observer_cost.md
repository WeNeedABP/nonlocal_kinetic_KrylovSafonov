# Calibrated minority stability and the full Brier current: exact scale interface

Date: 20 November 2026. Author: `/root/duality_alternative`.
Identifier: **CBD35**, version 1.
Status: direct consequence of exact earlier lemmas, with the missing
same-law scale comparison retained. No new full-mark Brier theorem is claimed.

## 1. Recovered full-mark result

PBS29, `research/2026-11-18-morning-continuation/notes/native_positive_brier_square_and_prior_heat.md`,
blob `208b71a3c871059dfeadddb36c26dec525af736c`, was read completely together
with its exact matching review
`research/2026-11-18-morning-continuation/audits/audit_entropy_positive_brier_square_and_prior_heat.md`,
blob `ca80879166b6ef1474bf3a34ba39da3a66b0ab80`.

For original immutable-colour forward populations observed by the compatible
positive kinetic smoother at age e, let

    P=P0+P1, pi=P1/P, U=pi(1-pi), B=int P U.

With full even original coefficient rows in [ell,Lambda] and their contrast
R retained, PBS29 proves the actual paired-current estimate

    (partial_t-partial_e) B
       >= (ell/2) D_vertical
                     -[C R^2/(ell e)] int P U^2.       (CBD1)

The statement includes its declared compatible observer flow and justified
full-space/true-sink balance. A different positive observer satisfying its
small-shift condition gets the spatial first-variation estimate; its time
comparison must separately use that observer's actual transport commutator.
The second factor U is already in PBS29. Rediscovering it is not a new result.

For reference, its decisive algebra is the paired integrand

    (AP+A'P') (pi'-pi)^2/2 +(W'-W)(pi'-pi),
    W=P U(A1-A0).

Completing the square retains `(AP+A'P')(pi'-pi)^2/4` and charges
`|W'-W|^2/(AP+A'P')`. The small-mark relative derivative bound gives
`C R^2 e^(-2/sigma)|w|^2 P U^2/ell`; for all large marks weighted
Cauchy gives `C R^2[PU^2+P'(U')^2]/ell`. The complete stable integral
therefore has the real price e^(-1). No outer likelihood ratio is needed.

## 2. What SHS calibration actually buys

SHS34, exact blob `0ddfcfc7eb8586835fb960a6539e83c024688fa4`, gives for its
ACTUAL globally near-optimal observed family

    int_0^T int P |m-theta|^2 <= C alpha,
    m=min(pi,1-pi), theta=alpha d_alpha/T, int_0^T int P<=T.

Because `U=m(1-m)<=m`, the direct elementary consequence is

    int_0^T int P U^2 <=2 T theta^2+2 C alpha.        (CBD2)

This accommodates changes of which original label is the local minority;
there is no assumption that pi itself is globally near theta. Under an
actual-law application of CBD1 at this SAME observer, CBD2 bounds the
time-integrated adverse term by

    C (theta^2+alpha)/e.                            (CBD3)

The statement is an interface: SHS's optimizing rows may have a large finite
upper bound. Applying a current inequality to those rows must retain that
upper-bound dependence. Conversely, a bounded original-row prefix has the
structural constants in CBD1 but is not automatically the calibrated actual
carrier in CBD2. It requires its own stability estimate before CBD2 can be
used on that prefix. No exchange between these populations is made here.

## 3. The prescribed fine observer prevents the naive short-time inference

SHM34, exact blob `b59e8052e8ea0154f106f08572b0ac8d742162dd`, chooses the
positive observation age

    e_alpha=alpha^(4 sigma/alpha)

so that its full native metric-noise moment is O(alpha^4). For
`d_alpha=alpha^(-kappa)`, `1/2<kappa<1`, one has
`theta^2=alpha^(2-2kappa)/T^2`. Consequently CBD3 at that declared observer
is not a polynomially small debit. For every fixed N,

    alpha^N/e_alpha -> infinity as alpha ->0.       (CBD4)

Indeed its logarithm is `(N-4 sigma/alpha) log(alpha)`, which tends to
positive infinity. Thus replacing the generic Brier loss by its true second
minority factor does not by itself yield the polynomial original-prefix
gain needed against OPE/HAC. The constants and age cannot be suppressed.

Following a positive physical-time prefix while changing e requires the
entire same-law characteristic or time/age rectangle, including the actual
future observer and all source/exit faces. SHS supplies a calibration at its
declared positive age, not automatically at every larger age along that
rectangle. Likewise OPE's original-prefix comparison does not identify its
prefix posterior with the optimizer's posterior.

## 4. A useful exact large-mark check

At one output with densities `(a0,a1)`, let `P=a0+a1`, `u=a1/P`,
`U=u(1-u)`, and rates `A0,A1>=ell`. Put `Abar=(1-u)A0+u A1` and
`M(a0,a1)=a0 a1/P`. The exact homogeneous tangent identity is

    M(A0 a0,A1 a1)-DM(a0,a1).(A0 a0,A1 a1)
       =-P U^2 (A1-A0)^2/Abar.                    (CBD5)

To verify, divide by P U and use

    Abar [u A0+(1-u)A1]=A0 A1+U(A1-A0)^2.

Homogeneous concavity bounds the full incoming first variation below by
`M(A0 a0,A1 a1)` after its literal receiver integration. Hence the same
quadratic-minority large-mark debit can also be seen directly through CBD5.
It does not assume that the input and output coefficient posteriors coincide.
Its small-mark counterpart still needs the genuine paired cancellation.

## 5. Primary-source mechanism and what it does not supply

The primary HTML of Loher--Mooney--Mouhot--Niebel--Silvestre--Zhu,
*An Aleksandrov estimate for kinetic equations with rough coefficients*,
arXiv:2610.13921v1, 9 October 2026, was inspected at Sections 3--8:

https://arxiv.org/html/2610.13921v1

Section 7 uses the auxiliary Gaussian matrix
`M_e=[[a e^2 I,b e I],[b e I,c I]]` and the flowed matrix
`G_e=[[-b e^2 I,-c e I],[-c e I,B_e]]`, with
`B_e=(A rho)_e/rho_e`. Conditions `ac>b^2` and `-lambda b>c^2`
give its two required coercivities; the two-solution Pearson identity pays
the finite matrix-coefficient derivative term. Its Theorem 1.1 is local
second-order. Nothing in that source bounds the full nonlocal mark-indexed
posterior diagonal or supplies the missing original-law prefix estimate.

Niebel, *A new proof of the transfer of regularity for kinetic equations*,
arXiv:2605.13582v1, was inspected at its introduction and Section 2.2:

https://arxiv.org/html/2605.13582v1

Its representation (2.6) separates the divergence source, lower-order source,
and velocity-gradient input along critical kinetic trajectories. It supplies
a transfer mechanism once those source norms exist; it does not create those
norms for the original nonsymmetric-source/receiver kernel. SCT34 already
implements a source-paid nonlocal current analogue while retaining the
distinct coloured coefficient residual.

Next executable question: obtain a lawful bound on the squared-minority
debit integrated along one ORIGINAL-prefix/time--age rectangle at a usable
age, or prove a positive full-phase communication gain by a different same-law
comparison. Calibration at one very fine age cannot substitute for this.
