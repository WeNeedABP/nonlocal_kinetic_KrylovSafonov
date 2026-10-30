# Reconstruction audit of all-order stationary kinetic OU spatial absolute continuity

Date: 2026-10-30. Reviewer: /root/fixed_cutoff.
Reviewed source:
scalar_stationary_kinetic_ou_spatial_ac.md,
Git blob d7392f7d01a3cdf5a0d9f9b6396c949cddb9a65f.

Result: NO_GAP_FOUND in the stated actual-law qualitative theorem.
No ancient stationarization or decoder-retention conclusion is reviewed.

Authorship disclosure: this reviewer proposed the bounded local-flux
test and low-order BV extension subsequently incorporated in SOA3a/SOA5.
Those portions were separately reconstructed by /root/scalar_defect
before the reviewed source was frozen. The present note records a full
reconstruction, rather than presenting those own contributions as an
independent discovery. The original sigma>1 proof was reviewed independently.

## 1. The shrinking bump and its critical-order drift payment

For f_delta(y)=g(y/delta), boundedness and the centered Hessian estimate
give |delta^sigma L_k f_delta|<=C uniformly in the actual row.
At y=0, all increments are nonpositive and the marks |w|>delta give
the uniform negative contribution -2lambda/sigma after scaling.
At each fixed nonzero y, only the O(delta)-length receiving interval
near -y contributes once delta<|y|/2, so the scaled generator tends
to zero uniformly over admissible coefficients.

For sigma>=1, the scaled drift is
delta^(sigma-1)b_t g'(Y/delta), dominated by C|b_t| after localization
and pointwise tending to zero, including on Y=0 because g'(0)=0.
This justifies the use of dominated convergence even at sigma=1.
An actual limit of the generator on Y=0 is unnecessary: its uniform
strict negative upper bound and the vanishing complement already
force zero occupation. Endpoint terms are bounded by O(delta^sigma).
Compact stopping pays all drift terms without initial moments.

## 2. The optional global moment fact uses no hidden independence

For the fixed terminal stochastic convolution Z_t, the deterministic
OU multiplier transforms the compensator by its sigma power. Its
total effective stable time is uniformly bounded. The usual
large-mark probability plus small-martingale variance split yields
the asserted tail and all moments p<sigma, without independence
between the row and the retained past.

Because e^(-beta t)V_0 tends to zero in probability for any finite
initial random variable, stationarity implies Z_t converges weakly
to pi_V. Lower semicontinuity pays the stationary p-moment.
When sigma>1 choose p>1; Minkowski then pays the spatial convolution
and the corresponding stationary X moment. This entire section is
an additional fact, not a premise needed for the all-order proof.

## 3. Local flux is paid by a bounded observable

For f_R=Phi_R(x)psi(v), the only unbounded generator term is
(v-kappa x)Phi_R'(x)psi(v). Its negative part is bounded because
v psi(v)>=|v|-C and Phi_R' is compactly supported in x.
The velocity drift is bounded by compact support of psi', and
the jump operator is bounded by the stable smooth-test estimate.

Thus the lower generator bound in SOA3a.1 is valid pointwise,
uniformly over the predictable row. Stopped Ito pays the nonnegative
integral of |V|1_(|X|<=R) by bounded endpoints and a constant times
T. Fatou removes compact stopping; no large-tail first moment was
inserted. Stationarity gives local integrability of the unweighted
velocity flux.

For a compact smooth test phi(x), its primitive may be bounded
without being compactly supported. Applying the ordinary path
chain rule to that bounded primitive is legitimate, since its
derivative has compact support and the just-proved local flux
bound supplies absolute integrability. Stationarity therefore gives
integral phi dj=0 directly. This correctly proves j=0 without a
global finite-flux assumption or an unjustified boundary at infinity.

## 4. Exact PSH scope and OU drift adaptation

The inherited PSH source
projected_singular_velocity_hyperplane_20261027a.md,
cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07,
was read in full for this review. Its matrix-measure theorem is
used at the exact saved scope: finite row divergence forces
rank-deficient singular polar.

Replacing the tangent (1,v) by (1,v-kappa x) and multiplying by
a compact spatial cutoff preserves positivity and local
equivalence with dt pi_X. For the tests exp(-v^2)a_j(x,v),
the OU velocity drift, spatial derivative, cutoff derivative
and jump generator are all bounded on the fixed compact x support.
Thus the row divergences remain finite measures.

In dimension one a rank-one positive weighted moment matrix
forces a single conditional velocity on the singular spatial part.
The zero unweighted stationary flux then identifies it with
v=kappa x. Local conditional first moments exist almost everywhere
by the compact-exhaustion argument from SOA3a; a global moment
was not silently used.

## 5. The order-below-one exclusion is exact

At 0<sigma<1 the small-jump absolute variation is summable on
bounded time intervals. Evenness makes its absolutely convergent
compensating first moment zero, while the large jumps are finite
in number. Hence V is BV and its Lebesgue-a.e. ordinary derivative
is exactly -beta V.

For Y=V-kappa X, the a.e. derivative is the displayed linear
drift. At almost every point of the level set Y=0, differentiability
and the Lebesgue density theorem force that derivative to vanish.
Substitution of V=kappa X gives -beta kappa X=0. Positivity of
both beta and kappa therefore puts X=V=0 on that level set,
up to null physical time.

The direct velocity bump has scaled OU drift
-beta delta^sigma (V/delta)g'(V/delta), uniformly O(delta^sigma).
All other bump estimates are unchanged. Thus V has zero occupation
at zero at every order. This excludes the Y=0 occupation also below
order one, while the general-drift bump handles sigma>=1.

Stationarity converts zero time occupation into pi{V=kappa X}=0,
and the singular spatial mass is zero.

## 6. Scope retained

The reviewed theorem establishes spatial absolute continuity for
genuinely one-time-stationary one-dimensional kinetic OU laws with
arbitrary predictable increment-even stable rows, at every order
0<sigma<2 and without moments.

It neither constructs a stationary law from the ancient sharp
family nor proves that a physical-time-dependent spatial decoder
survives log-time averaging. It also makes no quantitative density
claim. The separate QSP candidate,
cutoff_stationary_ou_spatial_krylov.md, has its own direct
positive-current/PTC argument and requires its own audit.
