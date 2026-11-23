# PBE36 — Literal periodic invariant phases cannot encode a backward counterexample

21 November 2026 UTC. Author: `/root/direct_proof`.
**New scoped classical-solution theorem and counterexample test;
independent audit requested. The unrestricted target remains open.**

Root requested a direct attempt to convert CSI/GFO concentration into a
fixed-tuple counterexample to the original backward Holder estimate.
For the most literal encoding there is an exact obstruction before any
homogenization limit: a fixed velocity period in BOTH the row and the
classical solution forces a uniform spatial Lipschitz estimate. Ordinary
nondegenerate nonlocal parabolic regularity then supplies a positive
joint exponent. Arbitrary space/time dependence of the phase does not
evade this calculation.

This does not cover a nonperiodic solution in a periodic environment,
macroscopic velocity cutoffs with uncontrolled commutators, or a period
which changes with time or position. Those are actual additional
construction obligations, not conclusions of the forward concentration
example.

## 1. Exact target and fixed-period hypothesis

The authoritative target is `docs/research/TARGET.md`, blob
`7cec0ec9965a2ec783f4c80b2af915ee29632f24`, with its complete original
marked statement. Write sigma=2s. In the target's original orientation,

    f_t+v.grad_x f=L_k f+h,
    L_k f=PV integral [f(t,x,v+w)-f(t,x,v)]
                              k(t,x,v,w)|w|^(-d-sigma)dw.       (B1)

Keep the full target domain, classical solution, bounded global velocity
values, bounded source, increment evenness and fixed lambda,Lambda.
Suppose additionally that for each coordinate j there is a CONSTANT
period P_j in (0,1/8] such that

    f(t,x,v+P_j e_j)=f(t,x,v)                          for all v,
    k(t,x,v+P_j e_j,w)=k(t,x,v,w)                    for every w, (B2)

whenever the two sending velocities in the second line are legal.
The periods may depend on the member of a sequence, and may tend to
zero. They do not depend on t or x. The row may otherwise be arbitrarily
measurable in (t,x,v,w). No source/receiver symmetry is added.

### Proposition B1

Under B1--B2,

    |partial_(x_j) f|<=16 ||h||_infinity
                 on (0,1] x B_1 x B_(3/4).                    (B3)

There are alpha>0 and C<infinity, depending only on the original
structural tuple, for which the FULL target Holder estimate holds for
this subclass. Neither constant depends on any P_j or on the source
phase patterns.

### Exact transport proof

Choose the integer m_j=ceil[1/(8P_j)] and put a_j=m_j P_j. Then
`1/8<=a_j<=1/4`. For |v|<3/4, both v and v+a_j e_j are legal.
The constant-period identity makes f_t and grad_x f periodic. The
FULL collision operators also agree: at every receiving w, both the
solution increment and the source row agree under the same shift.
Subtracting the two original equations gives exactly

    a_j partial_(x_j) f(t,x,v)
               =h(t,x,v+a_j e_j)-h(t,x,v).                    (B4)

This proves B3. If the source bound is initially only almost everywhere,
the identity holds off the union of two null sets; continuity of the
classical spatial derivative extends B3 throughout the interior.
No derivative of the row, averaging against an invariant measure,
or replacement of physical velocity by its circle projection occurs.

In particular, when h=0 this periodic subclass is independent of x on
the interior velocity region. The literal real transport v is exactly
what enforces that conclusion.

## 2. The joint target estimate in this subclass

Fix x. By B3 the same classical function of (t,v) satisfies

    f_t-L_k f=h-v.grad_x f,
    |h-v.grad_x f|<=C_d ||h||_infinity
                                      on |v|<3/4.             (B5)

It therefore satisfies the two nonkinetic parabolic extremal
inequalities with the fixed even stable class. The standard Holder
theorem for those inequalities gives, uniformly in this fixed x,

    |f(t,x,v)-f(s,x,u)|
       <=C (||f||_infinity+||h||_infinity)
                      (|v-u|+|t-s|^(1/sigma))^alpha_0         (B6)

on the target interior, for a structural alpha_0>0 which can be
decreased below min(1,sigma). A velocity cutoff equal to one around
B_(1/2), supported inside B_(3/4), is legitimate here if needed for
the theorem's weighted-tail continuity convention. At a sending point
where that cutoff is one, the deleted full receiving tail is bounded
by C||f||_infinity because its distance is a fixed positive number.
Thus no additional exterior time regularity is assumed. Fixed small
parabolic cylinders with radius chosen so its sigma-power is below
the positive time buffer cover the desired region; their constants
depend only on the structural tuple.

Combining B6 with the spatial Lipschitz estimate B3, using the straight
segment in B_(1/2), gives the requested Euclidean estimate with, for
example,

    alpha=min(alpha_0,alpha_0/sigma,1/2)>0.                    (B7)

The external input was checked in the PRIMARY paper:
H. Chang Lara and G. Davila, *Regularity for solutions of non local
parabolic equations*, arXiv:1109.3247v2, 16 May 2012,
Theorem 5.1 (PDF page 26), and Section 2.3's L0 definition.
<https://arxiv.org/pdf/1109.3247>.
The theorem concerns the two extremal inequalities, so it does not
require continuity of the present row. Its `(2-sigma)` normalization
is matched by choosing the paper's ellipticity parameter at least
`max(1,Lambda/(2-sigma),(2-sigma)/lambda)`; sigma is fixed here.
This use is solely the ordinary nonkinetic theorem, not a claimed
external resolution of the kinetic target.

## 3. Application to the proposed microscopic invariant-phase code

In d=1 take ANY finite integer frequency list n_j from CSI/GFO, with
disjoint shells, and a fixed ell>0. Let theta(t,x) be an arbitrary
phase function for which the proposed solution is classical. The row

    k(t,x,v,w)=a0+epsilon0 sum_j
      1_(1/n_j<=|w|/ell<2/n_j)
                      cos[n_j(v/ell-theta(t,x))]              (B8)

has the same fixed lambda,Lambda bounds and evenness as GFO. Its
velocity period is P=2*pi*ell, regardless of how rapidly theta varies
in x or t. Every proposed profile

    f(t,x,v)=F(t,x,v/ell-theta(t,x)),
                    F(t,x,.) 2*pi-periodic,                  (B9)

has that same CONSTANT velocity period. If P<=1/8, Proposition B1
applies with constants independent of ell, the number of shells,
their frequency ratios, and theta. Thus this entire literal periodic
encoding class cannot refute the target at one fixed tuple.

This includes using the finite-N invariant density itself, a bounded
decoder of it, or a smooth nonlinear periodic decoder, provided it is
inserted as the classical function B9. It does not assert that every
backward solution generated by the row B8 remains velocity-periodic:
the literal transport usually destroys that property. Assuming that
periodicity without checking B4 would be precisely the error.

There is also an explicit forcing cost for the most direct density
profile. Let rho_N be the smooth invariant density relative to
normalized Haar measure, so its Haar mean is one. Put M_N=max rho_N
and take

    f(t,x,v)=rho_N(v/ell-theta(t,x))/M_N.                       (B10)

At a phase maximum y_* all its local phase derivatives in B1 vanish,
so `f_t+v f_x=0`, irrespective of theta_t and theta_x. The source
there is exactly `-ell^(-sigma)L_N(rho_N/M_N)(y_*)`.
For M_N>=4, choose r=4*pi/M_N<=pi. Periodicity and nonnegativity give

    integral_(-r)^r rho_N(y_*+u)/M_N du
                          <=2*pi/M_N=r/2.

The lower original row then proves

    ||h||_infinity
       >=c_sigma lambda ell^(-sigma) M_N^sigma.               (B11)

Indeed the integral of `1-rho_N/M_N` on that interval is at least r,
and its stable weight is at least r^(-1-sigma). For small P, an
interior velocity realizes y_* at every fixed (t,x), and the residual
is continuous for a smooth phase, so this is also an essential-supremum
bound. GFO gives `M_N>=integral rho_N^2 >=(1+a_*^2)^N` by its positive
Fourier system. Hence the normalized invariant peaks come with a
rapidly increasing bounded-source norm; they are not free backward
solutions. B11 alone is not offered as a complete exponent estimate
when P is too large for B3.

## 4. The exact backward/adjoint Fourier distinction

For the unshifted scalar GFO row, let

    psi(k)=c_sigma |k|^sigma,
    psi_j(k)=n_j^sigma q(k/n_j).

The actual BACKWARD action on a single Fourier mode is

    L_N exp(i k v)=-a0 psi(k)exp(i k v)
       -(epsilon0/2) sum_j psi_j(k)
                   [exp(i(k+n_j)v)+exp(i(k-n_j)v)].           (B12)

In particular L_N 1=0 exactly. The stationary relation used by GFO is
obtained by integrating B12 against the invariant probability; it is
a relation among its adjoint Fourier coefficients. It is not an
eigenfunction equation for that density under L_N.

For |k|<=n_j, `1-cos z<=z^2/2` gives

    psi_j(k)<=C_sigma k^2 n_j^(sigma-2).                       (B13)

Thus generating a much finer backward velocity mode from a fixed
coarse mode has a small multiplier. In the elementary single-mode
resolvent comparison, division by the diagonal damping at k+-n_j
when n_j>=2|k| gives an additional bound `C(k/n_j)^2`.
This is the opposite direction from the positive stationary
coefficient path in GFO. B13 is not an all-order bound for an arbitrary
spatiotemporal Fourier network; no such bound is silently claimed.

## 5. What remains open for this counterexample lane

The actual CSI/GFO family does not by itself provide a bounded
classical f with a uniformly bounded source and a Holder failure.
The direct invariant-profile encoding B8--B10 is excluded as a
fixed-tuple all-exponent counterexample by B3--B7. The explicit
backward Fourier formula also prevents using the stationary positive
recursion as though it constructed a backward solution.

A surviving construction would have to break this exact solution
periodicity, retain the full real-velocity transport, and pay the
resulting macroscopic-velocity or variable-period commutators while
keeping ||h|| bounded. A small amplitude of a nonperiodic correction
alone does not bound its material derivative or its stable generator.
The general problem for such a nonperiodic, correlated encoding is
not settled here. In particular neither the preceding calculation nor
GFO/LGO refutes the unrestricted target.

## Repository provenance

* GFO36: `direct_odd_geometric_frequency_negative_sobolev_obstruction.md`,
  `4bc2d6c0d313a9735507cfd9630ac6cb69b899d1`, independent audit
  `dcb68a2a6f425c2bf5f757e07dfad4da25ab370e`.
* LGO36: `direct_local_occupation_geometric_fourier_obstruction.md`,
  `7c3c24b612927255f6c3f8873bc95534c9356009`, independent audit
  `567d2150c4815bdec1b1fe5f492f9e638ae6d94d`.
* LCR36 tests actual-law chirps and lacunary spatial occupation. The
  present note instead works directly with the original CLASSICAL
  backward equation and its source norm; no forward occupation
  estimate is used to prove B3.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
