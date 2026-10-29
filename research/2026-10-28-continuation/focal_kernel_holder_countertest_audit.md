# Independent raw-law and label-interface audit of focal kernels

Date: 2026-10-28. Reviewer: `/root/l1_countertest`.
Candidate: `focal_kernel_exact_holder.md`, complete FPH1--6 read at
Git blob `b76783d4bd6fa256cbd3e6757b4735d948f180ff`.
Verdict: **NO_GAP_FOUND** in the stated proper class, conditional on
the separately audited original sharp-failure/actual-label reduction.

The reviewer read the complete XIH source and existing ROR/NDF audits,
independently reconstructed the VCF/ASC clock interfaces, and read the
complete inherited TFS source at blob
`4485189182ba4780faeb435e6d169f94bf32ab90`. This audit checks the new
focal class, original-coefficient extension and raw diagonal, literal
Markov realization after the projective map, and passage to the
exact-label contradiction. It does not recertify every inherited
STF/STE/DSC/MRP/LSP proof from first principles.

## 1. Class invariance and representative repairs

Substitution of the displayed kinetic Galilean map gives

    x+(tau-t)v
      =x0+(tau-t0)v0
         +r^(1+sigma)[x'+((tau-t0)/r^sigma-t')v'].

The terms in t'v0 cancel exactly. Thus the original class is invariant
with focal parameter (tau-t0)/r^sigma, including arbitrary measurable
dependence on the displayed time and focal-coordinate variables.
There is no additional current-velocity argument after the substitution.

At each fixed time, the map (x,v)->z=x+(tau-t)v is a surjective linear
map of rank d because its x block is the identity, even at t=tau.
Fubini in these linear coordinates therefore permits stable/evenness
representative repairs in (t,z,w) on the image of the stopped equation
region. Extending that representative by the even baseline in the
same variables preserves the focal form. Original equation/source
exceptions remain joint Lebesgue-null base sets; the finite-stage
phase-density construction pays them without introducing a separately
x-dependent repair.

The classical test-function cutoff does not alter the coefficient.
Replacing only small increments by the additive baseline does alter it,
but preserves focal dependence and has the same vanishing compact
Hessian error used in ROR. Removing the fixed even channel J likewise
preserves the class. Thus the marked-count/no-selected-jump construction
from XIH applies to these SAME finite-interlacing raw laws.

For each sharpness parameter, the selected residual laws approximate
the designated Q_alpha, not an unrelated weak realization. A weak
diagonal then converges to the SAME final actual LSP law Q with its
nontrivial initial tag and immutable spatial classifier. Only the raw
laws are claimed to retain the focal coefficient and Markov property.
This is exactly the distinction required for the final Fourier-bound
passage.

The backward-time/reflected-velocity convention also checks: the
elapsed focal argument X+(tau+t)V becomes X+(-tau-t)Vbar when
Vbar=-V. The transformed focal time is -tau, and the increment sign
change preserves evenness and the stable bounds.

## 2. Safe interval and exact projective dynamics

Every focal-parameter sequence has a subsequence converging to a finite
tau_* or escaping in absolute value. In the finite case one may choose
an interior closed time interval disjoint from tau_*; in the escaping
case any interior closed interval works. Removing finitely many terms
then makes

    a_n(t)=(tau_n-t)/(tau_n-t0)

strictly positive with uniform upper and lower bounds, and with bounded
derivatives. The parameters converge smoothly to the analogous finite
limit, or to a=1 when |tau_n|->infinity. The interval may depend on the
finite limiting focal time; the compactness contradiction needs only
one such positive-time interval.

Writing D_n=tau_n-t0, direct semimartingale differentiation gives

    d(a_n V_n+X_n/D_n)
       =a_n dV_n+(a_n' V_n+V_n/D_n)dt=a_n dV_n.

Also d(X_n/a_n)/dt=W_n/a_n^2. Hence beta_n'=a_n^-2 makes the new
position derivative exactly W_n. The original focal coordinate is

    X_n+(tau_n-t)V_n=D_n W_n.

These identities hold pathwise, including jumps, and use no regularity
of the Borel kernel.

Under a W increment z=a_n w and clock beta, the compensator acquires
the Jacobian a_n^-d and the time factor a_n^2. This yields exactly
FPH3.2, including the transformed fixed-channel term J(z/a_n). Applying
the stable power to z/a_n gives the total comparison factor
a_n^(2+sigma), uniformly bounded above and below on the safe interval.
The new kernel is increment-even and independent of the new position.

The canonical truncation correction is an integral of an odd increment
over a finite symmetric annulus against an even density, so it vanishes.
The continuous finite-variation terms already canceled in the displayed
identity; no velocity drift or continuous martingale part is created.
This remains valid throughout 0<sigma<2 and uses no first velocity
moment.

## 3. Why the transformed RAW velocity is a common Markov family

The assertion is stronger than identifying a formal generator and is
correctly proved using the particular finite-interlacing construction.
For fixed n, its additive small-jump residual baseline is a deterministic
function of the increment (the original baseline minus J on the small
region). Multiplication of its noise by the deterministic a_n(t),
followed by deterministic time change, gives an additive driver with
deterministic time-dependent Levy measure and cutoff a_n(t)delta_n.
It therefore has independent increments in the enlarged clock-time
construction and introduces no dependence on the starting position.

Exogenous proposal times/marks transform by the same deterministic
clock and increment maps. Their rate remains finite for each n on
this interval, since a_n is bounded above and below. At a proposal,
the acceptance depends only on time, D_n W, and the proposed increment,
so it is a Borel function of (beta,W,z). The recursive accepted-jump
construction is consequently one consistent time-inhomogeneous strong
Markov velocity family. It is common to both tags and all initial
positions. This does not require uniqueness of an arbitrary weak
martingale problem or a Markov property of the eventual limit.

Conditioning at deterministic t0 on the full raw starting state and
initial tag is legitimate: those variables are known before the future
construction. The arbitrary new initial velocity
W_n(t0)=V_n(t0)+X_n(t0)/D_n causes no loss because the NDF estimate is
uniform over starting velocity. The arbitrary initial position Y_n(t0)
contributes only a unit Fourier factor. Thus averaging preserves the
tagged characteristic-function bound FPH4.1.

## 4. Limit and full-support contradiction

The limit X is continuous, so tagged positions converge at every fixed
deterministic time. The deterministic factors a_n(t) converge to a
positive a_*(t), and beta_n(t) has a positive lower bound when t stays
in a compact subinterval after t0. NDF's exponential Fourier bound is
therefore a common majorant integrable against every polynomial in
frequency. It passes to the spatial law of X(t)/a_*(t), with no Markov
assertion about that law. Fourier inversion gives smooth tagged
densities; nonzero scalar dilation gives the same property for X(t).

Choose a time in the safe interval where LSP visibility holds. Both
tagged densities are then segregated almost everywhere. The actual
conservative Q retains the even stable characteristics, and conditioning
on either INITIAL tag preserves them. TFS gives full spatial support
to both positive-mass tagged marginals at this time. A continuous
nonnegative density of positive mass is positive on some open ball;
full support of the other marginal gives positive mass there, and
its continuity gives an open overlap. This contradicts segregation.

The contradiction is available for every finite limiting focal time
and every escaping subsequence. It therefore proves the asserted
uniformity in tau by the original structural failure quantifier. It
does not require a density or any other regularity at the focal time
itself.

## 5. Exact scope retained

The new proper class allows arbitrary measurable dependence on t and
the FULL d-dimensional coordinate x+(tau-t)v, with one scalar tau
common to all spatial directions. All dimensions and all
0<sigma<2 are included. There is no separate v argument, matrix focal
time, or unrestricted (t,x,v) dependence in this audit. The proof
concerns this coefficient class and does not replace it by a statement
about solutions assumed to factor through a focal coordinate.

Subject to the listed inherited reduction inputs, the precise FPH
Holder conclusion is supported. The unrestricted authoritative problem
remains outside its scope.
