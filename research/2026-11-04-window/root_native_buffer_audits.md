# Audit of buffered adjoint estimates and native contact reductions

Date: 2026-11-04. Reviewer: /root. These are independent parent
reconstructions of the written candidates, not formal verification.
Verdict: **NO_GAP_FOUND within the three explicitly stated auxiliary
scopes.** None supplies a complete estimate for the target problem.

## 1. BAM: critical adjoint regularity does not by itself pay the product

Candidate: `core_buffered_adjoint_maximal_regularities.md`, frozen Git blob
`c6bb9281fb7ccea6b5067a1594f88d976438def1`.

The finite-coarse gain and loss operators have bounded incoming and
outgoing mass. Their L1, Linfinity and L2 bounds therefore use only the
fixed coarse rate. In each Duhamel simplex, selecting its longest additive
interval gives the claimed density bound from a singular initial law;
the polynomial factor in the number of intervals is absorbed by an
exponential. This is a positive-time bound, not a bound at the initial
fibre.

Along a Fourier characteristic, write a(t)=c|eta-t xi|^sigma. The integral
of a on a segment controls both the terminal a(t) times the segment
length and |xi|^sigma times its length to the power 1+sigma. For the
velocity maximal-regularity kernel a(t)exp(-integral_s^t a), the column
integral is at most one by differentiation in t; the terminal lower
bound controls the row integral. The spatial multiplier has an integrable
majorant b exp(-c[b(t-s)]^(1+sigma)). Schur and Plancherel prove all three
orders stated in BAM9 after the actual time cutoff. No coefficient
derivative or extra regularity of the coarse feedback enters.

The same estimates prove strong convergence at the critical order only
when the cutoff forcing converges strongly in L2. At fixed alpha the
CSL path-law convergence, bounded densities, dominated coefficient
convergence and the finite-mark Schur bound verify this premise.
They do not verify it as alpha tends to zero. The three frequency ranges
in BAM11 give respectively the denominators 2-alpha, sigma-alpha and
alpha. Its initial-strip estimate is small at fixed alpha only.

For the torus calibration, the actual selector and density have period
2pi/N. The stable spectral gap on the mean-zero subspace gives the
O(N^-sigma) density convergence. The forward identity then turns the
critical core pairing into minus the coarse work. Its uniform-density
mean is the positive integral of d tanh(d/eta). Restricting the two
independent phase ranges gives a positive lower bound independent of N.
Strong density convergence consequently does not pass this critical
product. At a velocity maximum, however, EVERY native row produces a
negative generator of order N^sigma. The calibration cannot have a small
native source and is not a counterexample to the target.

## 2. NED: actual native maxima pay a velocity receiving deficit

Candidate: `core_native_extremal_receiver_damping.md`, frozen Git blob
`5bcb69b2ed326f6bc21c831ec5c039bf549c037c` (strengthened active-set
supremum version; the earlier infimum version was also read).

The confinement Psi=(1+|x-tv|^2+|v|^2)^(beta/2) is annihilated by
transport. Its bounded Hessian and global beta-Holder modulus bound
every original stable generator uniformly when beta<min(1,sigma).
It dominates the native polynomial growth and puts each active maximum
in a compact set. At a time where the maximum envelope is differentiable,
all active classical points have the same time derivative and zero
spatial gradient. Their paired second differences are nonpositive.
The lower ellipticity bound therefore gives NED4 with the displayed
sign and without a missing factor of two. Restriction to a velocity
ball yields h^-sigma times its mean receiving deficit. Since every active
point has the same envelope derivative at almost every time, taking the
SUPREMUM over active points is legitimate. Compactness and continuity of
the finite-ball receiving functional give the required measurable maximum.

The essential-source interface is also valid. At nearby equation points,
the finite-radius Pucci upper expression is continuous, while the entire
far receiving contribution is bounded above by the global maximum gap
times the finite tail intensity. That gap vanishes at contact. This
justifies NED9 without evaluating a measurable row or an essential source
bound at a prescribed null-set point, and without assuming continuity of
the Borel exterior values. For native approximations, fix epsilon and
the receiving radius before taking n large.

The anchors give the lower bound for the initial maximum, and the
near-sharp compact range gives its terminal upper bound. Thus its increase
is at most O(epsilon)+O_epsilon(alpha)+o_n(1). Integration gives NED12
in exactly its sequential order. The exponential damping in NED13 is
the integrated scalar differential inequality when a uniform receiving
deficit relative to the maximum is an additional premise.

This proves a restriction at extremal velocity fibres. It does not place
positive occupation mass near them, and it does not prove that YCD's
variance away from these fibres vanishes. Those limitations are essential.

## 3. NPL: positivity and logarithmic source control are paid globally

Candidate: `challenge_native_positive_log_reduction.md`, frozen Git blob
`8f745ef1accf947ec3e7c52abe9cce6754af8230`.

The bound alpha log(2+|z|)(2+|z|)^alpha <= C_beta alpha Phi(z)
is uniform for alpha<=beta/2. Transport and every original row applied
to Phi are bounded by C Phi. At fixed alpha the native diagonal may
legitimately be slowed until the local approximation and source errors
are at most alpha. Outside the growing approximation ball, beta>alpha
lets the same fixed barrier coefficient dominate the original global
polynomial envelope. Thus both complementary deficits are positive on
all actual receiving velocities, not only on a source compact.

Their absolute source is bounded by C alpha Phi and their value is at
least alpha Phi. Multiplication by one fixed time exponential gives
genuine backward supersolutions for the same original row. For F=-log w,
the identity (T+L)w<=0 yields exactly NPL8. For sigma>=1 its paired-even
interpretation, explicitly retained in the candidate, is necessary;
no separate absolutely convergent first-difference integral is assumed.

The high-contact bound follows directly from the two lower barriers:
a score at least 2log(1/alpha)-D and a penalty bounded below imply
Phi(z0)Phi(z1)<=exp(D+2C0H+K). Both points are therefore in one compact
independent of alpha and n at FIXED penalty debit. Local native
continuity then gives attainment. The bound is not uniform as D grows.

For the radial velocity penalty, differentiation of e=Y/|Y| gives
D e=(I-e tensor e)/|Y|. The two centre terms combine into
-(2Ba/|Y|)|w_perp|^2, confirming the cancellation of the linear relocation
term. Multiplication by |Y| gives NPL13 and simultaneously weakens the
velocity coercivity at the meeting face. Neither identity closes the
contact argument; no spatial communication conclusion has been certified.

## Research consequence

The native source and fixed future buffer eliminate the stationary
velocity-wave calibration that defeats density-only compactness. The
unresolved case can still concentrate its high and low values in thin
spatial regions with nearly constant velocity fibres. A transport/contact
argument or a signed actual-law payment is still required.
