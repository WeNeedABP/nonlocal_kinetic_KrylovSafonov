# Independent adversarial audit of the sliding logarithmic square theorem

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Status: **NO_GAP_FOUND** in the precise proper-class theorem below. This is
an independent reconstruction of the new compactness and constrained
approximation interfaces, building on the auditor's complete preceding
STF/SAH/SBA reconstruction. It is not a proof of the unrestricted target.

## 1. Frozen sources and exact scope

- `entropy_approximation_sliding_log_square_holder.md` (SLW),
  `cc3920fb418f52ba20d2aa992ec825100624fc97`.
- `fixed_mask_restricted_tva.md` (FMA),
  `0555f5f3aedb0e39aa44a9bc5773610c102ce375`.
- `counterexample_probe_sparse_annulus_adversarial_audit.md`,
  `18c37c0187c29947ad5f867fa178a13527e34589`, which reconstructs STF,
  the original three-scale Jensen argument, constrained SBA, fixed-order
  essential-source passage, and the equal-time Liouville argument.
- The EDH statement and its decomposition/extension conventions were
  reopened in `entropy_approximation_square_dini_holder.md`.

SLW asserts that for each fixed d, sigma, lambda, Lambda and B, some
finite logarithmic length L_* gives the exact target Holder estimate
for coefficients admitting ONE deterministic even reference a(w) and
ONE deterministic even envelope e(w), independent of every base variable,
such that lambda<=a<=Lambda, |k-a|<=e<=Lambda-lambda, and

    sup_r int_(r<|w|<exp(L_*)r) e(w)^2 |w|^(-d)dw <= B.

The reference and envelope may vary among inputs. The constants depend
only on the displayed structural parameters and B; the theorem supplies
no numerical L_*. Neither a time-dependent reference/envelope nor a
full-amplitude envelope occupying every logarithmic scale is covered.

## 2. General deterministic interval approximation

I checked that FMA is a genuine extension of SBA rather than an assertion
that the earlier unrestricted approximation happens to preserve a mask.
For fixed deterministic even endpoints lambda<=l<=b<=Lambda, put g=b-l.
The scalar concave integrand is F_w(q)=b(w)q-g(w)q^+. Consequently its
Jensen defect is exactly

    g(w) [E(q^+) - (Eq)^+].

The earlier three-scale defect estimate therefore survives with its
same nonnegative integrand dominated by Lambda-lambda. Kinetic group
translations leave w unchanged; the reflection used for the opposite
inequality preserves the endpoints because they are even. The original
semiconcave a.e. argument needs positive ellipticity, evenness and base
translation invariance, all retained here. No derivative of g is needed.

The regularized nonlinear operators use the FULL baseline L_l down to
zero and cut off only the nonlinear gap g at |w|=epsilon. On a fixed
smooth barrier the errors are bounded by

    C ||D_v^2 barrier|| epsilon^(2-sigma)
                 + C eta epsilon^(-sigma).

The exact selector has form

    l + g 1_(|w|>epsilon)
          [theta beta(delta/eta)+(1-theta)beta(-delta/eta)].

At most one beta factor is nonzero and both are between zero and one.
Thus every realizing coefficient lies in [l,b], including all small
increments; substituting the unrestricted lambda baseline would not
have this property.

The additive process with density l(w)|w|^(-d-sigma) gives the same
positive convolution evolution in moving coordinates as SBA. Its
characteristic exponent is the time integral of psi_l(eta-r xi).
Convolution commutes with phase derivatives and contracts their sup
norms; stochastic continuity gives BUC strong continuity. For the
finite nonlinear measure, time continuity after the moving transform
follows by first restricting to bounded increments and then discarding
its finite measure tail. The coefficient jets inherited from patched
barriers decay at large receiving velocities: derivatives act on the
smooth receiver, not on l or g, and the upper density bound gives the
same C_k(1+|v|)^(-d-sigma) majorant. The original capped Picard,
comparison and derivative induction consequently applies. These checks
justify FMA6 for arbitrary deterministic even endpoints, not just a
scalar multiple of one radial mask.

## 3. Radius-uniform global reference budget

Suppose l<=a<=b and

    int [(a-l)^2+(b-a)^2] |w|^(-d)dw <= D.

For every realizing k, write k=a+r. The baseline is a rank-one Hilbert
factor with norms 1 and at most Lambda, while

    |r|^2 <= max((a-l)^2,(b-a)^2)
           <= (a-l)^2+(b-a)^2.

EDH therefore supplies one uniform positive exponent gamma for the
whole interval class. Its required small-increment critical integral
is bounded by the displayed global logarithmic integral. The latter
is exactly invariant under every increment dilation. Together with
the independently checked FMA approximation, this pays the viscosity
estimate and the ancient equal-time Liouville argument uniformly after
arbitrarily large blowups. No homogeneity of a,l,b is used.

## 4. Long-window compactness

For failure inputs with lengths L_n tending to infinity, the kinetic
blowup replaces a_n,e_n by a_n(r_n w),e_n(r_n w). The logarithmic measure
is dilation invariant, so the same sliding bound B holds. Extract the
three deterministic even functions

    a_n',  l_n=max(lambda,a_n'-e_n'),
    b_n=min(Lambda,a_n'+e_n')

together, weak-star on compact increment annuli. Order and evenness
survive by testing against nonnegative functions and reflections.

On each A_R={1/R<|w|<R}, eventually L_n>2 log R, so

    int_(A_R) [(a_n'-l_n)^2+(b_n-a_n')^2] dmu_log <= 2B.

Weak-star convergence on this finite-measure annulus gives weak L2
convergence of each difference. Lower semicontinuity, followed by
R increasing to infinity, yields the GLOBAL limit bound D=2B.
This uses neither pointwise convergence nor the false commutation of
max/min or squaring with weak limits. Angular oscillations, changing
deterministic baselines, and arbitrary blowup radii cause no loss.

## 5. Quantifiers and restricted stability

Fix alpha<min(1,sigma,gamma) BEFORE choosing the failure sequence. If
one finite window class has a uniform weighted same-time alpha bound,
STF2 already yields the required positive Euclidean estimate. Otherwise
choose L_n tending to infinity and inputs with that SAME seminorm
unbounded. This is the correct negation needed for the fixed-alpha
sharp blowup; no varying-exponent compactness is invoked.

At a patched viscosity test the |w|<epsilon contribution is controlled
by the test's C2 norm and epsilon^(2-sigma). Intermediate receiving
values converge locally uniformly. Positive and negative second
differences are Lipschitz functions of the scalar difference, so the
remaining pairings on epsilon<=|w|<=M converge weak-star against fixed
L1(mu_log) functions after multiplication by |w|^(-sigma). The large
piece is C M^(alpha-sigma) plus the vanishing original exterior tail.
This preserves the interval [l,b] through the limit, unlike a passage
through unrestricted Pucci selectors.

The essential source is handled in the correct order: first truncate
the ORIGINAL classical extremal at a large receiving radius M lying
inside the classical region for large n. Its base dependence is
continuous, so the a.e. inequality extends with the controlled far-tail
error. Only then insert the small touching patch. There is no evaluation
of an arbitrary source representative at the contact and no removal of
the entire outside-small-ball tail.

For the resulting ancient interval sandwich, clip only remote receiver
velocities on a radius-R backward kinetic box. Its norm is O(R^alpha)
and source is O(R^(alpha-sigma)). After scaling, the interval's global
budget remains 2B. The uniform exponent gamma bounds the difference of
two fixed equal-time phase points by C R^(alpha-gamma), which vanishes.
Terminal-time continuity contradicts the normalized sharp pair. The
phase-first argument avoids any stronger, unnecessary alpha<sigma*gamma
condition. Phase constancy then gives time constancy from the equation.

## 6. Proper-class interpretation

The sparse fixed-width annulus class is included by taking
e=(Lambda-lambda)1_S: a log window no longer than the separation of
left endpoints meets occupied total log length at most one band width.
The fixed-time x1 Rademacher construction from corrected SAH7 still
shows that finite global Hilbert-factor plus square-Dini hypotheses
do not contain the whole new class.

I found no missing structural dependency or mathematical gap in this
precise theorem. Its key restriction is a COMMON deterministic increment
envelope across all base points. Moving focal-time bands and arbitrary
state-dependent all-scale roughness are not covered by this audit.
