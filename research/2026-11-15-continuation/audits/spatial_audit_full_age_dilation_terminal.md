# Independent audit: full age-plus-dilation terminal flow

Date: 2026-11-15 UTC. Auditor: /root/spatial_trace.

CANDIDATE_VERSION:
research/2026-11-15-continuation/notes/full_age_dilation_terminal_flow_and_its_actual_fine_cost.md,
GDF version 2, exact Git blob 86b5c556d370932b7488682f22785520e8e3bf57.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
An actual separate worker read complete GDF, complete KCO v2 and COF,
and their written reviews. The worker reconstructed the stable scaling,
normalizer derivative, full characteristic identity, resolvent clock,
actual hidden-X lower output density and logarithmic integral. During
review of v1 the worker requested delta<=min(H,1); root made that
domain clarification and preserved v1. The present review covers the
corrected exact v2. No formal verification or outside review is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED:
GDF1--10 and the conditional obstruction to this specified repair under
the actual compact two-color parent mass premise GDF7. The latter premise
is not proved for the native population in GDF and is not supplied by
this audit. No common observed-F channel, signed remaining-score payment,
or target conclusion is certified.

VERDICT: NO_GAP_FOUND within the stated auxiliary and conditional scope.

ISSUES:
The sole requested v1 correction was the explicit fine range delta<=1,
so all unshifted logarithms in GDF9--10 have positive denominators. This
is implemented in v2 and does not change the mathematical obstruction.

## 1. Dependency bindings and kernel scaling

The exact checked dependency versions are:

- KCO v2: 7ea22b4fa7b4aa2a0b4716b7de911d9b9b84816e.
- COF v1: 5532ff28a3cc34892bb816c4f4af2ebf6cfdeb43.
- RKP: d2e192bdf1acc218c770f314434f07260a7b53a8.

KCO's probability convolution and its complete resolvent generator were
read, including the reciprocal representation and its mass-one measure.
The root KCO audit and the separate COF audit match these versions.

Stable scaling gives K_a(y)=tau^d K_(a tau^sigma)(tau y). Therefore
changing variable z=tau W in the positive normalizer integral yields

    Z_tau(V)=(K_eta*h_eta)(tau V)=Z_*(tau V),
    eta=A tau^(sigma+1).

There is no missing Jacobian or multiplicative logarithm. At fixed V,
d_tau Z_tau=V.grad Z_*(tau V), whereas grad_V Z_tau=tau grad Z_*.
Thus GDF2 has the exact stated factor V/tau.

The complete age generator has the scale covariance

    A_a[h(tau dot)](W)=tau^sigma(A_eta h)(tau W).

For the stable part this is ordinary stable scaling. In every resolvent
s(s-aL_0)^(-1), the same change of coordinates replaces a by eta, and
the prefactor 1/a equals tau^sigma/eta. The entire probability-resolvent
mixture therefore scales correctly, not only its stable core.

Differentiating h_eta(tau W), using eta'=(sigma+1)A tau^sigma, proves
GDF3. The second normalizer check also works: A_aZ_tau=-P_a k_tau/a,
while the dilation convolution is V.grad Z_tau-sigma P_a k_tau.
The two P_a contributions cancel, retaining exactly GDF2.

## 2. Ground bounds and fixed-floor legality

Positive probability convolution transfers |D^j h_*|<=C_j h_* to
h_eta. The first and second derivatives of k_tau gain factors tau
and tau^2. The same relative bounds pass through convolution to Z_tau;
the corresponding logarithmic derivatives are bounded as stated.

RKP's fixed positive-age kernel and the soft terminal give
Z_*(s) comparable to <s>^(-d). Hence

    g(V)/Z_*(tau V)<=C g(V)<tau V>^d
                         <=C_H <V>^(-sigma).

Together with the relative derivative bounds, this is exactly the
admissible ground scope of the RKP pointwise proof. It does not assert
that the parent ground is bounded by a fixed multiple of g.

The changed terminal has integral tau^(-d)int h_*, so its old scale-tau
moment estimate is indeed unavailable. Nevertheless the actual current
is well defined at each fixed positive tau floor. One explicit first-W
moment check splits |W|<=2(1+|V|) from its complement. The near part is
paid by g(V)(1+|V|), which is bounded. On the complement,

    |W|K_a(W-V)<=C |W|^(1-d)<=C,       d>=1,

so the remaining integral is bounded by the fixed-floor integral of
k_tau times the bounded sender ground. Thus the ballistic cutoff
errors are finite without an unweighted original velocity moment.

Also |D^2 h_eta| has uniformly finite L^1 norm by convolution. The
full stable generator L_0 h_eta has finite L^1 norm, by integrating
the paired small increment bound and the finite large increment bound.
The probability resolvent preserves L^1 mass. Consequently the
absolute A_a k_tau term integrated against bounded K_a and the bounded
sender is finite on every positive floor. This justifies the additional
ground term in the displayed identity, not merely its signed upper bound.

The full physical large receiving mass integrates exactly to g(V+w),
since b_tau(V+w)Z_tau(V+w)=g(V+w). All original large receivers remain.
Small physical marks use the bounded logarithmic derivatives; output
scores are bounded at a fixed floor by the relative derivatives of
K_a and k_tau, also after Gaussian mixing.

## 3. Exact complete characteristic and score mismatch

At t=T-tau, reverse physical transport and explicit motion of the
observation leave y=W-V. Reference integration by parts contributes
-sigma L/tau minus the y dilation score. The lower age endpoint
contributes -L/tau. The explicit weight derivative contributes
partial_tau log k_tau-partial_tau log Z_tau. Substituting GDF2--3
leaves exactly

    (V/tau).(grad_W log k_tau-grad_V log Z_tau)
                 -(sigma+1)A (A_a k_tau)/k_tau.

The literal source has negative sign and the physical current remains
the full original reverse current. This reconstructs every term and sign
of GDF5. The two gradients in its score mismatch are with respect to
different indicated variables; both carry a factor tau, so the remaining
factor V creates no hidden tau inverse integrability problem at a fixed
floor. Its absolute expectation is finite since |V|g(V) is bounded.
Finiteness alone is not a structural multiple of the posterior risk,
and no such payment is claimed.

## 4. Complete reference clock

From L_0 h_*>=-C h_*, positive convolution gives the same bound for
h_eta. Scaling gives L_0 k_tau>=-C tau^sigma k_tau. The full KCO
resolvent estimate then yields

    A_a k_tau >=-[r(C a tau^sigma)/a] k_tau.

Multiplication by -(sigma+1)A gives the first bound in GDF6 because
A/a=1/tau and a tau^sigma=eta. Direct differentiation of E_1(C eta)
gives the opposite logarithmic derivative
-(sigma+1)r(C eta)/tau. Since E_1(C eta) has leading asymptotic
(sigma+1)log(1/tau), their relative clock has the claimed coefficient-one
critical behavior. The parent/terminal score mismatch is still present.

## 5. Lower cost for the actual hidden-X experiment

Changing from W to the observed F gives precisely

    K_eta(F-X-tau V) h_eta(F-X)/Z_*(tau V).

The terminal depends on the hidden X, so COF's common-F data-processing
identity cannot be invoked for this experiment. GDF does not invoke it.

On the retained compact parents and output ball, eta<b_* and
K_eta>=K_(b_*) provide a positive compact kernel minimum. The denominator
has a finite compact maximum. The COF subsolution bound gives

    h_eta(F-X)>=h_*(F-X)E_1(Cb_*)/E_1(C eta),

and the compact minimum of h_* is positive. These facts prove GDF8
uniformly down to zero age. A fixed Gaussian floor only shifts F by
epsilon Z; restricting |Z|<=1 and epsilon<=1 preserves all compact
bounds, with its positive Gaussian probability included in the constant.

The complete colored densities are at least kappa m_*/E_1(C eta).
Coordinatewise monotonicity of xy/(x+y) gives the homogeneous lower
Brier density, including the factor one half when both retained masses
are at least m_*. Additional mass and tails increase that lower bound.
The elementary upper bound on E_1(CA tau^(sigma+1)) by
C[1+log(1/tau)] on 0<tau<=delta<=1 then proves GDF9.

Under the explicitly assumed compact-color mass bound for M_t on J,
and the stated horizon containment of J+tau, the transformation T=t+tau
has unit Jacobian. Positive Fubini gives the exact logarithm of the
logarithmic prefix in GDF10. This is an actual-law conditional lower
bound, not a fixed-prior substitution into the dynamic population.

The resulting divergent fine cost refutes transfer of the old constant
fine budget to this full dilation repair whenever GDF7 holds. Proving
GDF7 for the current native family is a separate interface; the present
audit neither assumes it silently nor establishes a target counterexample.
