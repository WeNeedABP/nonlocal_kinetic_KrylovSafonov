# Source check: local Gaussian Krylov argument and the nonlocal interface

Date: 2026-10-30. Author: /root/sharp_current.
Status: primary-source check plus independently reconstructed algebra.
No unrestricted nonlocal occupation theorem is claimed.

## HZS1. Exact source and scope

Primary source: Zimo Hao and Xicheng Zhang, *Harnack estimates for
nondivergence kinetic equations*, arXiv:2609.15534v1, 14 September 2026.
Read the primary HTML at
https://arxiv.org/html/2609.15534v1, especially Lemmas 2.1--2.5,
Theorem 2.7 and equations (2.14)--(2.24).

The source studies existing kinetic Ito processes
`dX=V dt`, `dV=sqrt(2 A_t)dW`, with progressively measurable
`lambda I<=A_t<=Lambda I`; bounded velocity drift is added by Girsanov.
Theorem 2.7 asserts phase occupation in L^p for a structural p>1.
The mechanism regularizes the law of `(X_t-tV_t,V_t)` with a future
kinetic Gaussian, controls derivatives of the posterior diffusion
matrix by a Gaussian amplitude derivative, and telescopes a logarithmic
rectangle. Its finite-dimensional matrix coefficient is essential to
the displayed potential. No jump process or arbitrary mark-dependent
kernel is covered by this statement.

## HZS2. Independent scalar Hessian calculation behind the mechanism

The following algebra is reproduced directly, rather than accepted
because of the source's claimed conclusion. Let 1<p<2, let a positive
density f and a scalar signed density g solve the SAME constant
coefficient diffusion in an auxiliary parameter a,

    partial_a f=div(S grad f),
    partial_a g=div(S grad g),       S>=0,

and write B=g/f. Assuming smooth positive data and enough decay to
integrate by parts, differentiation of the perspective power yields

    -partial_a int g^2 f^(p-2)
       =int f^p [2 |grad B|_S^2
          +4(p-1) B <grad B,grad log f>_S
          +p(p-1)B^2 |grad log f|_S^2].

The integrand is EXACTLY

    [2(2-p)/p]|grad B|_S^2
       +p(p-1)|B grad log f+(2/p)grad B|_S^2.

It is nonnegative, with the first term retaining a positive coefficient
even as p decreases to one. Summing this identity over finitely many
matrix entries is legitimate and supplies a posterior-gradient budget.
Smooth approximation and positive regularization handle vanishing f
when a separately established integrable envelope permits them.

For an actual locally diffusive law, the matching physical derivative
of int f^p carries the factor p(p-1). This is precisely the small
factor that can absorb a potential boundary bounded by C int f^p.
The repository's PEA uses the nonlocal perspective Hessian to obtain
the corresponding small factor for an explicitly bounded Hilbert
coefficient factorization. The source therefore supplies a useful
primary local analogue, not an automatic enlargement of PEA's class.

## HZS3. Why Gaussian smoothing alone does not bridge stable jumps

Consider a constant symmetric stable velocity generator of order
0<sigma<2. Suppose an attempted regularization inserts a backwards
Gaussian covariance with strictly positive instantaneous variance e.
Even before any rough coefficient issue, the physical difference
generator on a velocity plane wave contains

    -lambda c_sigma |eta|^sigma+e|eta|^2.

For all e>0 it is positive at sufficiently large |eta|. Thus the
remaining physical operator is not a positive stable generator and
cannot supply the dissipative sign used in HZS2. Letting e be small
does not fix this all-frequency failure. A stable or other matched
order regularization is needed.

With matched stable copies, an arbitrary multiplier k(z,w) gives a
posterior indexed by every mark w. A natural finite measure on marks is

    m(dw)=(1 wedge |w|^2)|w|^(-d-sigma)dw.

The bounded row k(z,.) belongs to L^2(m), uniformly in z. However, the
physical commutator evaluates the posterior coordinate at the SAME
mark that translates the observation. A Hilbert potential controls
integrals over an independent mark coordinate. Diagonal evaluation is
not bounded on L^2(m): for any non-atomic m, functions supported in
shrinking neighborhoods have bounded prescribed value at a selected
point and arbitrarily small L^2 norm. Even restricting to continuous
functions does not make the evaluation norm uniform.

Consequently the generic inference

    bounded k(z,w)
       => bounded Hilbert factorization norm for all rows

is invalid. PEA/HFA correctly require an actual factorization with
bounded evaluation vectors. An independently supplied modulus or
factorization could repair this interface; merely repeating the local
matrix proof cannot.

## HZS4. Relation to this window's sharp-field route

CER's rows depend on the continuous field through clipped second
differences. That gives continuity in each nonzero mark, but its
available modulus and normalized Hessian need not be uniform in the
sharp exponent alpha. The Gaussian argument above does not supply that
missing uniform control. LSG also shows that partial sharp-modulus,
near-bit mean and quadratic-energy data permit logarithmic soft-source
variation at an explicit polynomial threshold.

The exact unclosed possibility remains an estimate using the full
ancient two-anchor geometry, or a signed primitive estimate adequate
for CPR's receiver identity. This source check neither proves nor
disproves either possibility.

Local repository comparisons inspected: `root_factorized_power_occupation.md`
(PEA, prior window), `current_lower_order_fourier_comparison.md` (LFC),
and `scalar_capped_receiver_primitive_source.md` (CPR).
