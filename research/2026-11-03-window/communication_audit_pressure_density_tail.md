# Independent audit of the pressure-density-tail criterion and additive positive-age payment

Date: 3 November 2026. Auditor: `/root/communication`.
CANDIDATE_VERSION:
`pairing_pressure_density_tail_criterion.md`, frozen Git blob
`286de9e79d5d12ee3c99cc08e5b6d000837cdc39`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent written reconstruction.
The auditor did not author PDT/AGE. The review used the complete frozen
note and the relevant KRC, MC, BCI and GSL/GSC source statements/proofs.
This is not formal verification or a whole-target audit.

SCOPE_CHECKED_AND_NOT_CHECKED: PDT1--9 and AGE1--3, including all extra
density, age, bounded-velocity, common-observation and source-clock
premises. No proof of the unrestricted density-tail premise PDT6 is
supplied by this audit.

VERDICT: NO_GAP_FOUND at the stated conditional and proper-class scopes.

## A1. The physical square receiving budget

At a live departure `|v|<=R` and receiver `|r|<=L`, the target lower
row gives `K(v,r)>=lambda(R+L)^(-1-sigma)` off the negligible diagonal.
The triangle-square inequality then gives exactly PDT2 from PDT1.
All departures, labels, and source-restored original U values belong
to the same actual law.

For a fixed original continuous U, common observation changes its
value at the latent base to the observed base by a modulus tending
to zero on the enlarged compact. The observed threshold current
discrepancy is the integral of `(I-U(t,x,r))(1,v)1_(v<r)`.
Cauchy--Schwarz, bounded velocity, finite threshold length, finite
time length and uniformly bounded phase mass give PDT3. This is a
profile-by-profile observation limit, not a family-uniform modulus.

## A2. The fragile matrix domination is genuine

KRC4 and MC5 split the matrix product into symmetric posterior pairs
for the SAME positive observation. For the whole original-threshold
current, the straddling threshold length is controlled by
`(1+L^2)(arctan(v)-arctan(w))`. For its immutable binary component,
KRC's genuine fixed-stop opposite-color clearance controls the
difference-tag numerator by the same monotone covariance.

Consequently the two separate bounds

    int_(−L)^L |N h_1|dr<=C_(K,R,L) COV,
    int_(−L)^L |N h|dr<=C_(R,L) COV

hold at each observed base. Multiplication of the second integrand
by the bounded scalar U(t,x,r) costs its absolute bound B. No
derivative or ambient representative of U is used in this mass
estimate. The triangle inequality therefore proves PDT4 exactly.
The argument is for original thresholds; it has not silently used
a differently transformed readout threshold.

## A3. The density split and rates

For `rho_e<=A`, every entry of N is bounded by `C_R rho_e<=C_R A`.
PDT3 pays the integral there. On `rho_e>A`, the preceding
pointwise-in-base integrated-threshold domination pays it by COV.
This proves PDT5 with the displayed limit order.

The chart Jacobian introduces no missing factor: the pushed
horizontal density is `N E/det DS`, whereas change of variables
has Jacobian det DS. Thus its chart total variation equals the
physical integral of `|N E|`.

The three sufficient hypotheses in PDT3 are correct. In particular,
bounded velocities give `COV<=C_R rho_e^2`; an `L^(2+epsilon)`
bound makes the high-density tail at most `C A^(-epsilon)`.
Balancing against `A sqrt(Delta)` gives
`A=Delta^(-1/[2(1+epsilon)])` and rate
`Delta^(epsilon/[2(1+epsilon)])`. Positive convolution is used on
an enlarged compact or an appropriate bounded-mass extension, as
already stipulated in the note. Uniform integrability of pressure
against physical dt dx is also sufficient because
`|{rho_e>A}|<=C/A`.

## A4. Source-time measures and faces

MC5 gives

    DS-N=[[a,0],[G_1,1]],
    a<=1+C beta_e,       |G_1|<=beta_e.

The regular source density in PDT8 gives a bounded multiplier and
is paid by PDT3. For the rare time measure use
`|E_e|<=C_(R,B)rho_e`, integrate space and threshold FIRST, and
then use the uniform phase mass at every observed time. This gives
the rare total-variation term in PDT9 even when that source measure
has atoms.

GSC11 gives total phase-source density at most
`2(f_h+lambda_A S_h)`, and GSC9 supplies `f_h<=C/h`.
Thus the stated interior regular source-clock multiplier
`C(1+h^(-1))` is correct. The source-restoration and nonnegative
original-row energy are exactly the GSC premises noted in PDT1.
True initial/terminal restriction faces need not be rare and are
NOT paid by this calculation. The frozen note explicitly leaves
those faces and normalized-time cutoff work separate; its
conditional clock statement must retain that qualification.

## A5. Additive phase density and the actual selected source

For a scalar additive row, the joint characteristic function is
exactly

    exp[-int_0^t Psi(eta+(t-r)xi)dr].

The finite-dimensional norm comparison in AGE1 gives lower bound
`c t(|eta|^sigma+|t xi|^sigma)` for its exponent. Integration in
eta and xi gives `C t^(-1-2/sigma)`, the correct scalar kinetic
phase-density scaling. The same proof applies to the deterministic
residual row `K-j_A`, whose retained lower floor is positive.

In this ADDITIVE class, the selected finite Poisson channel and
the residual Levy process admit independent drivers. Conditioning
on first-channel survival at the left edge therefore leaves the
aged residual-channel law. Its density bound is paid by the fixed
positive launch-to-left-edge age. Conditional on the exact
distinguished time, every following operation is a determinant-one
kinetic shear, an additive convolution, or the genuine velocity
mark convolution. Each preserves a phase L-infinity upper bound.
The subsequent original additive row does so as well. Integrating
a probability law for the distinguished time adds no factor 1/h.

The alive law is a positive submeasure of this un-killed selected
law. Restricting live velocities to [-R,R] consequently yields the
factor 2R in AGE3. A spatial marginal bound alone would not give
the same conclusion under shear; the note correctly requires the
JOINT phase bound.

## A6. Exact non-transfer and relation to the focusing diagnostic

The proof of AGE uses additive independent increments throughout
the subsequent evolution. It does not resume arbitrary measurable
feedback after the initial smoothing interval. SRS shows why that
distinction is material: smooth full-phase data and positive
initial additive age alone do not propagate a terminal phase or
position density through arbitrary later feedback.

This does not contradict the conditional PDT criterion. The
criterion asks for pressure-specific density-tail control in the
actual original-profile family; SRS/STS assert no such profile
fidelity. Nor do pathwise pressure-clock exponential tails alone
prove uniform integrability of the projected density. The frozen
note maintains these distinctions.

ISSUES: None material found. The remaining load-bearing premise
is precisely PDT6 (or another actual pressure payment replacing
it), plus the stated source and true-face obligations. No density
hypothesis has been added to the authoritative target.
