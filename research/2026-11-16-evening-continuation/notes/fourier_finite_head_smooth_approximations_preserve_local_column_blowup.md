# Smooth finite-head actual rows preserve the local column blowup

Date: 2026-11-16 UTC. Author: `/root/fourier_contrast`.
Identifier: **FSA26**, version 1.
Status: complete candidate; independent audit required.

This gives a regular approximation of the single-row SBO26 obstruction.
The approximating coefficients are smooth in physical time and phase,
have bounded derivatives at each fixed approximation, and differ from
the full constant stable row only on a finite-activity physical mark
head. Every approximating spatial law has a bounded density at every
positive time. Nevertheless its local space-time L2 norms tend to
infinity near SBO's interior focal point, from the SAME fixed smooth
product source and with the SAME strict ellipticity interval.

No original bounded classical solution with bad Hölder modulus is
constructed. This remains an actual adjoint occupation statement.

## FSA1. The frozen law and what is approximated

Use SBO26 version 1, blob
`45db9856cc1277a358495c30d721c5fd5d5fc668`, with its fixed d=2,
sigma=1/4, p=1/8, epsilon in (0,1), lambda=1-epsilon and
Lambda=1+epsilon. Its fixed source is f_X tensor eta, with the
nonnegative full real phase Fourier transform specified in LPF.
Its bursts are [S_j,T_j), accumulating at T_*=3/4, with frequency
scales M_j and remaining ages a=T_j-t.

Write its perturbation as

    q(t,z,w)=1-epsilon F(t,z,w),  z=(x,v),

where on the j-th burst

    F(t,z,w)=cos(l_(j,t,w) dot z),
    l_(j,t,w)=(M_j J_c(M_j a w), a M_j J_c(M_j a w)),

and F=0 off the bursts. Every representation below uses symmetric
plus/minus frequency atoms, so the measure itself is even in the
original physical mark. The multiplier is -1.

The approximation replaces only the oscillatory coefficient on
omitted marks and times by the coefficient-one BASELINE. It never
removes the corresponding stable jumps from the physical generator.

## FSA2. Finite heads and bounded phase frequencies

Choose L_m increasing to infinity, delta_m decreasing to zero, and
h_m decreasing to zero so that L_m h_m tends to zero. For example
L_m=m, delta_m=2^(-m), h_m=2^(-m)/m suffice.

Let theta_delta(w) be a smooth radial even cutoff in [0,1], zero
on |w|<=delta and one on |w|>=2delta. Let theta_h(a) be a smooth
function in [0,1], zero for a<=h and one for a>=2h. Define

    F_m^pre(t,z,w)
      =theta_(delta_m)(w)
         sum_(j<=L_m)1_([S_j,T_j))(t)
              theta_(h_m)(T_j-t) cos(l_(j,t,w) dot z).

The disjoint time intervals make this a subprobability mixture of
cosines. It vanishes for |w|<=delta_m and outside a finite time
interval. On its support, the nonzero phase frequencies satisfy

    |l_(j,t,w)|<=B_m<infinity,
    B_m<=C[c/(h_m delta_m)+max_(j<=L_m)M_j].              (FSA1)

Indeed the rounding error is bounded, a>=h_m and |w|>=delta_m;
the velocity frequency is a times the spatial frequency, with
a bounded above by the fixed horizon. Thus no phase frequency
diverges at a focal endpoint in this fixed approximation.

For every bounded C2 velocity test (or compact smooth phase test),
the paired stable generator estimate gives the explicit error

    int_0^1 sup_z |(L_(1-epsilon F_m^pre)-L_q)phi(t,z)|dt
      <=C_phi[delta_m^(2-sigma)
                         +sum_(j>L_m)H_j+L_m h_m] ->0.  (FSA2)

The first term uses the omitted WEIGHTED mark mass
`int_(|w|<=2delta_m)|w|^2 nu(dw)`. The other terms use the
total lengths of the omitted burst tail and of the short focal
ends. No finite bound on the unweighted small-mark intensity is
presumed. The full paired test bound is uniform over the base state.

## FSA3. Smooth time dependence without changing Fourier signs

Let kappa_tau be a nonnegative smooth compactly supported time
mollifier of mass one. Extend F_m^pre by zero in time outside its
definition and set

    F_m(t,z,w)=int kappa_(tau_m)(t-r)F_m^pre(r,z,w)dr,
    q_m=1-epsilon F_m.                                 (FSA3)

For each m, q_m is C-infinity in t,x,v with globally bounded
derivatives of every fixed order. Phase derivatives are bounded
using B_m; time derivatives fall on the mollifier. It may remain
merely measurable in w, which is allowed in the stated class.
It is increment-even and stays in the fixed interval [lambda,Lambda].

At each t,w, the time average is a positive subprobability mixture
of symmetric cosine atoms. Consequently q_m has exactly FMP's
even Fourier-measure representation with total variation at most
one and multiplier -1. It is the baseline on |w|<=delta_m.

The smoothing parameter may be chosen to retain convergence on
every compact phase set. More explicitly, for fixed m and K,

    int_0^1 int_(|w|>delta_m) min(1,|w|^2)
       sup_(|z|<=K)|F_m(t,z,w)-F_m^pre(t,z,w)|nu(dw)dt ->0

as tau_m decreases to zero. For fixed w and a finite phase grid,
this is ordinary L1 time-translation continuity of bounded
measurable functions. The common Lipschitz bound B_m extends it
to the whole compact grid limit. The physical head has finite
Levy mass, so dominated convergence integrates w. This proves
the assertion without assuming pointwise continuity of the
rounded labels in physical time.

Choose tau_m<=1/m small enough that the displayed integral for
K=m is at most 2^(-m). Together with FSA2 this gives local-in-phase,
time-integrated convergence of every compact smooth test generator
to the actual SBO generator. All approximation choices are
deterministic and independent of a realized path.

## FSA4. Full actual-law convergence and positive-mode convergence

FMP constructs the actual conservative law for each q_m and for q,
from the same fixed initial probability. The uniform stable upper
bound and evenness give the usual tightness of V in the cadlag
path space, with one uniform p moment of its supremum. The
identity X_t=X_0+int_0^t V_s ds gives tightness of X with continuous
limits and the same uniform spatial p moment.

The generator errors in FSA2--3 pass to zero after localization
to any fixed phase compact set. The limiting q is continuous in
the base at each fixed t,w; dominated small/large mark splitting
gives that same state continuity for a smooth test generator.
The standard FMP identification therefore passes the martingale
problem to every subsequential limit. It uses the same physical
time in the coefficient, not a temporal continuity assumption.
FMP uniqueness identifies the limit as the ONE SBO law. Thus the
whole sequence converges in law on the finite path interval.

In particular the spatial occupation measures converge against
every compact continuous space-time test. For a fixed real
spatial frequency k, the characteristic functions converge at
each physical time because X is continuous. Moreover

    |Phi_m(t;k,0)-Phi_m(s;k,0)|<=C |k|^p |t-s|^p

uniformly in m, by the actual velocity moment. The convergence
is therefore uniform in t on [0,1], and uniform on any prescribed
finite frequency grid after that grid has been fixed.

There is also exact positivity, not merely limiting positivity.
The fixed initial phase transform is nonnegative on every real
frequency, and every q_m has a negative cosine mixture. Its
actual FMP Neumann expansion is termwise nonnegative. Hence

    Phi_m(t;k,ell)>=0

for all real phase frequencies. For any chosen SBO burst j, one
can choose m sufficiently large so that all of its finitely many
endpoint lattice lower bounds survive with half their constants.
The common p moment then retains its physical time window, and
LPF's compact positive-definite cutoff localizes it exactly as
before. No approximation rate uniform in j is claimed; j is fixed
before the finite grid is approximated.

## FSA5. Each approximating law has finite positive-age spatial L2 norm

This point can be checked directly without a regularity theorem for
the variable coefficient. Let

    I_m=nu({|w|>delta_m})<infinity.

Construct the law using the independent additive coefficient-one
small core |w|<=delta_m and upper-rate proposals on the complementary
head, of total rate Lambda I_m. A proposal (s,w,u) is accepted
according to `u<=q_m(s,X_(s-),V_(s-),w)`. The complete large tail
is in these proposals. It has not been deleted from the process.

For the free additive small core, the integrated spatial noise has
characteristic function bounded by

    exp(2t I_m)
       exp[-t^(1+sigma)|k|^sigma/(1+sigma)].              (FSA4)

Indeed the omitted head contributes at most 2 I_m to the full
stable velocity exponent at every frequency. Fourier inversion
therefore gives a free spatial density with supremum at most

    C exp(2t I_m)t^(-d(1+sigma)/sigma).

Condition on the finite upper-proposal times and marks, and on
the initial phase point. If K proposals occurred, there are at
most 2^K acceptance patterns. For each fixed pattern the actual
endpoint is the free small-core endpoint plus the deterministic
shift `sum_(accepted s)(t-s)w`, in addition to the initial ballistic
shift. The event specifying that acceptance pattern has indicator
at most one on the raw core path space. Its endpoint sublaw is
therefore dominated by the corresponding translated free law.
Summing patterns and averaging the proposals yields

    ||rho_m(t,.)||_infinity
       <=C exp[(2+Lambda)t I_m]
                                      t^(-d(1+sigma)/sigma),
                                      t>0.              (FSA5)

Here `E 2^K=exp(Lambda I_m t)`. The coefficient may depend on the
full actual state and time; the pattern domination does not freeze
that dependence. It only bounds an indicator by one under the
independent raw small-core driver. The initial random law adds
translations and does not increase the supremum bound.

Since each spatial law has mass one, FSA5 gives finite global
space-time L2 norm on every compact positive-age interval for
each fixed m. The constants may grow rapidly as delta_m tends
to zero. Uniformity in that cutoff is precisely what fails below.

## FSA6. The local L2 norms diverge along one actual approximation sequence

Let D=J times B_R(0), with J an open interval containing T_*=3/4
whose closure lies in a positive-time finite interval. The limit
SBO occupation has no finite L2 density on D. For a finite positive
measure mu on D, define

    E_D(mu)=sup_(phi in C_c^infinity(D))
                   [2 int phi dmu-int_D phi^2 dt dx].    (FSA6)

This equals the squared L2 norm if mu has an L2 density and is
infinite otherwise. To see the converse, finiteness controls
the integral of every test by its L2 norm after optimizing a
scalar multiple; the resulting bounded functional has an L2
representative, which agrees with the measure on compact tests.

Each fixed test in FSA6 is continuous under the spatial occupation
convergence in FSA4. Therefore

    liminf_m ||rho_m||_(L2(D))^2
       >= E_D(dt Law(X_t))=infinity.                    (FSA7)

Every left-hand norm is finite by FSA5, but they tend to infinity.
This one deterministic approximation sequence works separately
for every fixed R and J; no new row or source is chosen after a
particular spatial neighborhood has been inspected.

The positive-mode convergence above also gives a finite-grid way
to retain any prescribed quantitative SBO window lower bound.
FSA7 itself needs no unsupported uniform rate for that convergence.

## FSA7. Scope

The local column obstruction persists along coefficients that are
smooth in all base variables and physical time, with finite
perturbed mark activity and complete lower/upper stable tails.
Their derivative and proposal-rate bounds are finite at each
stage but are not uniform across the sequence. The strict
ellipticity interval, fixed smooth product source and receiving
width are uniform.

This does not manufacture a bounded classical backward solution
with a bad modulus. It does not rule out weaker spatial
integrability or common overlap, and it does not control a
mass-zero difference of two initial laws. The rows remain in
the general timewise class; fixed outgoing labels are not
introduced by smoothing. These distinctions remain necessary
for the original research target.

## Frozen dependencies

- SBO26 v1, `root_single_row_smooth_product_local_l2_obstruction.md`,
  `45db9856cc1277a358495c30d721c5fd5d5fc668`; independent audit
  `fourier_audit_single_row_smooth_product_l2_obstruction.md`,
  `cb0cc4dd6ffb0b4b74b788a03f2ca6c488c0f520`.
- LPF26 v1, `89f1761beb8b6e91c92177338718cc3c76fe5108`; independent
  audit `6de77f18b4fe7849311ce9079b08784f4b6244fd`.
- FMP v1, `f61c863c3375a4b1fafcf8c65dceda872340ddc6`, and matching
  audit `0b02deaf61f031ad5797c7af79dff6864a9435e5`.

The new audit should reconstruct the integrated generator approximation,
the positive time mixture, actual law identification, finite-proposal
density domination and the local convex-dual lower semicontinuity.
