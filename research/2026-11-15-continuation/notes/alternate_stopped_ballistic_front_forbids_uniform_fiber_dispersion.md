# A fixed velocity stop rules out uniform conditional fiber dispersion

Date: 2026-11-15 UTC. Author: /root/independent_route.
Abbreviation: **SFD**, version 1.
Status: genuine-law auxiliary counterexample; independent audit requested.
Scope: stopped occupation only. The present IRA first-source population
has a complete unstopped continuation, so this example does NOT refute
its possible conditional-dispersion estimate or the classical target.

## 1. One actual full-tail law and a fixed stopping convention

In dimension one fix 0<sigma<2, kappa>0 and R>0. Let L be the symmetric
stable Levy process with full density kappa |w|^(-1-sigma)dw. Take
X_0 uniform on a nonempty compact interval [x_-,x_+] and V_0 with a
fixed full Student density, independently of X_0 and L. Define the
conservative original process

    V_t=V_0+L_t,          X_t=X_0+integral_0^t V_u du.

It has a fixed original-even stable row (lambda=Lambda=kappa), no
continuous velocity martingale and zero symmetric-truncation drift.
Define the FIXED velocity exit

    tau=inf{t>=0: |V_t|>=R}.

An initial velocity outside (-R,R) has tau=0; its original product
birth has not been replaced by a truncated source. All calculations
use the true stopping event and its true velocity overshoot. In
particular no stable lower bound is applied to an absorbed path.

Let rho_t(dx)=E[1_(t<tau)delta_(X_t)(dx)] and
m_t(dx)=E[1_(t<tau)V_t delta_(X_t)(dx)]. The surviving occupation
has the exact killed continuity equation

    partial_t rho+partial_x m=-eta_exit,                 (SFD1)

away from the initial time, where eta_exit is the nonnegative measure
E[1_(tau>0)delta_(tau,X_tau)]. There is no velocity-moment requirement
in this identity because |V_t|<R before tau. The full true endpoint
position is used; a velocity exit jump does not move X.

## 2. A sharp ballistic front with actual positive mass

Every surviving path satisfies

    X_t<=F(t):=x_++Rt.                                  (SFD2)

At every fixed t>0 and every epsilon>0 there is nevertheless positive
surviving probability in (F(t)-epsilon,F(t)). To verify this from the
actual full-tail law, choose X_0 close to x_+ and V_0 in a nonempty
interval just below R. The original stable process has

    P(sup_{u<=t}|L_u|<a)>0                              (SFD3)

for every a>0. An elementary proof splits L at a small mark cutoff
delta. The small compensated part has quadratic mean C t delta^(2-sigma),
so its maximal fluctuation is less than a with positive probability
once delta is small enough. Independently, the finite Poisson part
of marks larger than delta has no jumps with probability
exp[-C t delta^(-sigma)]>0. Their intersection is an event of the
original law, not a replacement of its stable component. Choose a
and the initial intervals so that R-epsilon/(2t)<V_u<R throughout
and X_0>x_+-epsilon/2. This proves the claimed front mass.

The same observation holds at every time in a fixed old strip (a,b),
0<a<b. No limiting young-source age is used.

## 3. Uniform exact-fiber dispersion would propagate a slower front

Let g be any fixed positive weight with finite upper and positive lower
bounds on [-R,R], denoted g_+ and g_-. This includes the Gaussian and
Student endpoint grounds used in the research notes. Disintegrate the
actual g(V_t)-weighted surviving occupation by (t,X_t), obtaining
pi^g_(t,x) for the velocity fiber. Its spatial marginal is equivalent
to dt rho_t on the strip.

Fix 0<r<R and 0<eta<1. Suppose, contrary to the conclusion, that

    pi^g_(t,x)([R-r,R+r])<=1-eta                       (SFD4)

for almost every spatial fiber on (a,b). Since every surviving velocity
is below R, (SFD4) implies

    P(V_t<R-r | t,X_t=x, t<tau)>=eta g_-/g_+,
    m_t/rho_t <= c:=R-r eta g_-/g_+ < R.                (SFD5)

Here m_t/rho_t is the ordinary unweighted conditional mean, not the
weighted mean. The compact weight ratio explicitly pays that change.

Put ell(t)=F(a)+c(t-a). The killed continuity equation propagates the
support bound X_t<=ell(t) for surviving paths after a. This can be
proved directly, without a transport uniqueness theorem: apply the
absolutely continuous chain rule along each surviving path to
(X_t-ell(t))_+, and retain the exit loss. Its expectation gives

    E[1_(t<tau)(X_t-ell(t))_+]
      = integral_a^t integral_(x>ell(u)) [m_u-c rho_u](dx)du
          -E[1_(a<tau<=t)(X_tau-ell(tau))_+].           (SFD6)

The initial term is zero by SFD2. Both terms on the right are
nonpositive by SFD5 and the genuine exit sign. Thus the left side
vanishes. All integrands are bounded on the surviving compact range;
the positive-part formula may also be obtained by smooth convex
approximation. A choice of a with a genuine marginal trace suffices;
for this additive law deterministic exit atoms are absent.

But ell(t)=F(t)-(R-c)(t-a)<F(t) for every t>a, contradicting the
positive front mass proved in Section 2. Consequently SFD4 fails on
a set of positive weighted occupation measure for EVERY r,eta.

In particular, for each fixed r in (0,R),

    ess sup_(t,x) pi^g_(t,x)([R-r,R+r])=1              (SFD7)

on each such old strip. The FPI uniform slab-deficit premise therefore
cannot be inferred for arbitrary stopped populations from the full
original stable bounds and the actual martingale identities.

The same argument is local near the ballistic front. In SFD6 the only
active spatial region is ell(t)<x<=F(t). Thus it is enough to assume
SFD4 on an open spacetime box containing this wedge. By translating
the initial interval and shortening the observation strip, the entire
wedge can be placed inside any specified interior spatial box. This
is not merely a statement about spatial infinity.

Also ess inf Var_(pi^g)V=0 on such a box. Indeed SFD7 supplies fibers
with mass greater than 1-eta within distance r of R, and bounded
velocities give

    Var_(pi^g)V <= E_(pi^g)(V-R)^2 <= r^2+4R^2 eta.

Taking r and eta sufficiently small gives arbitrarily small positive
variance thresholds on sets of positive occupation measure. No
quantitative lower bound for those sets' masses is claimed.

## 4. Why this does not decide the current native population

The current continuation was checked at its exact sources, rather
than inferred from JBP1's phrase about native exit conventions:

- NLA v2, `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  blob `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`, NLA1 states that
  the first-source continuation is the full q_s law including every
  later jump. Its predictable birth gate includes an exit-causing
  source jump and imposes NO receiver cutoff or later-survival
  conditioning. NLA3 pays the post-gray and post-box errors and
  explicitly asserts NLA9 on the complete unstopped natural law.
- GSM v2, `../../2026-11-13-continuation/notes/gray_band_exit_and_all_mark_smooth_baseline.md`,
  blob `56bc611c05c4d75045a0b37a1f0ff2e354fced1a`, Section 3 continues
  the process globally after the proof stop and charges its bounded
  field error. Section 4.3 constructs the full interlaced original law.
- NGB v2, `../../2026-11-13-continuation/notes/natural_bellman_envelope_and_linear_recent_fidelity.md`,
  blob `2c07b3240b5265ba83bfe59e03f373e114d57ef8`, inherits those
  complete laws and paid exits.
- JBP v1, `../../2026-11-13-continuation/notes/joint_ballistic_polynomial_no_transport_reduction.md`,
  blob `8435117a14ed78899841d99957ccb64c3d01d5e1`, JBP1 uses that
  original continuation for the latent-birth population.

The complete relevant passages and GSM proof were read. Thus SFD
applies to a newly restricted stopped occupation, not to the current
complete first-source M merely because its estimates were originally
proved up to a stop. The distinction matters: unrestricted velocity
paths have no finite ballistic front, and SFD5--6 cannot be used to
contradict conservative native dispersion.

For the latter population, existing WVP already gives exact positive
weighted variance production and retains the cubic spatial regression
commutator; it does not control its limit or a determinant tail. The
useful next obligation is a quantitative BAD-FIBER mass estimate on
the complete actual population, possibly paid by its full native
energy. SFD rules out replacing that obligation by an unconditional
uniform pointwise assertion after a velocity stop.
