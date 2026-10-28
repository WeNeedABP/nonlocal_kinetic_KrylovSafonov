# Independent reconstruction of the Poisson occupation Fourier sharpening

Date: 28 October 2026. Reviewer:
`/root/entropy_approximation/square_dini_audit`, an actual separate worker.

CANDIDATE_VERSION: `entropy_approximation_poisson_occupation_fourier_sharpening.md`
(POF1--POF7), Git blob `9e53d259ef31e2cb7fb4a6857662e22623f8458a`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent reconstruction of the stopped
increment moments, inherited barrier, infinite-initial-moment Ito argument,
Fourier integration by parts at zero, absolute second differences, free
corrector cancellation and full-kernel stationary consequence. The reviewer
did not supply the new POF mechanism during authoring. No formal verification
or external peer review is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED: the unweighted projected occupation of an
EXISTING actual predictable even stable kinetic law, including an arbitrary
bounded stopping time and no initial moment, and the separate explicitly
OU-confined stationary corollary. This is not a construction of an actual
law for a prescribed rough generator, a deterministic boundary estimate in
the old VS5 norm, projected absolute continuity, or Borel-label overlap.

VERDICT: NO_GAP_FOUND in the stated scope.

ISSUES: none requiring repair. In particular the unbounded initial barrier
values are never subtracted as two infinite expectations: the pathwise
increment Ito identity has an integrable right side, as detailed below.
The auxiliary constant a_0 in the free corrector can be fixed once, for
example a_0=1, so the final constants remain structural as asserted.

MOST_FRAGILE_STEP_RECONSTRUCTED: the j+1 integrations by parts for
`z^j exp[-a z^(sigma+1)/(sigma+1)]`, j=0,1,2, remain valid for ALL sigma>0.
They give the derivative decay required for an absolute, full-kernel jump
bound; this cancellation occurs inside the explicit corrector, before any
arbitrary measurable actual multiplier is applied.

SOURCE_AND_HYPOTHESIS_CHECKS: fetched and read the COMPLETE primary repository
source `velocity_slab.md`, then materialized it at its exact blob
`3f65b913c359299715b94c7002dc9d2f8d9a5619`. VS1--VS3's estimates and VS5's
older exponent/scope were reconstructed below. No previous PASS label or
external regularity theorem replaces those checks. The earlier SSB note
is not needed for the free occupation proof; its concave-truncation method
is reconstructed directly for the stationary moment assertion.

## 1. The saved barrier is valid for the full projected kernel

VS1 chooses p just below sigma so that the positive far-tail contribution
of `(r^2+y^2)^(p/2)` dominates every possible negative second difference.
Writing q=r+|y|, the negative contribution is at most
`C Lambda_1 q^(p-sigma)`: use the Hessian bound C q^(p-2) on |w|<=q/2,
then the bound 2q^p for the negative part outside. The tail |w|>=Lq
has positive second difference at least |w|^p/2 and contributes at least
`lambda_1 L^(p-sigma)q^(p-sigma)/[2(sigma-p)]`. The stated structural choice
of epsilon=sigma-p>0 makes the latter dominate. The corresponding absolute
generator estimate is finite and bounded by C r^(-epsilon).

For sigma<=1, this choice has 0<p<sigma<=1. For sigma>1, p=1 gives the
separate simpler convex barrier: all second differences are nonnegative,
and |w|>=L(r+|y|) contributes a positive multiple of
`(r+|y|)^(1-sigma)`. Its absolute generator has the same scale. Thus the
two parameter regimes asserted in POF1 are available.

Integrating the d-dimensional increment density along e-perpendicular
directions gives an even scalar density between c_(d,sigma)lambda and
c_(d,sigma)Lambda times |u|^(-1-sigma), uniformly in e. The change from
vector to scalar truncation has an absolutely integrable odd correction
on the region where the two truncations differ, and hence zero drift.
The second-difference integrals of these barriers are absolutely convergent,
so Fubini is valid. This is the actual projected kernel, not a replacement
by an isotropic scalar coefficient.

## 2. Stopped velocity-increment moments include the real overshoot

For W=e.V, choose R=T^(1/sigma), with T>0. At S<=T decompose the increment
W_S-W_0 into the compensated |u|<=R martingale and the raw |u|>R finite
jump sum. Symmetry removes the annular change-of-truncation drift. Their
moment bounds are respectively

    E|M_small,S|^p <=[C T R^(2-sigma)]^(p/2),
    E|sum_big,S Delta W|^p
       <=E sum_big,S |Delta W|^p<=C T R^(p-sigma).

Here 0<p<=1 and p<sigma, so both subadditivity and the large-jump integral
are valid. Both quantities are C T^(p/sigma). The martingale starts at zero;
no integrability of W_0 is involved. Stopped compensation includes the jump
AT S, using the predictable indicator of the stochastic interval [0,S].
Thus an exit overshoot is retained and paid, rather than replaced by an
unstopped or pre-exit value.

The same calculation holds conditionally on an initial event, since the
characteristic bounds are deterministic and the compensated increment
still starts at zero. It also covers p=1 when sigma>1.

## 3. Uniform slab centers and infinite initial moments are handled correctly

The map y->sqrt(r^2+y^2) is one-Lipschitz, and the p-power is p-Holder
with constant one for 0<p<=1. Therefore

    |F_r(y+h)-F_r(y)|<=|h|^p

uniformly in the deterministic center a and r. In particular the terminal
barrier INCREMENT is integrable by Section 2 even if its two endpoint
values separately have infinite expectations.

To justify taking expectation, write the jump Ito identity for the difference
`F_r(W_S-a)-F_r(W_0-a)` directly. For each fixed r the derivative of F_r is
globally bounded, so its compensated small-jump difference integral is L2
on bounded time intervals. Its large-jump differences are bounded by |u|^p,
whose absolute compensator integral is finite. Grouping those large-jump
differences before compensation gives a true L1 martingale. The remaining
generator is bounded by C r^(-epsilon), uniformly in W and a. The pathwise
Ito identity therefore has an integrable right side and its expectation
is legitimate. No uniform integrability assertion for separately localized
unbounded endpoint values is being used.

Combining the nonnegative barrier lower bound with this identity gives

    c E integral_0^S (r+|W_t-a|)^(-epsilon)dt
       <=E[F_r(W_S-a)-F_r(W_0-a)]
       <=E|W_S-W_0|^p<=C T^(p/sigma).

This proves the full weighted slab budget uniformly over ALL deterministic
centers and initial laws. The stochastic interval formulation retains the
actual stopping overshoot throughout.

## 4. Fourier derivative decay holds at every fractional order in the statement

Put `F_j(z)=z^j exp[-a z^(sigma+1)/(sigma+1)]`, z>=0, j=0,1,2.
At zero, derivatives of order less than j vanish and the order-j trace is
j!. After the leading polynomial z^j is differentiated away, the first
term in `F_j^(j+1)` is a multiple of z^sigma. It is locally integrable
for every sigma>0. These derivatives are absolutely continuous to the
orders needed for j+1 integrations by parts. At infinity all derivatives
appearing here are integrable, because the exponential dominates powers.

Consequently the one-sided Fourier transform has a finite order-j boundary
term divided by y^(j+1), plus the transform of an L1 derivative with the
same denominator. This proves

    |h^(j)(y)|<=C_j |y|^(-j-1)       (|y|>=1).

For bounded y direct integrability of z^j times the exponential supplies
the remaining bound. Thus POF4.3 genuinely includes sigma<=1 and noninteger
sigma. It is not an extrapolation from a twice-differentiable fractional
power at zero.

## 5. The absolute second-difference estimate pays arbitrary increment dependence

For R=|y|>=2 and |w|<=R/2, all intermediate points have magnitude at least
R/2. The decay of h'' gives
`|delta_w^2 h(y)|<=C R^(-3)|w|^2`, whose integral is C R^(-1-sigma).
For |w|>R/2 the two base values contribute at most the same quantity.

For a receiving value put u=y+w. On the restricted region with |u|<=2R,
the condition |w|>R/2 bounds the kernel by C R^(-1-sigma). Integrating
`|h(u)|<=C/(1+|u|)` then costs log(2+R). On |u|>2R, |w| is comparable
to |u| and the integrand is at most C |u|^(-2-sigma), again giving
C R^(-1-sigma). The other receiving value is identical. Bounded h and h''
handle |y|<=2. This proves precisely

    D_sigma h(y)<=C log(2+|y|)/(1+|y|)^(1+sigma).

For H_n(y)=-m^(-sigma)h(my), changing increments to mw cancels the
prefactor m^(-sigma) exactly against the stable measure scaling. Since
0<epsilon<sigma, the logarithmic envelope is bounded by
`C(1+m|y|)^(-epsilon)`. The estimate is ABSOLUTE before multiplication
by any coefficient, so it remains valid for every measurable projected
multiplier with the stable upper bound. No shell or Hilbert factorization
survives as a hidden premise.

## 6. The free corrector has the correct sign, scaling and actual-law domain

After z=m^sigma t, the definition of H_n is minus the integral of

    exp[i n t y-a n^sigma t^(sigma+1)/(sigma+1)].

The time derivative of this expression equals
`(i n y+a_0 L_0)` applied to it. Its endpoint values are one and zero,
so integration with the minus sign gives

    i n y H_n+a_0 L_0 H_n=1.

All its needed derivatives and generator integrals are finite for fixed n.
With e=xi/n and b=omega/n, the time-plus-transport coefficient is exactly
`i(omega+xi.v)=i n(e.v+b)`. Applying the actual generator to the stated
Phi therefore gives `exp[i(omega t+xi.x)](1+E)` with
`E=(L_(k_e)-a_0 L_0)H_n`. The absolute estimate from Section 5 proves
the asserted bound for E with its full state/history/increment dependence.

The full time-dependent drift is bounded after this cancellation, uniformly
in the phase point. Phi is bounded by C m^(-sigma) and has bounded velocity
derivatives for each n. Localizing Ito at compact phase exits and then
letting the exits increase is valid by conservativity and bounded convergence
of both endpoints and full drift. Equivalently the jump martingale has
controlled bounded-test increments. This reasoning needs no moment of
either initial coordinate, and does not take expectations of the separate
large time and transport terms before their cancellation.

At the stopping time S, the endpoint contribution is at most C m^(-sigma).
The actual error integral is bounded by

    C m^(-epsilon) E integral_0^S
                    (m^(-1)+|e.V_t+b|)^(-epsilon)dt
       <=C T^(p/sigma)m^(-epsilon)

by Section 3. Substituting m=n^(1/(sigma+1)) yields POF1.1 with exactly
the stated two powers. Uniformity in omega follows from uniformity of the
slab-center budget; no bounded-resonance-center assumption remains.

## 7. The stationary OU corollary requires no shell structure

Choose p<q<sigma and let `Psi_q(v)=(1+|v|^2)^(q/2)`. Its absolute stable
generator is uniformly bounded: split increments at a fixed small multiple
of 1+|v|, using the Hessian bound on the near part and the q-power growth on
the tail. Both give C(1+|v|)^(q-sigma)<=C. Its OU drift is bounded above by
`C-c gamma Psi_q`. Concave bounded truncations then establish the invariant
q-moment exactly as in the first-moment argument, without a prior moment.
This works also for q<1 and in every velocity dimension.

The stationary projected F_r identity is legitimate by this moment and
the grouped jump estimates of Section 3. Its OU derivative satisfies

    0<=W F_r'(W)=pW^2(r^2+W^2)^(p/2-1)<=p|W|^p.

The barrier lower bound therefore gives the negative-power expectation
bound in POF6.1 uniformly in r. For the free corrector, the additional
OU drift has absolute value

    gamma |W H_n'(W)|
       =gamma m^(-sigma)|(mW)h'(mW)|<=C gamma m^(-sigma).

Thus its FULL actual generator remains bounded. Taking the invariant
expectation and using the negative-power bound controls the arbitrary
kernel discrepancy by C_gamma m^(-epsilon), proving POF1.2. The torus
frequency is an integer vector and n=|k|>=1, as required. The confinement
is explicit and is not part of the free stopped-law assertion.

## 8. Comparison with the saved route and remaining limits

VS5 balances a slab error delta^epsilon against
`|xi|^(-1)delta^(-1-sigma)`, giving epsilon/(1+sigma+epsilon).
For the actual unweighted occupation, the present exact corrector instead
fixes the kinetic scale m=|xi|^(1/(1+sigma)) and pays its full jump error
through the uniform-center barrier, giving epsilon/(1+sigma). The improved
initial-data and stopping interfaces were explicitly proved above.

These statements do not replace VS5's deterministic PDE estimate with its
specified boundary conditions or manufacture a process where existence is
unknown. Decay in spatial frequency, even uniformly in the time frequency,
does not establish an L1 projected density or overlap of arbitrary Borel
colors. The stationary consequence likewise rules out a persistent Fourier
bias witness while leaving singular measures with decaying Fourier
coefficients possible. The exact target and its Borel-label bottleneck
remain unresolved.
