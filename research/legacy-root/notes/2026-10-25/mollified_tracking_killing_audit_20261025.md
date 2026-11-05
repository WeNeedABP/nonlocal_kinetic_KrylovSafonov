# Whole audit of mollified tracking and bounded-killing transfer

Date: 2026-10-25. Reviewer: `/root/signed_flux`.
CANDIDATES:

* `mollified_center_tracking_20261025.md`, MCT1–MCT5, frozen
  `4c10b689f038f73288ea71503d1bb380ad4a712b`.
* `annular_emission_killing_20261025.md`, AEK1–AEK5, frozen
  `8aed2cc2769337ac9293a911638f94e78b54a17b`.

DEPENDENCY INTERFACE RECONSTRUCTED: AEB1–AEB4 in
`annular_emission_budget_20261025.md`, frozen
`94dc58c677f4bcdb9c5a8521723debe0fb82a8c2`.
VERDICT: **NO_GAP_FOUND in the stated finite-moment/smoothed-center and
bounded-killing auxiliary scopes, including the conditional renewal.**
No multiscale compression charge, raw-mean tracking bound, killed-law
small-set estimate, or target Holder theorem is included in this verdict.

## Moment algebra and actual path regularity

Differentiating j_delta/m_delta gives the posterior covariance formula
for u_x. Differentiating p_delta=q_delta-j_delta^2/m_delta gives exactly
integral (v-u_delta)^2 phi_delta', because the first centered posterior
moment vanishes. The logarithmic derivative bound on phi and Cauchy–Schwarz
therefore give all three estimates in MCT1.3. The two conservation equations
then give u_t+u u_x=-p_x/m, with sourced correction (g1-u g0)/m.
The actual-path equation uses X'=V and contains the additional
(V-u)u_x term. These signs and normalizations are correct.

MCT explicitly assumes the time regularity needed for this path chain
rule. Its bounded-jump finite-fourth-moment sufficient setting supplies
weak continuity plus moment uniform integrability, so the smoothed
moment equations give the required temporal representatives. It does
not apply that assumption silently to a full untruncated stable law.

AEK's added Borel-killing paragraph supplies the needed stronger detail
for its application. Moment bounds and bounded spatial derivatives of
the polynomial kernel make the moment-equation right sides locally
bounded, measurable in time, and equicontinuous with their first spatial
derivatives. The C1_x-valued integral identities give a common a.e. time
set for differentiation, simultaneously in x. Positive surviving mass
and the surviving spatial second-moment bound imply a compact lower
bound on m_delta. Thus u_delta and log m_delta have the common-time-set
AC chain rule on every actual absolutely continuous X path after
localization to compact images. No pathwise evaluation of a separate
exceptional set for every x is being used.

## All-shell tracking count and its exact stopping times

For an anchor in shell r, its initial core error, mark, and good velocity
increment give the stated annulus as long as the center has not moved
by eta r. Let a_s be first threshold attainment and gamma_s first good
failure capped at the window end. If the original defect contribution
is positive, continuity of the smoothed center forces a_s<gamma_s before
that contribution. Integrating the actual center derivative up to a_s
therefore gives MCT2.2. Bounding the entire later defect by h_s is valid
even if the center subsequently returns; no irreversible-tracking
assumption has entered.

On the pretracking good segments, the relative errors lie in disjoint
ratio-four annuli, and a second anchor of the same scale would violate
the first anchor's no-large-jump event. Hence at each observation time
there is at most one counted pretracking segment across all scales.
After replacing r by its comparable actual relative error, h/r equals
epsilon r^(sigma-1), giving MCT2.3 with no factor N. For sigma>=1 one
may bound the two powers by their largest-shell values. For sigma<1
the retained negative power cannot be replaced by a uniform constant.

The AEB conditional step itself was checked: conditional on each full
post-anchor sigma-field, the final good event implies every earlier
good event and has probability at least 3/4. The remaining anchor
indicator is predictable, so compensation applies only after that
conditioning. In the killed application, 2r0<R_* keeps every whole
anchor shell below the killing threshold. The post-anchor good event
forbids any subsequent killing jump, since its prohibited-jump threshold
is smaller than R_*. Pre-kill indicators can be taken predictable;
they differ from strict-survival indicators only at the killing jump,
which cannot be one of these small anchors. Every applied path integral
is explicitly restricted to survival. Domain-exit versions still need
the actual AEB4 collars, as stated in the sources.

## Reverse posterior averaging

On an interval I of length delta, m*phi_delta(x) is at least
c_p delta^(-1)m(I) for x in I. The integral over that interval of the
reverse posterior ratio is therefore bounded by a constant times
(1+dist(y,I)/delta)^(-2p), independently of m(I). Zero-mass intervals
contribute zero. The sum over all intervals converges because 2p>1.
This proves MCT3.1 for an arbitrary spatial probability measure; the
same cancellation also works for a nonzero subprobability measure.

Tonelli then bounds the original-path average of S_delta by the true
second velocity moment. Cauchy–Schwarz gives the square-root estimate,
with mass at most one in the killed case. No independent spatially
shifted process has been substituted for the actual path.

The resulting fixed-delta estimate still contains delta^(-1). The
source correctly declines to choose an unsupported uniform diagonal
between that loss and convergence to the raw conditional mean.

## Log-density expansion sign

With b=V_s, E=b-u_delta and zeta=V-b, one has

    E'=p_x/m-(E+zeta)u_x,
    (log m)'=-u_x+(E+zeta)(log m)_x

in the unsourced case. Dividing the first identity by E and subtracting
the second cancels -u_x exactly. The three remaining errors are bounded
by C delta^(-1)(S/r+eta sqrt(S)+r) under the stated nonzero fixed-sign
bounds on E. Integrating over epsilon r^sigma and using
S<=A0 r^2, delta>=L r^(1+sigma), gives the exact scale-free error in
MCT4.3. If |E| decreases by theta, the sign in MCT4.4 is negative:
the actual smoothed density drops by at least sqrt(theta) when the
error is at most -log(theta)/2. An arbitrary absolute center motion
need not have this correct sign, and the source does not claim it does.

## Killing covariance and moment bounds

At its first jump larger than R_*, the process is killed before any
post-jump value is included. Its generator is therefore the small-jump
generator minus q times the test value, not a generator retaining a
large overshoot moment. Symmetry cancels the linear and cubic jump
terms. The second moment has bounded positive injection and negative
killing contribution; the fourth has injection 6v^2 A2+A4. Localization
and the resulting second/fourth bounds justify the moment tests
uniformly in the small cutoff. The mass equation gives the lower
survival bound exp(-Qt).

The two killed moment sources combine as

    (-a1_delta+u_delta a0_delta)/m_delta
       =-E_delta[q(V-u_delta)],

whose magnitude is at most Q sqrt(S_delta). This is a true posterior
covariance cancellation, not a bound on the two source measures
separately. The mass equation also contributes exactly -qbar_delta
to the logarithmic density derivative. No survival normalization is
taken anywhere.

Consequently the added tracking cost has power
r^(sigma-1)sqrt(S), with h/r=epsilon r^(sigma-1), as in AEK3.2.
The extra term in (log|E|-log m)' is Cov/E+qbar, with the plus sign
shown in AEK3.3. Under S<=A0 r^2 and |E|>=a r, its integrated absolute
cost is Qh(1+sqrt(A0)/a), which tends to zero for every sigma>0.
This verifies the claimed preservation of the fixed-scale expansion
sign. Arbitrary boundary exit sources are not bounded killing and
are explicitly excluded from this calculation.

## Conditional finite-rate renewal

The premise AEK4.1 is uniform over starting times, bounded surviving
starts, actual cutoffs and admissible conditional future laws. With
Omega nondecreasing, a remaining time restriction/translation of E
costs at most Omega(|E|). Decompose the full occupation at successive
large-jump times and condition on each post-jump sigma-field on
{S_n<T wedge tau}. A jump which exits the original domain does not
produce a surviving restart. Each remaining interval is therefore
bounded by the same premise; no independent restart distribution or
survival-conditioned law is inserted. Compensation bounds the
expected number of large jumps by QT. The initial interval plus those
restarts gives exactly (1+QT)Omega(|E|).

This implication is valid, but its killed-law small-set premise remains
unproved. The original stopping domain, strict surviving starts, and
post-jump conditioning are all retained.

## Review provenance and repairs

The reviewer shares earlier moment/entropy context but did not derive
these MCT/AEK claims. The full frozen sources and AEB1–4 interfaces were
read and reconstructed independently. During review the author added:
(1) the common-time-set AC path chain-rule argument; (2) 2r0<R_* and
survival restrictions for all applied MCT expectations; and (3) a
nondecreasing modulus in the renewal implication. This verdict refers
to the repaired frozen AEK hash above. No other scope enlargement is
made, and no compression budget is supplied by the review.
