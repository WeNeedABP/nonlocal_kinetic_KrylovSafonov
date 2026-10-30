# Lower-order velocity symbols give a uniform Fourier comparison

Date: 2026-10-30. Author: /root/sharp_current.
Status: complete analytic lemma, author reconstructed. Independent audit requested.
The statement compares EXISTING actual laws. It does not assert existence for
an arbitrary Borel coefficient, or fixed-error total-variation convergence.

## LFC1. Reference class and exact theorem

Fix d>=1, 0<sigma<2, T<infinity and a0>0. Write
nu(dw)=|w|^(-d-sigma)dw and normalize c_sigma=c_(d,sigma)>0 by

    integral (1-cos(eta.w)) nu(dw)=c_sigma |eta|^sigma.

Let the real reference multiplier have the supplied Fourier representation

    a(t,z,w)=a0+integral_(R^(2d)) exp(i q.z) mu_(t,w)(dq),      (LFC1.1)

where mu is a jointly measurable finite complex measure kernel,
mu_(t,-w)=mu_(t,w), and

    sup_(t,w) ||mu_(t,w)||_TV <= b0 < a0.                     (LFC1.2)

The representation is real; in particular the reference multiplier is
increment-even and lies in [a0-b0,a0+b0]. The frequency measures may depend
arbitrarily on t and w. No bound on their frequency supports, digit cost,
number of generators, or spatial/velocity oscillation is used below.

Suppose P^a is an EXISTING conservative kinetic semimartingale law on [0,T]
with X'=V and velocity symbol

    psi^a(t,z,eta)
       =-a0 c_sigma |eta|^sigma
          +integral (cos(eta.w)-1)
                    integral exp(i q.z)mu_(t,w)(dq) nu(dw).    (LFC1.3)

The same statement after a fixed starting time uses translated physical time.
Let P be another EXISTING conservative kinetic semimartingale law, with the
SAME initial phase distribution and the same transport X'=V, whose actual
predictable velocity symbol is

    psi_t(eta)=psi^a(t,Z_(t-),eta)+r_t(eta).                   (LFC1.4)

The remainder may be complex, random, history-dependent and time-dependent.
The actual velocity row need not be increment-even. The symbol and its
martingale identity are actual characteristics, including any truncation
drift; no compensator term may be omitted when verifying (LFC1.4).

A sufficient hypothesis is the pointwise predictable estimate

    |r_t(eta)| <= epsilon(1+|eta|^tau)+vartheta |eta|^sigma,
    0<=tau<sigma,   epsilon,vartheta>=0.                       (LFC1.5)

More generally, it suffices that the expected remainder obey

    |E_P[exp(i(xi.X_t+eta.V_t)) r_t(eta)]|
          <=epsilon(1+|eta|^tau)+vartheta |eta|^sigma          (LFC1.6)

for almost every t and all xi,eta simultaneously, with a jointly measurable
version. For continuous characteristic symbols it is enough to verify the
bound on a countable dense frequency core and then extend by continuity.
All integrated characteristic identities below must be legitimate. They
hold directly for the usual kinetic semimartingale characteristics with
uniform stable bounds and the displayed symbol remainder; alternatively
one can include these bounded-exponential identities as explicit inputs.

Define Phi_P(t,xi,eta)=E_P exp(i(xi.X_t+eta.V_t)), and similarly Phi_a.
Then

    sup_(0<=t<=T,xi,eta) |Phi_P-Phi_a|
       <= [ epsilon {T+(a0 c_sigma)^(-tau/sigma)
                                      T^(1-tau/sigma)}
                    +vartheta/(a0 c_sigma) ] /(1-b0/a0).     (LFC1.7)

For tau=0 the term in braces is 2T, with the usual harmless zero-time
interpretation. Constants do not depend on the initial probability law.

The vartheta term is useful when a top-order symbol discrepancy occurs
only on a rare event: if its pointwise size is C|eta|^sigma and the
event's probability is uniformly at most p, then (LFC1.6) holds with
vartheta=Cp. This observation alone does not construct a continuation
after an exit or verify a required rare-event probability.

## LFC2. The exact kinetic Duhamel identity

For terminal phase frequency p=(xi,eta), write

    eta_h=eta+h xi,
    A(h)=integral_0^h |eta_r|^sigma dr,
    P(h)=exp[-a0 c_sigma A(h)].

For any bounded measurable F(t,xi,eta), define

    (B_t F)(xi,eta)
       =integral (cos(eta.w)-1)
                    integral F(t,xi+q_x,eta+q_v)
                                      mu_(t,w)(dq) nu(dw),    (LFC2.1)

and

    (T_a F)(t,xi,eta)
       =integral_0^t P(t-s) (B_s F)(xi,eta_(t-s)) ds.          (LFC2.2)

The symbol in (LFC2.1) is evaluated at the PRE-SHIFT velocity frequency eta.
The subsequent Fourier shift is (q_x,q_v). Interchanging these operations
would give a different operator.

The actual characteristic function satisfies exactly

    Phi_P(t,xi,eta)
      =P(t) Phi_initial(xi,eta+t xi)
             +(T_a Phi_P)(t,xi,eta)+E_r(t,xi,eta),             (LFC2.3)

where

    E_r(t,xi,eta)
       =integral_0^t P(t-s)
            E_P[exp(i(xi.X_s+eta_(t-s).V_s))
                                      r_s(eta_(t-s))] ds.     (LFC2.4)

The reference characteristic function satisfies the same identity with
E_r=0. These are weak-law identities; they do not require densities or
differentiation of the coefficient.

One direct verification uses the free backward exponential

    u(s,z)=P(t-s) exp(i[xi.x+eta_(t-s).v]).

The derivative of eta_(t-s) is -xi, so its explicit-time contribution
cancels v.grad_x exactly. The remaining time derivative cancels the
scalar a0 symbol, leaving (LFC2.1) and the actual remainder.

There is no hidden first-moment requirement at sigma<=1. Set
H_s=X_s+(t-s)V_s. Semimartingale integration by parts gives
dH_s=(t-s)dV_s. Apply the bounded exponential formula directly to
xi.H_s+eta.V_s, with its bounded deterministic time coefficients.
Equivalently use localized tests and retain that cancellation before
removing localization. For each fixed terminal frequency the paired
stable symbol and the assumed remainder are integrable in time.
The resulting bounded test and bounded drift make the localized
martingale a true integrable martingale. Large stable jumps cause no
separate |V| integral.

At each deterministic time the phase is evaluated using Z_s or Z_(s-);
their occupation-time integrals coincide. The initial distribution is
identical in the two laws, so their first terms in (LFC2.3) cancel.

## LFC3. The principal Fourier operator is a strict contraction

From the per-mark total-variation bound,

    |B_s F(xi,eta)|
       <=b0 c_sigma |eta|^sigma ||F||_infinity.               (LFC3.1)

The full mark integral is finite because
1-cos(eta.w)<=C min(1,|eta|^2|w|^2). The complex measures can be handled
by total variation and Fubini; no positive or atomic Fourier expansion
is being assumed.

The exact elementary identity

    integral_0^t P(h)|eta_h|^sigma dh
                     =[1-P(t)]/(a0 c_sigma)                 (LFC3.2)

therefore gives

    ||T_a F||_infinity <= (b0/a0)||F||_infinity.               (LFC3.3)

This holds on the whole finite time interval and at all phase frequencies.
Time dependence of mu causes no derivative: B_s is only evaluated at
its actual physical time s. The contraction is independent of any
arithmetic complexity of the frequencies.

## LFC4. The lower-order source is uniformly bounded

By (LFC1.6),

    |E_r(t,xi,eta)|
       <=epsilon integral_0^t P(h)(1+|eta_h|^tau)dh
           +vartheta integral_0^t P(h)|eta_h|^sigma dh.        (LFC4.1)

For 0<tau<sigma, Holder's inequality in h gives

    integral_0^t P(h)|eta_h|^tau dh
       <= [integral_0^t P(h)|eta_h|^sigma dh]^(tau/sigma)
                 [integral_0^t P(h)dh]^(1-tau/sigma)
       <=(a0 c_sigma)^(-tau/sigma)t^(1-tau/sigma).            (LFC4.2)

For tau=0 the integral is at most t. Equations (LFC3.2) and (LFC4.2)
give exactly the numerator in (LFC1.7).

Subtract (LFC2.3) for the two laws. Their bounded difference D satisfies

    D=T_a D+E_r.

Since ||D||_infinity<=2, the contraction estimate can be rearranged
without any existence assertion for an abstract Fourier equation:

    ||D||_infinity <=||E_r||_infinity/(1-b0/a0).

This proves (LFC1.7). One may also view it as the convergent Neumann
series for the difference, but no formal series is needed in the proof.

## LFC5. Conditional starts and finite source weights

The proof is uniform over the entire initial probability distribution.
Accordingly it applies after any deterministic starting time s, on
a horizon of length at most T, to a conditional actual future law,
provided (LFC1.6) holds under that conditional law and a reference law
with the SAME conditional initial distribution is supplied.

For example, let G be an initial sigma-field, and suppose conditional
disintegration of the actual martingale identities supplies, for almost
every G-value, an actual future with the same fixed reference coefficient
a(t,z,w) and with (LFC1.5). If matching reference futures exist, then
(LFC1.7) holds on each such conditional probability space with the SAME
constant. Initial positions and velocities need no density or moment.

A bounded nonnegative G-measurable weight can instead be absorbed into
a finite initial measure. The estimate scales by its total mass.
An event in the future of the starting time is NOT an allowable weight
under this assertion without a separate conditional-generator argument.

At a stopping time, first prove the conditional future martingale
identities by optional sampling and disintegration; freeze that starting
time in the time-dependent Fourier representation. The same analytic
bound then applies. The lemma does not supply a Markov selection,
restart uniqueness, measurable reference-law selection, or a pasting
construction merely from the coefficient formula. Those are distinct
existence interfaces for any application.

## LFC6. Distributional comparison and the inner-limit density transfer

For a fixed Schwartz phase test f, Fourier inversion gives

    |E_P f(Z_t)-E_a f(Z_t)|
       <=(2pi)^(-2d)||fhat||_L1 * RHS(LFC1.7).                (LFC6.1)

For a spatial test, use only eta=0 and the d-dimensional Fourier
normalization. The corresponding spacetime bound is

    |integral f(t,z) d(mu_P-mu_a)|
       <=(2pi)^(-2d) RHS(LFC1.7)
                              integral_0^T ||fhat(t,.)||_L1 dt. (LFC6.2)

Here mu denotes time-retaining occupation. No uniform bound over all
bounded measurable tests is claimed.

A useful consequence is the following exact limit lemma. Let n index
pairs of actual and reference laws. The reference coefficients and
initial probabilities may vary with n, but assume the same fixed
a0,b0< a0,T,tau bounds. Suppose epsilon_n+vartheta_n->0 and the
reference spatial occupations on a specified patch have densities
g_n with

    ||g_n||_Lq <=C,        1<q<infinity.                       (LFC6.3)

Suppose the actual spatial occupations have a distributional weak limit
mu on that patch. Then mu has an Lq density g, with ||g||_Lq<=C.

Indeed for every fixed smooth compact spatial-time test f in that patch,

    |integral f dmu_actual,n|
       <= C||f||_(Lq') + o_n(1),

by (LFC6.2) and (LFC6.3). Pass n->infinity and use the ordinary Lq duality
identification (or take a weakly convergent reference Lq subsequence).
The reference densities need not converge before this subsequence,
and the reference coefficient formulas need not have a pointwise limit.

The same statement applies to conditional or finitely weighted occupations
whenever their own reference Lq bounds are supplied uniformly as in LFC5.
All limits here are taken with each smooth test FIXED. This is precisely
why neither endpoint total variation nor a uniform bound on high-frequency
or field-dependent tests is needed.

## LFC7. Scope for the research target

The analytic mechanism is exact: a supplied per-mark Fourier perturbation
of total variation b0<a0 has a characteristic-function contraction.
A lower-order velocity symbol error, small uniformly after the relevant
conditioning, is then stable under that contraction.

For the proposed reciprocal application, the intended substitution is
tau=sigma/2 and a shrinking symbol amplitude of order ell^(sigma/2).
This note does NOT verify that reciprocal coordinate calculation, the
original classical martingale realization, the supplied global principal
Fourier representation, or the required conditional reference L2 bounds.
Those must be established in the application.

A fixed nonzero epsilon does not imply an L2 density for the actual law.
Even the direct scalar spatial characteristic estimate decays only like
|xi|^(-(sigma-tau)/(1+sigma)); for tau=sigma/2 this is not an L2 Fourier
bound in dimension one. LFC6 transfers density only when the symbol error
vanishes in the specified INNER limit and the reference Lq bound is
already uniform. Interchanging that limit with a sharp alpha limit would
require a separate proof.

The endpoint total-variation countertest ETV is compatible with this lemma:
small error on every fixed smooth test does not give small total variation.
No unrestricted-kernel Hölder conclusion follows from LFC alone.
