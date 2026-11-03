# Independent audit of the weighted posterior barrier and Holder bootstraps

Date: 3 November 2026. Author: /root.
Verdict: NO_GAP_FOUND in the exact auxiliary and proper-class scopes below.
These are mathematical reconstructions, not formal verification or an
unrestricted-target proof.

## Exact files read completely

- WPD, `alternative_weighted_pointwise_decoder_all_dimensions.md`,
  `c465ab198d25b3592c4e65e8d1080c038608efbc`.
- VBA, `communication_variance_bootstrap_quadratic_holder.md`,
  `936cac40116b754cb58a40648755773ddd6a4080`.
- KVB, `communication_kato_variance_bootstrap_holder.md`,
  `71004e62d0250ecbdf085528bdcd3e519d48b8aa`.
- KQH, `communication_reference_kato_quadratic_holder.md`,
  `e73a5d4ce6ca4801ca17d75a5edf3389830396ff`.

Root authored and reconstructed QHT, QHD and HBC, read MSD/PSD in full,
and previously checked the exact Serre tensor theorem and its measure-
divergence scope. Those dependencies retain their stated hypotheses.

## WPD: positive far arrivals, not an invalid absolute product bound

The test F=w(v)g_ell(y-x-u v), with w=(1+|v| squared)^(-1), has zero
free kinetic derivative. Its relative derivatives are controlled on
velocity shifts of size at most 2r when ur/ell is small. This pays
the local product generator and its cross term. HBC's coercivity
argument still works when restricted to marks in B_r: its positive
forcing at the zero set uses only a fixed portion of that ball.

The crucial far-arrival comparison is valid at ONE fixed receiver.
For each receiving v', one of v' plus or minus 4ar e lies outside
the narrow zero strip of the excursion test. The terminal weight F
changes by a bounded factor under that shift. For original marks
of length greater than 2r, both shifted marks stay outside r and
have comparable lengths. The full stable upper and LOWER bounds
then compare the two mark densities after a unit-Jacobian translation.
No value of the original kernel at a shifted receiver is used.

The intervening annulus contributes at most C r^(-sigma)F. Positivity
allows the comparison coefficient to be reduced to any smaller theta,
so this annular error is proportional to theta. That fact is needed
when it is absorbed into the positive small-mark forcing.

The resulting inequalities are

    L(FA)>=theta LF+c r^(-sigma)F-C r^(-sigma)FA,
    LF>=-C_P r^(-sigma)F.

Their signs reconstruct. No upper relative bound on LF is required
or asserted. For the exact ratio R=E(FA)/E(F), the coefficient of
P'/P is theta-R. It is nonnegative on R<=theta, so the one-sided
lower bound for P' gives R'>=c' r^(-sigma) there. Absolute continuity
prevents a downward crossing of theta, and yields the claimed
minimum of theta and c' h r^(-sigma) from any nonnegative initial
ratio. Positivity and continuity of P on the compact retained time
interval justify division. Bounded smooth focal tests justify the
expectation identities without an initial moment.

Choosing h=epsilon ell/r and integrating the same-law tail bounds
over r gives the three scales Psi_sigma. The all-direction clipped
loss bound then gives a finite weighted covariance floor, since
w|v| squared is bounded. This is a dynamic fact using the full
lower mark floor. It is not the false scalar-to-vector extension
of HBC's algebraic lemma.

The moment tensor has trace exactly the ordinary observed density.
Its divergence tests are w and v_iw, all bounded C2 functions with
bounded derivatives, and its transport fluxes v_jw and v_iv_jw are
bounded. Thus both interior absolute divergence and the two actual
time columns are paid. Spatial cutoffs cost its integrable trace
times C/R. The checked dimension-(d+1) Serre theorem gives
integral(det M)^(1/d)<=C; the determinant identity and covariance
floor then give integral rho_w^(1+1/d)<=C/Psi_sigma. The thickening
criterion follows by retaining the copy mass in B_1 before applying
Holder. It is scale-dependent, not uniform integrability.

## KQH: the uniform restart premise really constructs the new law

The ordered-time induction gives E_R A_h^n<=n! kappa(h)^n because
the reference is Markov after every deterministic intermediate time
and the Kato bound is uniform in ALL starts. Truncation pays an
unbounded action density. Small-interval exponential moments and
subdivision give all fixed finite-horizon exponential moments.

For the likelihood, the exact half-power identity uses the stochastic
exponential with jump ratio vartheta^(2p), followed by a deterministic
Taylor remainder integrated against the RANDOM action clock. The
Cauchy--Schwarz step leaves E exp(C_p A_h), rather than silently
replacing A_h by its expectation. This gives true density and the
short-time L2 bound. The new-law action is separately paid by
E_R[Z A_h] and the first two reference action moments. Only then
is the relative entropy bounded by C kappa(h).

Time-integrated absolute convergence of the canonical drift correction
follows from Cauchy--Schwarz with integral |w| squared nu; evenness
makes it zero. Exact path equivalence gives occupation AC for all
local a.e. repairs. Large-action intervals use the trivial variation
bound, so they do not create an omitted range of scales.

The explicit soft-cutoff row has the displayed quadratic integral:
the inner piece is r(v)^(-sigma)/(2gamma-sigma), the outer piece
is [r(v)^(-sigma)-1]/sigma. Its L1 mark difference diverges when
gamma<=sigma. The reference velocity-density bound gives the
uniform |v|^(-p) occupation estimate for p<min(d,sigma). The mixed-
norm condition is precisely the time-integrability condition on
the kinetic density norm. These coefficient premises remain extra.

## VBA: cross the critical exponent before using curvature Cauchy

The first QHD estimate has velocity exponent sigma/2. Subtracting
the deterministic kinetic-center payoff is legitimate because the
likelihood has mean one. Its squared velocity fluctuation has the
TRUNCATED critical bound h log(e/h), not a finite full sigma-moment.
The squared position term has expectation O(h), and the true
endpoint-exit complement also costs O(h). The proved likelihood
variance O(Bh) therefore gives h sqrt(log(e/h)) comparison error.

The chosen delta_1 lies strictly between 1/2 and min(1,1/sigma).
Its first-derivative local dyadic argument consequently gives a
velocity exponent beta_1 strictly between sigma/2 and one. The
large Bh regime is paid by boundedness with B^(delta_1), which is
bounded by C(1+B); it does not require a missing small-scale cutoff.

Only AFTER this strict exponent is obtained does the original
curvature square become integrable in nu. Small marks use
|delta_w squared f|<=C A_1|w|^beta_1; all other marks use the
bounded ORIGINAL exterior velocity values. Evenness and mark-L2
Cauchy give the exact operator difference bound. Thus the same
classical f solves an additive-reference equation with essential
forcing bounded by C(1+B^(3/2))(M+H).

The local additive lemma is also complete. Uniform weighted L1
kernel derivative estimates hold at every fixed derivative order
by the same Schwartz-small-mark/finite-moment-large-mark split.
For delta sigma>1 the dyadic velocity-gradient series converges
uniformly; its differences have Holder exponent delta sigma-1.
The later global cutoff is taken inside that already controlled
region, so its norm is controlled. For time comparison, spatial
noise is estimated at the SAME final velocity, then the velocity
Taylor term is taken at a deterministic kinetic center. The linear
term has zero expectation because sigma>1 and the reference is even.
The remainder has order h^delta. The final ballistic displacement
retains the smaller x exponent. Every alpha<sigma/(1+sigma) follows,
with no endpoint claim or surviving individual derivative constant.

## KVB: finite bootstrap, unbounded forcing and the integer case

KQH's sharper L2 formula gives likelihood variance O(kappa(h)).
For delta<1/2, both squared payoff exponents are subcritical stable
moments, so the comparison improves its order by theta/2. The
theta/4 stepping scheme stays strictly below min(1,1/sigma) until
it first crosses 1/2. If it hits 1/2, the explicit logarithm permits
the next capped step. There are finitely many predetermined buffers;
the nonoptimal stated polynomial power of (1+B) dominates both the
repeated sqrt(B) factors and every large-action B^(delta'/theta) term.

The strict velocity exponent gives the ORIGINAL forcing bound
C A_str sqrt(b). The next expectation is under the ADDITIVE
reference, where Cauchy in elapsed time and probability gives
sqrt(h kappa(h)). Its own-exit restriction can only decrease that
nonnegative integral. The exact stopped classical formula and
occupation AC pay this unbounded forcing without a law swap.

For theta<1, the final approximation order delta_*=(1+theta)/2
is strictly below one. The higher-velocity dyadic lemma applies.
If delta_* sigma=1, keeping the exact x exponent and using any
velocity exponent beta' between sigma/(1+sigma) and one preserves
the desired time exponent. The critical integer case therefore
does not force a loss in KVB's stated Euclidean alpha. For theta=1,
the proof keeps every strict subendpoint alpha and asserts no endpoint.

The conclusion is a substantial proper-class extension, including
unbounded instantaneous reference action. None of these arguments
derives that action premise from the original target hypotheses or
from the invariant sharp-profile fidelity budget.
