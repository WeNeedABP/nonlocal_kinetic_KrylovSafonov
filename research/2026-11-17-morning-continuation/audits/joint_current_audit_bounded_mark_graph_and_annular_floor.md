# Independent audit of the bounded-mark graph reduction

Date: 2026-11-17 UTC. Auditor: `/root/joint_current`.
Target: BJM27 version 1,
`../notes/audit_pressure_drift_free_bounded_mark_graph_and_annular_floor.md`,
frozen blob `ef7387f8e54ccb1b71fe94b36a4abe59a202f754`.

**Finding: NO_GAP_FOUND within the stated auxiliary scope.**

I read the complete target and reconstructed its changes of actual
law, all-marks drift convention, annular last-mark argument, and
Gaussian pressure estimates. The GOL posterior comparison used
as an input was itself read and proved in full in this window.
No no-segregation theorem or prelimit error transfer is established.

## 1. The two changes of law preserve the right zero event

The GLG reciprocal applies to the ACTUAL predictable natural row,
with its retained history and physical time S+r. It gives an
equivalent original-even-row law, and the initial eta-to-r tilt
has conditional mean one separately on every independent original
birth record. Consequently the source-record marginal and original
relative color masses do not change. The fixed Borel spatial graph
is a path/time zero-event statement, so equivalence preserves it.
This use does not require a bounded reciprocal density.

For the original law, the |w|>1 channel has a uniformly bounded
predictable rate. Its density exp(int lambda_>)1_(N_>=0) is the
nonnegative stochastic exponential of the compensated count with
jump coefficient -1. It is bounded on the finite horizon, hence a
true martingale, including conditionally on the initial records.
It removes precisely those finite-rate marks. The density has no
cross jump with the disjoint retained small-mark measure, whose
compensator is therefore unchanged. Original large-mark overshoots
are excluded only through this declared change of law.

At radius-one truncation the old original canonical drift is zero,
and the removed large marks were uncompensated. The retained
generator is exactly BJM4. Its entire velocity increment is now
a square-integrable compensated martingale. There is no issue
with a divergent large-jump first moment when sigma<=1, because
that full original first moment is never assigned a value.

Absolute continuity, rather than equivalence, is sufficient for
the second graph-preserving step. This proves the stated logical
reduction only AFTER an exact graph has already been obtained.

## 2. Uniform martingale tails and the true increment channel

Integration of ww^T over the retained unit ball gives the two
deterministic bracket bounds in BJM5. The independent centered
Gaussian initial receiver and the martingale property give BJM6
on each original record fiber. The exponential test in BJM7 is
legitimate: its jump cumulant is bounded by the finite constant
Lambda int_(|w|<=1)(cosh(z e.w)-1)nu(dw). The compensated
exponential supermartingale, a maximal inequality, and finitely
many coordinate directions give the displayed exponential-linear
maximal moments. No quadratic-exponential maximal tail follows
from this argument, and none is claimed.

The constant channel (lambda/2)1_E nu is a genuine positive part
of the retained row. Its normalized mark law is centered and has
positive definite covariance. Removing it leaves an even row,
zero full drift, and the same structural upper bracket bound.
Predictable thinning marks an actual INCREMENT, not a fresh
absolute velocity. The last-mark decomposition retains the
incoming velocity, all prior history, and the immutable I and S.
Its no-further-flag factor is exp[-a_0(t-s)].

## 3. Incoming Gaussian mass and the annular covariance floor

BJM7 and independent Gaussian observation noise imply int rho M
is uniformly finite without any spatial moment. Fixing i,y, the
conditional event V_*+|Z|<=C ell_i has probability at least 3/4
for a sufficiently large fixed C. With delta=c epsilon/ell_i^2,
the exact Gaussian likelihood ratio BJM13 is bounded below on
that event, since its leading exponent costs
(delta/epsilon)V_*|Z|<=C delta ell_i^2/epsilon.
The quadratic displacement term is also bounded. The event
implies the stated incoming velocity and spatial-noise gates.

Thus BJM14 is a lower bound on the ORDINARY incoming phase
marginal. Its proof may inspect a terminal posterior event, but
that event is not inserted into the subsequent changed or
post-mark law. The gate actually used in the last-mark formula
depends only on the incoming X_s,V_(s-), the fixed output y, and
the deterministic value ell_i(y). This resolves the chronology
issue. At deterministic s the two velocity versions agree; the
pre-jump version is appropriate for predictable compensation.

After the annular mark, start from v+w_0 and stop the residual
martingale at first distance greater than 2 from v. Its initial
distance is less than 1/2. Uniform bracket bounds give an O(t-s)
stopped maximal increment square and exit probability. The exit
overshoot is included in the stopped estimate; bounded retained
jumps make it harmless. The initial quadratic form is exactly

    (A+b.v)^2+b^T Cov(kappa)b.

The inequality |a+d|^2>=(1/2)|a|^2-|d|^2, plus the uniform
exit-probability estimate applied to the initial quadratic, loses
at most C(t-s)[(A+b.v)^2+|b|^2]. Decreasing the structural
post-mark time proves BJM15 uniformly in v and every history.

On the incoming gate, the retained endpoint displacement is at
most delta(C ell_i+2); its Gaussian likelihood is a structural
multiple of the incoming one. Applying that lower weight to the
nonnegative quadratic loss and integrating the true last-mark
formula over length delta proves BJM16. Minimization over A
gives exactly the covariance lower bound BJM11. The note
correctly refrains from claiming GOL's stronger mean-dependent
floor: an additive increment cannot supply that conclusion.

## 4. Exact affine work and the logarithmic pressure costs

Choose a posterior color of mass at least one half only in the
proof of the within-color floor. Since M_i<=2M, this gives BJM18
without revealing that color to the observation or the regression.
The binary affine identities retain the full velocity feature.

At fixed observation and for the collision part alone, rho and
the posterior bit probability do not change. Zero velocity drift
gives mu'=0 and c'=0 for c=Cov(I,V|Y), while Sigma'=E_y Gamma.
Differentiating R_y=r-c^T Sigma^-1 c therefore gives

    partial_t R_y|collision=b^T E_y Gamma b.

This proves BJM19 with the exact sign and full bracket. Integrability
is supplied by BJM18 and the exponential-output logarithmic bound.
There is no unbounded affine force left on THIS actual auxiliary
law; none has been removed from the old natural law by notation.

For the pressure, conditional exponential-linear moments cost
[1+log M]^q. The conditional affine Bessel estimate on the binary
residual costs R_y[1+log(M/R_y)]^2. Its proof keeps the opposite
color weights in the two conditional second moments, so no bare
inverse small-color probability appears. The slope contribution
costs |b|^2[1+log M]^4, and the floor turns this into
C epsilon^-1 R_y[1+log(2M)]^6. Weighted tail integration with
int rho M<=C_H proves BJM21. The conditional fourth-residual
bound has R_y^2[log(2M)]^8; using R_y^2<=R_y/4 before integration
gives BJM22, with no unjustified global R^2 factor.

## 5. Remaining mathematical obligation

The proof yields a valid actual graph problem with bounded jumps,
uniform velocity bracket, original Gaussian product birth, and
exactly dissipative affine collisions. Its fresh annular mark
provides the stated Gaussian-output covariance floor despite the
absence of a fresh absolute-velocity reset.

The note does not identify a general Borel graph under a ballistic
or Brownian weak limit. It also does not turn shrinking Gaussian
observation noise into a favorable dissipation: that additional
noise derivative and its sign must be retained. The R log^6
pressure estimate alone is not an Osgood closure. A no-segregation
or complete signed observation theorem for this actual class
remains the next obligation.
