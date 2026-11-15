# Independent audit of the Whitney-reference spatial power theorem

Date: 2026-11-15 UTC. Reviewer: /root/spatial_trace.
Verdict: **CHECKED / NO_GAP_FOUND for the exact finite multifocal class.**
The result is an actual-law proper-class theorem. This audit does not
upgrade it to the unrestricted target or to bounded-data smoothing.

## Exact version and review independence

Reviewed in full:
`../notes/alternate_whitney_reference_intervals_give_full_law_spatial_power_nonconcentration.md`,
WPI v1, blob `2973016110a34394105d2222f94bbc72d4601e3b`.

The reviewer did not derive the adaptive Whitney reference, width
potential, likelihood iteration, or power upgrade. WPI discloses joint
derivation by /root and /root/independent_route; this is a separate
reconstruction. The reviewer previously audited some supporting
proper-class calculations. The relevant exact sources were reopened:

- HTI v1 `0b8044d177f4f4d61410c673bde3827a345b3464`, read in full;
  only its joint domination HTI4 is needed by WPI.
- DWG v1 `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82`, exact positive
  word formula, row-mass bound, and affine localization.
- FIO v1 `6331c39242d9ddd3b143cc7366762bc13d6bc410`, previously read
  in full for QFO; WPI's localization-before-suffix argument was also
  independently reconstructed below directly from DWG.
- QFR v1 `ab4f2535159c194c7d61fa66488c0eb59b669efc`, previously
  independently audited in this run, including its real-frequency,
  positive-kernel and exact rescaling interfaces.

## 1. Exact original law and positive expansion

WPI keeps one globally transported row, one cosine phase on each
disjoint even physical mark set, a finite family of finite total mark
intensity, and the complete isotropic stable baseline. Positivity is
|epsilon|<a_0. The phase vectors and their magnitudes are unrestricted.
No spatially periodic modification of the transport is inserted.

The backward frequency formula has the correct output-symbol
orientation: before interaction l its physical mark factor is
A_(j_l)(eta_(l-1)(a_l))/2, while the free interval after the prefix has
eta_l(u)=u(k+S_l)+Z_l-tS_l. Fixed phase shifts have modulus one. Thus the
positive weights dominate the actual signed or complex Duhamel terms.
The independent row-mass bound W_K<=a_0^(-K) gives pointwise absolute
convergence for every member of the stated class.

Splitting a_0=c+d_0 with |epsilon|<c<a_0 is legitimate. The c part
generates a genuine probability holding clock when it is nondegenerate,
and d_0 remains available for geometric localization. These are
frequency-expansion clocks, not physical jump waiting times.

## 2. Full wait/mark domination and its scale comparison

HTI's reference is a normalized PRODUCT probability with joint density

    (kappa/Z_sigma) exp(-kappa R^sigma s)
                                      min(R^2|w|^2,1)ds nu_sigma(dw).

The cancellation of its waiting-rate factor R^sigma with the radial
mark normalization is correct. Normalizing u=R^sigma s and the affine
coefficients gives the uniform action lower bound J(u)>=k_sigma u
for u>=1. The cosine numerator is bounded by
2(1+u)^2 min(|Rw|^2,1). Choosing kappa sufficiently small therefore
dominates the COMPLETE true joint clock, not just its two marginals.

For 0<r<=R the slower exponential is larger and the ratio of the
truncated quadratic mark factors is at least (r/R)^2. This verifies
WPI7 pointwise for all waiting times and all physical marks. It is the
specific joint density, not a generic scale-family assertion, which
makes the later reference construction work.

## 3. Whitney leaves and the negative-width estimate

For S!=0, decomposition parallel and perpendicular to S gives WPI8:
the norm plus the positive floor is comparable, with factors 1 and
1/sqrt(2), to |S|(|t-t_*|+delta). A good leaf satisfies
length(J)<=dist(t_*,J)+delta, so the maximum of the latter affine
distance on J is at most twice its minimum. Hence the stated
2sqrt(2) comparability of R, and the ratio interval for r_J/R(t),
are correct. WPI10 follows with D=32 C_0.

At each dyadic depth a bad interval must lie within one interval-length
of t_*. There are uniformly at most four such dyadic parents. The
stated bound of eight new terminal leaves and the more conservative
tail 16*2^(-m) are therefore valid. The only point which can remain
unresolved when delta=0 is t_*, a null set. Summation by parts of the
depth tail gives the displayed bound for E 2^(beta D_I). Its excess
over one is O(beta), uniformly for 0<beta<=1/2. This checks WPI11,
including arbitrarily small intervals and roots at their endpoints.

The reference records the chosen leaf BEFORE sampling its wait/mark
from a law constant in external time on that leaf. Once the output
has absolute age b, retention imposes only t>b. Thus the next
conditional external-time law is exactly uniform on J intersect
(b,infinity). Mark routing and its sign add no further time weight
within J. This is proved for the reference only.

If the retained fraction is p, the alive probability times the new
negative width is

    (|J|/ell) p (p|J|)^(-beta)
             =ell^(-1)|J|^(1-beta)p^(1-beta).

Dropping its last factor, integrating the probability reference, and
summing leaves proves WPI13. In particular no inverse survival
probability is lost at the true horizon; dead histories contribute zero.

## 4. Joint likelihood moments under nonuniform true posteriors

The same deterministic leaf labels and interval updates are attached
to the true clock. On the JOINT space containing t and the recorded
history, the only one-step likelihood is K_t/Q_(r_J). It is bounded by
D. Conditional on that full previous information, its retained first
moment is at most one, even though the true time posterior need not
be uniform. Therefore its pth moment is at most D^(p-1), and conditional
iteration proves E_Q L_j^p<=D^((p-1)j).

This is the main point at which a mistaken marginal-posterior argument
would fail. WPI conditions on t for the likelihood estimate, and
conditions only on recorded reference history for the uniform-time
geometric estimate. Holder subsequently combines estimates on the SAME
joint measure. Neither conditioning statement is substituted for the
other. The construction has no infinite-tree nonexplosion premise.

## 5. Long interval extraction and common output geometry

Every order-K age simplex has a free interval of length at least
t/(K+1). On a selected interval of length at least h/(K+1), affine
norm equivalence controls both slope H=k+S_j and its value at the
interval's start. Since that start lies in [0,2h], it also controls
the intercept Z_j-tS_j with a structural factor. This proves WPI15
with b_K>=b_(sigma,h)(K+1)^(-1-sigma), for all sigma in (0,2).

The unused d_0 damping is extracted FIRST. The resulting localization
F_(K,j) depends on the prefix sums and t but no unintegrated suffix
variable. Only then is the simplex-piece condition dropped and the
older suffix summed by the exact c-clock row bound. The prefix has
mass c^(-j) times its retained transition probability. These two factors
give c^(-K) and prove WPI16. When j=K the remaining final survival
is bounded by one; when j=0 the stated baseline localization applies.

Under a recorded alive reference history, t is uniform on I_j. If
|S_j|>=|k|/2, the integral of exp(-const|Z_j-tS_j|^sigma) over the real
line is at most C b_K^(-1/sigma)/|k|. Dividing by ell_j, truncating
at one, and using min(1,x)<=x^beta gives exactly the negative-width
factor in WPI17's precursor. If |S_j|<|k|/2, the slope frequency
|k+S_j| is large; its exponential gives the same bound using ell_j<=h.

Integrating WPI13 and then applying Holder with WPI14 gives
D^(j/p') C_beta^(j/p'), frequency exponent gamma=beta/p', and
polynomial order exponent gamma(1+sigma)/sigma. Summing the K+1
possible long intervals gives WPI18. All these estimates concern
ONE fixed observed frequency. No common frequency-block reference
has been implicitly assumed.

## 6. Actual-law power conclusion and small balls

With beta=1/4 fixed, choosing p' sufficiently large makes
(|epsilon|/c)(D C_beta)^(1/p')<1 at every fixed contrast reserve.
The resulting positive gamma is structural and can be taken below
1/4. The polynomial in K is harmless in the geometric sum. This
proves the stated time-integrated L1 bound for the actual characteristic
function. The conservative positive row contracts finite signed
initial total variation, so |Phi|<=M and the L2-in-time single-mode
bound follows immediately with the same exponent.

For a positive spatial measure the QFR sinc-square bound gives
N^(-d) times the Fourier square integral on a box of side O(N).
Integrating WPI2 over this box costs N^(d-gamma) because gamma<d.
The result is N^(-gamma), proving the small-ball estimate with the same
gamma. The torus Fejer version has the identical power count. Neither
argument presumes a spatial density.

The real-frequency/constant-phase class is closed under QFR's exact
kinetic and Galilean transformations. Restart at a deterministic time
and phase, scale velocity by tau^(1/sigma), space by
tau^(1+1/sigma), and time by tau. This proves WPI20 with the mass-squared
factor for arbitrary positive finite initial mixtures. No velocity
moment is needed.

## Scope and remaining obligation

The theorem supplies uniform actual-law SINGLE-frequency decay and
spatial small-ball power nonconcentration for the stated finite dense
multifocal cosine class. Its assumptions include globally linear
transport, a complete isotropic stable baseline, disjoint physical
bands with one cosine phase each, and a finite family at each stage.
The constants are independent of that family's size, intensity and
frequencies, as claimed.

The reference depends on the observed frequency. Consequently this
proof does not yet give a common frequency-block estimate, spatial
L2 density, arbitrary-set nonconcentration, colored-law overlap, or
regularity for arbitrary bounded payoffs. It makes no extension to
all measurable increment-even elliptic rows. Those distinctions are
correctly stated in the source. No revision was required by this audit.
