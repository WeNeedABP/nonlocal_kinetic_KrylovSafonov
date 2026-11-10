# Constant reset, the normal moment matrix, and the precise occupation gate

Date: 2026-11-10 UTC. Author: `/root/repository_recovery`.
Abbreviation: RMG.
Status: **auxiliary moment application and exact renewal identities; the
source-to-occupation domination needed for communication remains open**.

This follows root's proposed unweighted moment-current test after FGT.
It does not apply the new Carnot-group theorem to the kinetic operator.

## 1. Sources checked and the inherited gate

The following repository sources were read in full:

- FGT, `fast_student_ground_state_native_transfer_and_jump_moments.md`,
  frozen bytes at this read: `fae39520f1f63fe17a4e092914784ccfa9e8b9be`.
  Its actual-law moment and drift conclusions are inputs here; its
  independent audit is separate.
- SNC, `../../2026-10-30-window/cutoff_source_equivalence_normal_current_countermodel.md`,
  blob `863d8fbc9ef67d17ea20fec401d84488979db066`.
- CDO, `../../2026-10-28-continuation/source_curve_diffuse_occupation_entropy.md`,
  blob `439209e294ce370fee26fb223ebd950653583ec0`, and its second audit,
  blob `86886a74512ed51be2f522644df38698c544f238`.
- TNC, `../../2026-11-02-window/rank_threshold_integrated_normal_current.md`,
  blob `a6df6797bf4dc522d7da34c4478637094c281c0f`.

The relevant primary theorem was checked in De Philippis--Rindler,
*On the structure of A-free measures and applications*, arXiv:1601.06543v2,
Corollary 1.13, its proof, and Remark 1.3:
https://arxiv.org/pdf/1601.06543 . A matrix-valued measure in n dimensions
whose row divergence is a measure has singular polar of rank at most n-1.
The associated Corollary 1.12 requires one common measure to be absolutely
continuous with respect to EACH of n independent normal-current masses.
Separate domination in the other direction does not meet that premise.

Serre's arXiv:1803.02641v3, Theorem 2.2 and the following measure-valued
remark were also inspected:
https://arxiv.org/pdf/1803.02641 . The determinant-density gain is compatible
with the rank restriction. It does not give a lower bound for the
conditional velocity covariance.

## 2. FGT makes the unweighted spacetime matrix a normal matrix

Suppress the observed birth parameter; all statements may instead be
applied on its fibers when the corresponding estimates hold there.
Let mu_t be the actual finite phase law of the fast Student transform,
and write

    M(dt,dx,dv)=dt mu_t(dx,dv),       m=pi_(t,x) M.

FGT gives finite integrated second velocity moment and a velocity
semimartingale decomposition whose FULL drift B(t,x,v) is integrable
on M. This full drift includes the compensation of large jumps.
It must not be replaced by only the bounded small-mark drift.

Put e(v)=(1,v) in R^(d+1), and define

    T(dt,dx)=int e(v) tensor e(v) M(dt,dx,dv).         (RMG1)

Testing the actual dynamics against 1 and v_j, with compact spacetime
tests and the paid moment localizations, gives

    Div_(t,x) T = (0, b),
    b(dt,dx)=int B(t,x,v) M(dt,dx,dv).                (RMG2)

All entries of T and b are locally finite measures. A smooth compact
cutoff has divergence chi(0,b)+T grad chi, again a finite measure.
The matrix T is positive semidefinite as a matrix-valued measure.

Disintegrate M=m(dz) rho_z(dv), z=(t,x). Since T_00=m and
Tr T=(1+int|v|^2 rho_z)m, the total variation of T and m are mutually
absolutely continuous. Apply the primary matrix theorem to a compact
localization. At m-singular-almost every z relative to spacetime Lebesgue,

    rank int e(v) tensor e(v) rho_z(dv) <= d.         (RMG3)

There is therefore a nonzero pair (a,beta) with

    int |a+beta.v|^2 rho_z(dv)=0.                    (RMG4)

The vector beta cannot vanish, because rho_z has mass one. Thus the
conditional velocity distribution is supported on an affine hyperplane
at almost every point of the singular spatial occupation. Equivalently,
its conditional covariance matrix is singular. In d=1 it is a point mass.

This is a legitimate consequence for the ACTUAL FGT law. It does not say
that all occupation is monokinetic, that the singular carrier is a smooth
graph, or that its velocity hyperplane has a usable trace at jump times.

## 3. The reset birth matrix is positive definite, but is not yet normal

The genuine constant reset has rate a>0 and receiver r_h with mean zero
and positive definite covariance. Its phase source is exactly

    a m(dz) r_h(v)dv.

Its moment matrix is a H_h m, where

    H_h=int e(v) tensor e(v) r_h(v)dv >0.             (RMG5)

If Div(H_h m) were a locally finite measure, the same matrix theorem
would immediately give m absolutely continuous. That is a concrete
sufficient interface. FGT does not prove it. The source is a
zeroth-order term in the phase equation; it is not itself an occupation
current. Differentiating its moment equation would introduce derivatives
of the receiving source or second derivatives of higher moments. Those
are not bounded measures merely from FGT's finite moment estimates.

The finite source appears only on the right side of the normal-current
constraint RMG2. The principal wave cone of that constraint consequently
retains the rank-deficient matrices. Positive definiteness of the separate
source matrix is not a pointwise lower bound for T/m.

## 4. Exact last-reset renewal, with every residual jump retained

Let P be the actual common transformed continuation. Its generator
contains a(R-Id), with R f(x,v)=int r_h(y)f(x,y)dy.
Let P^res be the conservative residual family obtained by removing this
marked channel. Equivalently, its no-reset sub-Markov family is

    P^0_(s,t)=exp[-a(t-s)] P^res_(s,t).

This identity uses the constant hazard. It does not identify P^res with
free transport. For a time-inhomogeneous generator, every kernel retains
its two physical times. The exact last-reset decomposition is

    mu_t=mu_0 P^0_(0,t)
                +a int_0^t (m_s tensor r_h) P^0_(s,t) ds. (RMG6)

It follows either by the last marked-event expansion or by the Duhamel
formula for the genuine finite gain aR. Both terms are positive. Thus
the born potential is dominated by the actual occupation. RMG6 alone
does NOT provide the reverse domination for each directional receiver
subchannel, or a common positive occupation component for two colors.

For a fixed h and t>=h, let C_h(t) be the sublaw of endpoints whose
path had at least one reset in (t-h,t]. Then

    C_h(t)<=mu_t,
    ||mu_t-C_h(t)||_TV=exp(-a h) mu_0(1).             (RMG7)

This identity is uniform over the rough residual row. For a receiver
cone of probability p_C under r_h, the analogous event that at least one
cone reset occurred has defect exp(-a p_C h) mu_0(1). Such a cone birth
does not force the endpoint velocity, or the whole intervening path,
to remain in that cone: later resets and all residual jumps are retained.

Consequently acceleration can make RMG7's defect small, but the resulting
curve family has no fixed directional cone. If one instead uses short
postbirth intervals on which velocity is retained in a cone, their spatial
occupation is a SUBMEASURE of m. Its density need not be positive at
m-almost every point, which is the direction of domination required by
Corollary 1.12. Restricting the actual velocity to disjoint cones makes
this missing premise exactly an ordinary conditional velocity-spread
statement, rather than a statement about the velocity distribution at
the birth instant.

## 5. An age-average approaches the source weakly, with an inverse-age boundary

The actual descendants of the source a m_s tensor r_h, with probability
age weight h^(-1)exp(-(t-s)/h), have a normalized seeded population

    N_h(t)=exp(-t/h)mu_0 P_(0,t)
          +int_0^t h^(-1)exp(-(t-s)/h)
                         (m_s tensor r_h)P_(s,t)ds.  (RMG8)

The seed and the normalized source ensure the same total and color
masses as the original law. All descendants use P, not P^res or a
free-flight replacement. Distributionally,

    (partial_t-A^*)N_h=h^(-1)(m_t tensor r_h-N_h).    (RMG9)

At fixed law, testing against bounded continuous spacetime/velocity
functions and using right continuity gives N_h(dt,dz,dv) converging
weakly to m(dt,dz)r_h(v)dv as h decreases to zero. If unbounded moment
tests are used, their uniform integrability must separately be paid.

Even when every finite-h moment matrix of N_h is normal, RMG9 has birth
and death terms of total variation O(h^(-1)). That estimate is not
uniform at the source limit. The weak limit's matrix can therefore be
positive definite without contradicting RMG3 for an approximating
singular occupation. A uniform normal-current bound, strong convergence
of these measures, or a source trace would be a new result, not a
consequence of the weak age limit.

This is the exact inverse-age boundary at which a proposed source-to-
occupation identification must be checked. It is not removed by replacing
a decaying incoming source weight by a constant reset rate.

## 6. The archived countermodel already contains the constant-rate premise

SNC constructs X'=V with a bounded deterministic acceleration and a
constant Poisson Gaussian reset. Its born population starts from zero,
has a full-velocity positive source whose spatial base is equivalent to
the born occupation, and has finite normal moment divergences. It
nevertheless spends positive time on a singular spatial line even AFTER
one or more resets. Nonzero receiving velocities leave that line and
the bounded acceleration returns them to it. Thus finite resetting,
source-base equivalence, and the normal matrix conclusions can all hold
while source directions fail to become occupation directions on that base.

The example also tests a proposed FINITE reset-count dimension induction.
For every fixed n and t>0, require n reset times in n separated small
windows before t/2, no other resets, and each receiving velocity small
enough that its return duration (1+sqrt(2))|v| is less than the gap to
the next window. All these events have positive probability. The process
has returned to (0,0) after every reset and is still there at t. Thus its
component with exactly n resets has a singular spatial atom. This is a
concrete failure of finite-count purification in the stated auxiliary
class; it is not a claim about the full stable native law.

The example is outside the native class: its deterministic acceleration
is nonzero and its noise has finite activity. It is not a counterexample
to FGT or to the original Holder target. It does show that the exact
properties used in RMG1--9 do not by themselves repair the earlier
normal-current/source gate. The full stable lower channel and the
original zero symmetric-truncation drift must enter a further step.

CDO's full stable dynamics additionally exclude occupation on every
sigma-finite H1 spacetime set. That theorem and its audit explicitly
retain the gap between curve diffuseness and spacetime absolute
continuity. Rank-deficient normal-current measures need not be carried
by sigma-finite H1 sets, so CDO cannot simply be combined with RMG3
to eliminate the singular part.

## 7. What would complete this particular route

One sufficient new interface is a nonzero common measure dominated in
the required direction by d+1 independent actual directional current
masses. Another is a native proof that the singular occupation's
conditional velocity distribution cannot lie in an affine hyperplane,
with the required jump/source trace on that arbitrary Borel carrier.
Uniform normality of the full-rank source moment matrix in RMG5 would
also suffice. None is proved by the constant-clock renewal identities.

For an accelerated reset or diffusion limit, weak convergence of spatial
occupations is likewise insufficient to transfer an alpha-dependent
Borel decoder. A positive result must provide strong occupation control
or a direct same-law information inequality. This note isolates those
obligations and preserves the actual source chronology; it does not
claim the target is resolved or refuted.
