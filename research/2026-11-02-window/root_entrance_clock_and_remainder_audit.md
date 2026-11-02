# Audit: source entrance ages, projected clocks, and the remaining jump scale

Date: 2026-11-02. Author: /root. Status: NO_GAP_FOUND in the exact
auxiliary and conditional statements below. No unrestricted target
resolution is claimed.

## Frozen proofs independently reconstructed

- PCA `direct_pressure_clock_age_source_approximation.md`,
  `80508bd2bfe57a4a20364aa4d33358990e4c7e1e`.
- EAM `rank_source_entrance_age_measure.md`,
  `b1fbbd7021b55cc67ea98fdc114e6d362a8b6d3b`.
- EJC `direct_entrance_atom_clock_jump_bound.md`,
  `a838903debd75c052ef82b83d3cb9f8025403666`.
- JRS `current_source_jump_remainder_scale.md`,
  `669d0ae0eef7a3a29a5dceaee6cb05fdf376073b`.
- OEP `current_source_overlap_entropy_defect_payment.md`,
  `a79dfe31d5cd5e5d8321efcf2b6f64c7faad35e5`.

The relevant RBE, SRG, RTP, RCT, ASP and SCF arguments were already
reconstructed in the root audits. The complete five notes above were
read; the checks here focus on their new limits and the places where
the atomic source differs from a continuous clock.

## ECA1. Clock-age layers and their state projections

USP's positive source-probability clock response implies immediate
positive A-increment source almost surely. The zero-increment events
increase as the age decreases; their probabilities tending to zero
therefore makes each such event null. Rational ages and monotonicity
give the stated all-age conclusion. This does not require a pathwise
rate of increase.

For each source, the A-age layer integrates to
`min((A_t-A_tau)/ell,1)`. Its mass is at most one and converges to a
unit POSTsource atom as ell decreases. Thus D_ell<=N_I, with pathwise
weak clock convergence to the true count and L2 convergence at every
deterministic time. Right continuity of phase identifies poststates.

Projecting the layer density against the characteristic measure of A
produces C_ell. Capping that density first makes the future-tail test
an L2 intrinsic test. SCF legitimately replaces its integral against
the projected clock by its integral against the history clock: the
history multiplier is past measurable, and only the future is
conditioned through the common state kernel. The continuous square
identity then gives `E C_ell(T)^2<=4 E N_I(T)^2`. The same argument on
a deterministic subinterval gives PCA9. Neither estimate bounds the
densities uniformly against A.

## ECA2. Weak compactness preserves an intrinsic cadlag clock

Take weak L2 limits at countably many rational times and at T, and
also in L2(dt dP). Positivity and monotonicity are weakly closed.
PCA10 gives asymptotic L2 control of deterministic increments and
therefore a right-continuous increasing extension, agreeing with
the rational limits and having no fixed-time atoms. Rational
bracketing identifies the time-space weak limit and extends the
convergence to every deterministic time. Initial and terminal faces
are paid by the source buffer and that same increment estimate.

At fixed rational intervals, phase-segment measurable L2 variables
form a closed subspace, so intrinsic increments survive weak limits.
Using one simultaneous countable full-probability set, right rational
approximation makes every future tail a Borel function of the future
phase segment. This is sufficient at the later inverse-clock stopping
times; it is not an unproved universal additive-functional perfection.

The phase characteristic cannot be passed by directly testing the
jumping path Z against weak clock convergence. PCA correctly uses
the continuous future average F_delta instead. Its derivative is
bounded; integration by parts passes the C_ell side through weak L2,
while the actual source layers pass the D_ell side pathwise. Sending
delta to zero then recovers the right phase value at every time.
Thus `nu_C=beta_src` is proved with the postjump convention.

Cadlag inverse-clock levels are genuine stopping times sampled at
poststates, including intervals of levels swallowed by jumps. EOS
therefore supplies the common future kernel of C and N. For H=C-N,
the finite-variation identity uses the FUTURE tail H_r-H_t and gives
`E H_r^2=E sum(Delta H)^2`. The jump-square term has the correct
positive sign and must remain. Uniform L2 compactness does not imply
continuity of C. The independently marked phase count sum p is a
valid discontinuous representative of the same characteristic measure.

## ECA3. The entrance kernel is coherent across all ages

One ordinary conditional past-age kernel supplies every Laplace
transform h a_h. At actual source right germs, simultaneous positive
rational rates and the bound by one fixed-rate transform give compact
weak precompactness of finite age measures on [0,T]. All subsequential
limits have the same Laplace transform; uniqueness forces the entire
entrance limit. Its support is [0,tau], and its countable transform
coordinates give a Borel kernel. The fixed-rate reverse supremum and
finite source-count moments pay its integrated total mass.

This proves `h g_h^src -> m0=kappa_src({0})` pointwise and in source
L1. The ordinary incoming kernel has no zero-age atom, so h a_h tends
to zero on the incoming source measure too. These conclusions use a
single coherent family, not separately chosen versions at each h.

On a proved continuous-clock phase overlap, RCT and the common future
germ identify the entrance kernel with that clock's conditional actual
past-age kernel. A continuous clock charges no source-time atoms, so
the zero-age atom vanishes there. EAM correctly retains the phase
overlap premise. Its additional FDC/WCP observation is consistent
with the earlier support theorem: pressure gives no mass to the
finite upper spatial-density base set, while a genuine source keeps
its birth base. Positive-q source sectors are therefore singular to
that particular pressure measure if they have positive mass.

The two scaled Bregman limits follow by direct substitution of
h a_h->0 and h g_h->m0. On m0>0, the shifted divergence tends to
`-log(m0)-1+m0`; on m0=0 it tends to infinity. The latter has no
specified logarithmic rate. Normalized temporal H^r convergence for
r<1/2 does not control an atomic trace, as the displayed spike
calibration correctly illustrates.

## ECA4. The entrance atom is paid by simultaneous clock jumps

For fixed h, RCT first replaces the tag under C_ell by its temporal
trace. SCF then transfers the FUTURE functional trace, including its
current phase test, to D_ell. Fixed-h supremum moments and terminal
clock L2 bounds pay truncation. The shrinking true post-source layers
give EJC3. This order is essential: h is not sent to zero here.

Mazur tail convex combinations can be chosen in the countable
coordinate/time Hilbert space, followed by a subsequence with almost
sure rational and terminal convergence. Monotonicity and the absence
of deterministic atoms give pathwise weak Stieltjes convergence. For
the cadlag function `h T_h phi(t,Z_t)`, the correct upper-semicontinuous
envelope is its maximum of left and right values. Portmanteau applies
to that envelope. Strong terminal L2 convergence makes the dominating
products `N_T Chat_n(T)` uniformly integrable, so expectation passes
through the upper bound.

Only after this fixed-h step is h sent to zero. The envelope tends
to phi(postphase) at a true source, and to zero everywhere else,
including non-source physical jumps. Thus the entrance-atom measure
is bounded by the simultaneous true-source jump mass of C.

C is full-phase measurable and independent of the current category
coins conditional on that phase path. At every actual annular jump
the incoming graph relation holds outside one expected-count null
set, so its true thinning probability is a postphase function. Hence

`0<=m0<=p_src theta_ann<=p_src<=1`.

Cauchy--Schwarz on the actual annular jump measure gives the stated
quantitative lower cost in the quadratic jump mass of C. This still
permits the annular scalar optimizer m0=p_src; no vanishing follows.

## ECA5. Source-event dissipation has only the linear age scale

The entrance total mass Q has every fixed finite source-Palm moment:
bound it by one fixed-rate reverse supremum and use Holder with the
finite count. Incoming conditional tag moments of order p grow at
most like h^(1-p), by actual Poisson insertion and conditional Jensen.
For `D_psi(a||g)`, the only potentially delicate term is h(1+a)log(1+g).
Using `log(1+g)<=log(1+1/h)+log(1+Q)` and Holder pays it by a quantity
tending to zero. Thus `h D_psi(a||g)->m0` in source L1.

The divergence with first argument a+c is different and may diverge
after multiplication by h. Confusing these two divergences would
incorrectly assign logarithmic dissipation to the bare source jump.

Whole-graph carrier escape, applied to a Lusin exhaustion of the ONE
old base measure, gives a_h->0 in that measure. Bounded first moments
make log(1+a_h) uniformly integrable, hence its integral tends to zero.
This checks the asymptotic current identity in JRS7, with canonical
entropy faces retained. Every fixed finite physical jump band has
the same finite scaled remainder limit. No uniform estimate over
bands approaching zero is proved.

## ECA6. Conditional overlap payment and the remaining scale

If an actual fixed source submeasure satisfies beta<=L nu_A and its
whole-source clock moment is O(h^(eta-1)), then common-germ tracing
gives the same bound for its integrated receiving g_h. Joint convexity
of the shifted relative entropy yields the lower defect
`M eta h^(-1)log(1/h)-O(1/h)`. The remaining source contribution is
at most `M(1-eta)h^(-1)log(1/h)+O(1/h)`. The constants and source
complement remain explicit. This is a conditional partial payment;
eta<1 and the actual overlap limitation prevent a full closure.

The most specific unpaid estimate is now a lower bound on dissipation
from shrinking physical jump scales, continuous reverse martingale
dissipation, or other reverse information changes, sufficient to
balance the receiving source logarithm. Neither weak clock compactness,
the entrance-atom upper bound, nor a finite collection of annuli supplies
that estimate. The exact original Holder problem remains unresolved.
