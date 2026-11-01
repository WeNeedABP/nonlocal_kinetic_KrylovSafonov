# Smooth normalized spacetime phases cannot sustain an occupation decoder

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: auxiliary consequence of the audited actual-law hypersurface
excursion theorem SHE. It extends the fixed smooth-phase part of FPT
to nonlinear spatial phases. It does not control arbitrary rough
normalized phases or arbitrary Borel carriers.

## NPD1. Hypotheses and a scalar pushforward theorem

Use the actual kinetic law and stable upper/small-mark lower bounds
of `stable_diagnostic_smooth_hypersurface_excursions.md`. Thus X'=V,
velocity has zero canonical drift and no continuous martingale, and
arbitrary predictable row dependence is permitted. Let rho denote its
occupation measure on an interior time strip. Set

    k=1 for sigma>=1;
    k a positive integer with k sigma>=1 for sigma<1.

Let U be an open spacetime region and let `phi(t,x)` be real and
C^(k+1) on U. Suppose phi has no spacetime critical point there:

    |partial_t phi|+|grad_x phi|>0 on U.              (NPD1)

For every finite signed measure `f rho` supported over U, with
`f in L1(rho)`, its pushforward by `(t,x,v)->phi(t,x)` is absolutely
continuous with respect to one-dimensional Lebesgue measure.

Proof. Set

    F(t,x,v)=partial_t phi(t,x)+v.grad_x phi(t,x).

It is C^k. At a zero of F, NPD1 forces `grad_x phi!=0`, and hence
`grad_v F=grad_x phi!=0`. SHE therefore gives `rho(F=0)=0` locally,
and exhaustion gives this throughout U.

For almost every path, `t->phi(t,X_t)` is locally absolutely continuous
while `(t,X_t)` stays in U, with derivative F(t,X_t,V_t) almost
everywhere. That derivative is nonzero for almost every such time,
by Tonelli and the preceding occupation statement. If N is a scalar
Lebesgue-null set, the one-dimensional area formula gives

    integral 1_N(phi(t,X_t)) |F(t,X_t,V_t)| dt=0.

Since F is nonzero a.e., its unweighted preimage has time measure zero.
The time set with `(t,X_t)` in U is open by continuity of X and is a
countable union of intervals, on which the local argument applies.
Multiplying by any integrable path weight and averaging proves the
claim. For a general signed f use its positive and negative parts.

In particular the Riemann--Lebesgue lemma gives, as |lambda| increases,

    integral f exp(i lambda phi(t,x)) d rho ->0.      (NPD2)

This is a pathwise area-formula consequence of the actual chronological
SHE theorem, not an assertion that the full spacetime occupation has
a density. Absolute continuity of all these one-dimensional images
does not imply that stronger statement.

## NPD2. Stability under compact normalized phase gradients

Let `lambda_j->infinity` and let phi_j be deterministic C1 real phases
on U such that their spacetime gradients converge locally uniformly
to those of the same phi in NPD1:

    partial_t phi_j -> partial_t phi,
    grad_x phi_j -> grad_x phi.                     (NPD3)

No convergence of their additive constants is required. Then

    exp(i lambda_j phi_j) ->0 weak-* in L-infinity(rho|U).  (NPD4)

Proof. First use a smooth compact test b(t,x,v) over U. For fixed
delta>0 let chi_delta vanish on |z|<=delta and equal one on
|z|>=2delta, and test the actual weak equation with

    Psi_j=b exp(i lambda_j phi_j)
                            chi_delta(F)/(i lambda_j F).

The transport derivative of the oscillatory factor contributes

    b exp(i lambda_j phi_j) chi_delta(F) F_j/F,
    F_j=partial_t phi_j+v.grad_x phi_j.

On the compact support, F_j-F tends uniformly to zero. The difference
from `b exp(i lambda_j phi_j) chi_delta(F)` therefore tends to zero
at fixed delta. Every derivative of the fixed amplitude under
`partial_t+v.grad_x` is finite and costs 1/lambda_j. The amplitude
has two bounded v derivatives (F is affine in v); its jump remainder
is bounded by `C_delta min(|w|^2,1)/lambda_j`. The actual stable upper
bound and evenness therefore make the integrated collision term
O_delta(1/lambda_j). C1 phases can be approximated on the compact
support in C1 when applying the smooth weak-test convention.

Thus the integral against the chi_delta-truncated test tends to zero.
The removed resonance term is bounded by

    ||b||_infinity rho(supp b intersect {|F|<=2delta}),

which tends to zero as delta decreases because SHE proved
`rho(F=0)=0`. First take j to infinity and then delta to zero.
Density of smooth compact tests in L1(rho|U), and the modulus-one
bound, prove NPD4. No small-ball estimate conditional on X is used.

The same proof works when the transport errors F_j-F merely tend
to zero in L1(rho) on every compact test support, provided the phases
are admissible in the weak equation. The uniform version NPD3 is a
simple deterministic sufficient condition with no law-dependent
regularity assumption.

## NPD3. Consequence and exact boundary

Cesaro averages of the phases in NPD4 cannot have a nonzero pointwise
limit on a positive-occupation set: apply dominated convergence on
that set and weak-* convergence to each supported L1 test. The same
conclusion follows by the subsequence criterion if every subsequence
of normalized gradients has a further subsequence converging to a
noncritical C^(k+1) phase satisfying the stated hypotheses.

This excludes a positive-time JFG-style Riesz decoder whose normalized
spacetime phases approach a regular noncritical phase, even with
nonlinear spatial dependence. It leaves open phases with unbounded or
noncompact normalized gradients, critical limits, and arbitrary Borel
decoders. The finite-stage frequencies in a fixed-terminal JFG
construction are not restricted by a uniform positive-time theorem
of this form. The original Hölder target and the source-time-averaged
TGI information gate remain unresolved.
