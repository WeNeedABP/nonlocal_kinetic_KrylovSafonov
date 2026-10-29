# An alternative compactness proof of the inherited small-contrast regime

Date: 2026-10-28. Author: /root/ihl_audit.
Status: alternative proof of an ALREADY ESTABLISHED repository regime,
using the audited sharp-failure and actual spatial-label reduction.
Independent audit: `entropy_compatibility_small_contrast_audit.md`.
No numerical contrast threshold or exponent is produced.

## Reconciliation with the inherited theorem

The inherited `../../small_contrast_holder.md`, SH1--SH6, already proves
the complete target for sufficiently small contrast, in every dimension
and order, with arbitrary Borel base, angular, and radial dependence.
Its current source blob is 7aef75dccbcd68275be69ba320bcf6bf25f04c4b;
the audited frozen proof blob is 4962c5331f142199a498714e2e0ec9a2bd78e2bb.
See also `../../small_contrast_holder_audit.md` and
`../../small_contrast_independent_audit.md`.

That proof uses actual finite-cutoff block couplings, a fractional-metric
contraction, and each marginal's own-stop comparison. It gives a contrast
threshold depending only on (d,sigma), independent of baseline amplitude,
and an explicit positive exponent, for example gamma/(1+sigma) with
gamma=min(1,sigma)/2. The argument below neither enlarges that coefficient
class nor improves those quantitative statements. Its contribution is a
different, shorter compactness mechanism: narrow amplitude intervals
survive the actual-law reduction and force a constant limiting generator.
It also independently checks that specific reduction interface.

## SCH1. Statement

Fix d>=1, sigma=2s in (0,2), and lambda>0. There exists
delta_*=delta_*(d,s,lambda)>0 such that the COMPLETE authoritative
target holds whenever its increment-even kernel satisfies

    lambda |w|^{-d-sigma} <= k(t,x,v,w)
                  <= (1+delta_*)lambda |w|^{-d-sigma}.       (SCH1.1)

There is no regularity, angular complexity, source-receiver symmetry,
or independence assumption on its Borel base dependence. The Holder
exponent and constant are structural, independent of that dependence.
The classical solution, bounded source, domains, and bounded measurable
whole-velocity exterior convention are exactly those of the saved
authoritative target. The dependence of delta_* on lambda is not
optimized here.

This does not settle an arbitrary fixed contrast Lambda/lambda. It is
proved by a compactness limit of vanishing contrast, not by asserting
that a fixed positive perturbation has an operator-norm smallness on
the possibly high-derivative classical failure profiles.

## SCH2. Choose the failure family with a common outer structural class

Suppose the statement is false. For every n the class with amplitude
interval [lambda,(1+1/n)lambda] then fails to have any uniform positive
Holder estimate of the target form. Apply STF/STE/DSC at exponents
alpha_n tending to zero, retaining the original classical equations.
All reductions can use the common outer stable interval [lambda,2lambda],
so their constants, initial compactness, and fixed comparison time
interval are uniform in n. Choose the exponents to obey the same
4alpha_n<beta<min(1,sigma) restrictions as in XIH2--5.

Galilean translations, kinetic dilations, and time reflection preserve
the smaller interval for each n. In ROR's original classical realization,
extend every unused coefficient row by the SAME baseline
lambda |w|^{-d-sigma}; repair exceptional values with that baseline;
and replace sufficiently small increments by that baseline. These
choices retain the smaller interval. The small-jump replacement radius
is chosen after the individual classical Hessian bound exactly as in
ROR/XIH3, so its martingale residual still tends to zero.

The closed convex amplitude constraint [lambda,(1+1/n)lambda] also
survives the relaxed-control passage for that fixed n. One can see this
directly on every annulus by weak convergence of bounded densities, or
by the uniform generator estimate in SCH3 below. Thus no hidden
dependence on x, v, or a rough row survives at order larger than 1/n.

Keep LSP's one fixed finite even channel

    J(w)=a(1+|w|)^{-d-sigma},  0<a<=lambda/2,

as a separately marked Poisson channel already in the finite-interlacing
realizations. The augmented count passage and no-count change of law
are precisely XIH4; that argument does not require position independence.
It identifies the particular residual laws Q_n used by LSP. Their
actual predictable residual rows have the form (the relaxed row may
depend on the past path omega, not only on the current phase)

    k_n(t,omega,w)-J(w),
    0 <= k_n(t,omega,w)-lambda|w|^{-d-sigma}
                         <= (lambda/n)|w|^{-d-sigma}.       (SCH2.1)

The bounded clipping/classification estimates of MRP/LSP use the common
outer bounds and are unchanged. Passing to a subsequence gives the
actual limiting law Q with a nontrivial initial tag I in {0,1} and

    I=chi(t,X_t) for dt times Q almost every point.          (SCH2.2)

Both initial tag probabilities remain positive. This is exactly LSP's
immutable spatial label; no whole-monokinetic premise is added.

## SCH3. The limit generator is the constant residual Levy generator

Put

    k_0(w)=lambda|w|^{-d-sigma}-J(w).

It is even, independent of every base variable, and bounded below by
(lambda/2)|w|^{-d-sigma}. For each smooth compact phase test psi,
centered second differences and (SCH2.1) give the uniform bound

    |(I_{k_n-J}-I_{k_0})psi(t,x,v)|
       <= (C lambda/n)(||D_v^2 psi||_infinity
                                      +||psi||_infinity).  (SCH3.1)

This estimate concerns FIXED smooth tests, not the sharp profiles.
It remains valid for relaxed rows. The constant operator I_{k_0}
maps such tests to bounded continuous functions; its transport part
is also bounded and continuous on their phase support. The same
localized martingale-problem passage used in LSP therefore identifies
Q's generator as

    A_0=-v.grad_x+I_{k_0}.                               (SCH3.2)

The initial tag can be retained in all bounded past tests, so (SCH3.2)
also holds after conditioning on either initial tag. There is no
nonconstant relaxed coefficient left to identify and no Markov
selection assumption is needed.

## SCH4. A bounded exponential martingale gives smooth tagged X laws

Define the Levy exponent

    Psi(zeta)=integral [1-cos(zeta.w)] k_0(w)dw.

The lower stable bound gives Psi(zeta)>=c lambda |zeta|^sigma.
For fixed t>0 and xi in R^d, the backward function

    F_r(x,v)=exp(i xi.(x-(t-r)v))
                  exp(-integral_r^t Psi((t-a)xi) da)

solves (partial_r+A_0)F_r=0 and has modulus at most one.
Stop first at the phase exit time tau_R. Cutoff localization gives the
martingale identity for F stopped at tau_R; the cutoff can be removed
on that stopped interval because the Levy tail is integrable and the
small-jump Taylor remainder is integrable. Then tau_R tends to infinity
almost surely on every fixed finite time interval by the compact
containment already available in LSP. Since |F|<=1, bounded convergence
gives the unstopped identity, without any first-moment assumption when
sigma<=1. Equivalently this is the elementary
constant-characteristics exponential martingale identity. It yields

    E_Q[1_{I=i} exp(i xi.X_t)]
       =E_Q[1_{I=i} exp(i xi.(X_0-tV_0))]
                   exp(-integral_0^t Psi((t-a)xi) da).

Consequently

    |E_Q[1_{I=i} exp(i xi.X_t)]|
       <= Q(I=i) exp(-c lambda t^{1+sigma}|xi|^sigma).       (SCH4.1)

The right side is integrable against every polynomial in xi. Thus
each tagged spatial marginal has a smooth density at every positive
deterministic time. No phase density or regularity was required of
the prelimit laws.

## SCH5. The spatial label is impossible

The limiting residual kernel retains a positive stable lower bound.
TFS, applied after conditioning on each positive initial tag, gives
full spatial support to both tagged marginals. Choose one positive
time at which (SCH2.2) holds. At that time the two marginals must be
mutually singular, yet both have continuous densities and full support.
An open ball where the first density is positive has positive mass
for the second; continuity then gives a smaller ball where both are
positive. This contradicts mutual singularity.

The assumed failures for every decreasing contrast are therefore
impossible. Some delta_*>0 admits the structural Holder estimate,
and STF/STE's time bridge gives the complete Euclidean conclusion.

## Dependencies and exact scope

The interface is the same audited STF/STE/DSC/ROR/MRP/LSP/TFS chain
listed in `position_independent_exact_holder.md` (XIH). In particular
STF is 57d7ff97ea1dae8403c456dd7110cf5ccba3e067; STE is
800102ec97210971352de9ebe2aa188db6b94653; DSC is
52f3a6d31e45c9a9a6929c5ef13cd18dcc0c441c; ROR is
e1d7c45d9de47a7899638bd64c6e40d005e209c3; LSP is
53b1d4f0834eea384c37f89073fa6bfefc0299f6; and TFS is
4485189182ba4780faeb435e6d169f94bf32ab90.

Unlike XIH, no NDF estimate is used on the varying rough laws.
Vanishing contrast is used only to identify the final constant
generator. The theorem does not yield an explicit positive threshold,
does not establish a global coupling Lyapunov profile, and does not
resolve the unrestricted fixed-contrast target.
