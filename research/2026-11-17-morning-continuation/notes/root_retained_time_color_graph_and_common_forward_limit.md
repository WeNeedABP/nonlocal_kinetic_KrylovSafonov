# A retained-time spatial color graph survives native weak-law extraction

Date: 2026-11-17 UTC. Author: /root.
Identifier: **CWG27**, version 2.
Status: complete auxiliary compactness and forward-flux reduction;
independent audit requested. The exact kinetic Holder target is unresolved.

PFF's complete logarithmic-width budget contains more information than a
small fine risk at one moving width. On a genuine ordinary cohort, fixed
positive observation kernels have uniformly continuous time-dependent
color densities. This permits the complete budget to survive weak-law
extraction. The limiting color is then a measurable function of current
position and physical time. The same graph also permits recovery of ONE
common increment-even forward row from separate limiting color fluxes.

Neither conclusion gives spatial occupation density, a Markov uniqueness
theorem, or communication. The last section states precisely what remains.

## 1. Exact ordinary-cohort hypotheses

Fix a finite interval J=[t_0,t_1], ambient dimension D, an orthogonal
projection P:R^D->R^m, and 0<sigma<2. For each n let
(X_t^n,V_t^n,I^n) be one complete conservative ordinary natural cohort on J.
The bit I^n in {0,1} is immutable, X^n is absolutely continuous, and

    X_t^n-X_s^n=int_s^t V_r^n dr.                    (CWG1)

All original births in this selected cohort have occurred before t_0.
A finite original birth window may be mixed using its actual fixed
birth measure. This mixture is declared explicitly; no new birth
position or time is revealed in the observation below. The original
births, labels and past histories still determine the physical law.

Normalize the total cohort mass once to one. Write mu_(i,n)(t) for its
two colored full phase submeasures, with masses pi_(i,n). If both limiting
colors are to have positive mass, assume additionally pi_(i,n)>=pi_*>0
for i=0,1. The abstract graph/forward theorem itself also permits a zero
color. Assume

    sup_(n,t in J) E[|V_t^n|] < infinity,             (CWG2)
    {Law(X_t^n,V_t^n): n>=1,t in J} uniformly tight.

For the forward-row part below, assume each color obeys the actual
ordinary forward equation with the SAME full natural generator

    L^g_(q_n) phi(X,V)
      =PV int [phi(X,V+w)-phi(X,V)]
                   q_n(t,X,V,w) g(V+w)/g(V) nu_D(dw),

    g(v)=c<V>^(-D-sigma), nu_D(dw)=|w|^(-D-sigma)dw,
    lambda<=q_n<=Lambda, q_n(t,X,V,w)=q_n(t,X,V,-w).  (CWG3)

The PV is the paired increment convention. The canonical natural drift
is included; Q_n=q_n g(V+w)/g(V) itself is NOT asserted even.

Observe only

    Y_epsilon=PX_t^n+epsilon Z_m,

with one fixed normalized Student profile of exponent b>m. Its positive
kernel is k_epsilon. Let B_n(t,epsilon) be the integrated raw-position
Brier risk for I^n, with no velocity feature:

    f_(i,n)(t,y;epsilon)=E[1_(I^n=i) k_epsilon(y-PX_t^n)],
    B_n(t,epsilon)=int f_(0,n)f_(1,n)/(f_(0,n)+f_(1,n))dy.  (CWG4)

Assume the COMPLETE PFF-type budget, with constants independent of n,

    int_(z_0)^(M_n) int_J B_n(t,exp(-z))dt dz <=C,
    M_n ->infinity.                                 (CWG5)

This is the all-width budget, not merely a selected-width statement.

Then a subsequence of colored phase laws has a time-dependent weak limit
mu_i(t), and its raw projected-position color is deterministic:

    I=theta(t,PX) for dt times the limiting colored law,
    theta:J x R^m->{0,1} Borel.                      (CWG6)

Under CWG3 the limiting two colors satisfy the ordinary full-dimensional
forward equation with ONE common measurable row q obeying the same
increment evenness and bounds. The actual full natural receiving row
and its constant eta reset component remain present.

## 2. Fixed-noise spatial densities are compact with physical time retained

At a fixed epsilon>0 the kernel and its first derivatives are bounded.
CWG1--2 give

    |f_(i,n)(t,y)-f_(i,n)(s,y)|
           <=||grad k_epsilon||_infinity
                               int_s^t E|V_r^n|dr
           <=C_epsilon |t-s|,

    |f_(i,n)(t,y)-f_(i,n)(t,y')|
           <=||grad k_epsilon||_infinity |y-y'|.     (CWG7)

These are actual time-continuity estimates, not a compactness claim
after erasing time. Uniform tightness of PX and the independent noise
also gives, uniformly in n,t,

    int_(|y|>R) [f_(0,n)+f_(1,n)]dy ->0 as R->infinity. (CWG8)

Arzela--Ascoli on compact time/output sets, followed by CWG8, makes
these densities compact in L1(J x R^m). The same holds jointly when
epsilon ranges in a fixed compact positive interval: relative scale
derivatives of a Student kernel are uniformly bounded there. A diagonal
subsequence handles every finite interval of z=-log epsilon.

For identification with actual limiting laws, one can first extract the
colored phase measures. Under CWG3 a compact smooth phase test phi has

    sup_(n,t,X,V)|L^g_(q_n)phi(X,V)|<=C_phi.          (CWG9)

For |w|<=1 this follows by pairing +/-w, using the bounded logarithmic
derivatives of g and the second derivatives of phi. The paired numerator
is O_phi(|w|^2), uniformly in V. When V is far outside the velocity
support of phi, only receiving velocities in that support contribute
to the large-mark integral. There g(V+w)/g(V)|w|^(-D-sigma) is uniformly
bounded by a constant times g(V+w), because |w| is comparable to |V|.
For bounded V, the remaining tail is integrable. This proves CWG9.
The compactly supported transport test V dot grad_X phi is also bounded.

Consequently the weak forward equations give uniform time Lipschitz
bounds against each fixed compact smooth phase test. Uniform tightness,
a countable test family, and a diagonal argument yield mu_(i,n)(t)
converging narrowly to mu_i(t), uniformly in t against each such test.
The color masses converge along a subsequence and are not lost.
The kernel convolutions in CWG7 are therefore exactly those of the
projected marginals of mu_i(t). No artificial limiting prior is inserted.

Even without CWG3, Sections 2--3 apply whenever an actual time-dependent
colored spatial weak limit is supplied and CWG1--2 hold. CWG3 is one
convenient sufficient condition for the full phase extraction.

## 3. Continuity of Brier risk and the full width integral

The function

    F(a,b)=ab/(a+b), a,b>=0, F(0,0)=0,

is Lipschitz in the positive quadrant:

    |F(a,b)-F(a',b')|<=|a-a'|+|b-b'|.               (CWG10)

Indeed its partial derivatives off the origin are respectively
b^2/(a+b)^2 and a^2/(a+b)^2, both between zero and one; continuity
handles the origin. Thus the strong L1 density convergence above gives,
at every fixed positive width and on finite z bands,

    int_J B_n(t,epsilon)dt ->int_J B(t,epsilon)dt.   (CWG11)

For a finite L>z_0, eventually M_n>=L. Pass CWG5 on [z_0,L], then let
L increase. Nonnegative convergence yields

    int_(z_0)^infinity int_J B(t,exp(-z))dt dz<=C.   (CWG12)

Let rho_i(dt,dx) be the projected spacetime measures of the limiting
colors, rho=rho_0+rho_1, and p=drho_1/drho. The raw-position ambiguity is

    B_X=int p(1-p)drho.

At each physical time, adding independent observation noise cannot
reduce the Brier risk: condition a noisy predictor on X and apply
Jensen, or use the usual conditional variance identity. Hence

    int_J B(t,epsilon)dt >=B_X                      (CWG13)

for every epsilon>0. If B_X were positive, the left integrand in
CWG12 would have that positive lower bound on an infinite z interval.
Thus B_X=0. Therefore p belongs to {0,1} rho-almost everywhere and
theta=1_(p>1/2) gives CWG6.

No density of rho with respect to Lebesgue measure is asserted. The
two colors may remain supported on mutually singular, spatially
interlaced measures. The conclusion concerns deterministic labeling
under their actual limiting spacetime marginal.

## 4. Extracting full colored row fluxes before identifying a common row

The same prelimit q_n need NOT have the same posterior limit under
the two colors. That issue must be retained until after CWG6.

On compact phase/time sets and any fixed mark annulus bounded away
from zero and infinity, define the finite measures

    dF_(i,n)=q_n(t,X,V,w) dt mu_(i,n)(t,dX,dV) nu_D(dw).

They satisfy lambda times the product marginal <=F_(i,n)<=Lambda times
that marginal. Extract simultaneously on a countable exhaustion.
The limit is

    dF_i=q_i(t,X,V,w) dt mu_i(t,dX,dV) nu_D(dw),

with lambda<=q_i<=Lambda. Invariance under w->-w is preserved, so q_i
has an increment-even version. At this point q_0 and q_1 are kept
separate.

Pass the paired weak forward equations first on those compact annuli.
For |w|<=r the uniform paired-test bound is C_phi |w|^2, so the omitted
small marks cost at most C_phi r^(2-sigma). For large marks and bounded V,
the ground factor gives a uniformly integrable tail. The remaining
large-V contribution is bounded by CWG9 and uniform phase tightness.
Thus every physical mark is restored, and each limiting color obeys
its own full natural forward equation with q_i. Endpoint tests follow
from the time-continuous extraction in Section 2.

Now use the spatial graph. The color-i occupation is carried by
{theta(t,PX)=i}. Define

    q(t,X,V,w)=q_0(t,X,V,w) on {theta(t,PX)=0},
              q_1(t,X,V,w) on {theta(t,PX)=1},       (CWG14)

using any increment-even value in [lambda,Lambda] on exceptional null
sets. Borel representatives can be chosen from the flux disintegrations.
The resulting ONE q agrees with each q_i on its own actual color
occupation. Hence both colors obey the same full natural forward
operator L^g_q. No equality of the two pre-graph posterior rows was
assumed or proved.

The structural domination

    q(t,X,V,V'-V) g(V')/g(V)|V'-V|^(-D-sigma)
                                                >=a_* eta_D(V')

is inherited directly from the same positive lower bound lambda and
the fixed ground profile. Thus the genuine constant product-velocity
reset is still a component of the full limiting generator. The argument
has not replaced the natural row by a symmetric receiving kernel.

This is a FORWARD EQUATION conclusion. It does not by itself prove a
Markov selection, uniqueness of a raw Borel martingale problem, or
convergence of the full prelimit path laws with a specified history
kernel. None of those is needed to state CWG14.

## 5. Native use, records, and the limit order

CND27 v2 supplies one common cylindrical decoder theta_alpha(t,PX),
with the original all-source fidelity and sharp same-time modulus.
Applying the PFF layer-cake proof directly to the explicitly mixed
ordinary cohort yields CWG5: the classifier is common to every birth
record, so its nonnegative error integrates over the unchanged birth
measure. This does NOT use the false inequality that the Bayes risk
of a mixture is bounded by the mixture of Bayes risks.

Choose a fixed original birth window inside the NLA/FPC strip that ends
a positive time before J and has BOTH per-color source masses bounded
below structurally, as supplied by FPC7 and the NLA birth-hazard comparison.
Positive total mass alone would not imply that two colors survive.
Restrict the original
nonnegative fidelity budget to that window before the single
normalization. The subsequent laws are conservative ordinary cohorts;
there is no new moving source in J. Source tails from FPC/CND v2 give
the needed initial spatial tightness, and NML/BAM give the full velocity
moments and ensuing tightness. All parameters, including D, are fixed
before alpha tends to zero.

At each fixed alpha first complete the classical/true-exit passage.
Equivalently choose a diagonal classical stage with its native errors
smaller than alpha^2 before using M_alpha<=c/alpha. Then CWG5 has a
uniform constant and M_alpha tends to infinity. Only afterward make
the weak-law extraction used here.

If a continuous birth record S remains REVEALED in the observation,
weak convergence of its marginal alone is not enough for CWG11 on
each S-fiber. The theorem above explicitly mixes that record. It can
also be applied separately to finitely many fixed declared cohorts.
A continuously revealed record needs its own strong/disintegrated
compactness argument; it is not silently carried through this proof.
Deterministic bounded physical-time weights can be inserted directly.
Future-dependent or moving recent weights require their actual
transport/source continuity estimate and are not included for free.

## 6. What has and has not been reduced

The native failure mechanism, within the stated ordinary mixed-cohort
interface, can be reduced to positive-mass colors that are spatially
segregated at almost every physical time while satisfying a common
full increment-even natural forward equation.

The remaining theorem would have to exclude that configuration using
the actual kinetic transport, full receiving tails, and common reset.
A statement about open-set reachability is insufficient: the graph
theta may be merely Borel and both color supports may be dense.
The positive-noise covariance floor tends to zero and does not
establish full conditional velocity spread at exact position.
Uniform spatial occupation density or a quantitatively paid
communication identity would be sufficient additional information
only with its precise shared-region/chronology hypotheses.

Thus CWG makes the limiting label and row identity concrete, but does
not establish the missing communication. It gives neither a Holder
estimate nor a counterexample to one.

## Sources and provenance

- PFF26 v1, de00abb3341dcbd4479ec8f2f1173e73bf87e4e5:
  complete same-decoder logarithmic-width budget.
- CND27 v2, 929f7ebcc6d3a08ad7717d2ee37833c478fc3635:
  cylindrical decoder on the unchanged full natural source, with
  corrected small-order spatial tightness.
- BAM27 v1, 411ff2a60d1f636cd59959d7b51bb281222bd43a:
  original-source anchored conditional velocity moments without
  compact spatial birth support.
- NML v2, 4e3c82f3e99140dcb5623cce6f500514d923e758:
  full natural path bounds and ground-transform conventions.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  actual original cohort, fixed-alpha construction and homogeneous
  counted native fidelity.

Joint_current suggested retaining the entire PFF width integral in a
weak-law extraction and explicitly conditioned that suggestion on
continuity of the observed risks. Sections 2--3 prove that continuity
with physical time retained for the stated ordinary cohorts. The
separate colored-flux extraction and common-row recovery from the
spatial graph are derived here. No general Borel-decoder transfer,
density theorem, or formal verification is claimed.

Version 2 preserves v1 byte-exact and makes the two-color lower-mass
premise explicit in the native application, following joint_current
audit feedback. The abstract compactness/forward proof is unchanged.
