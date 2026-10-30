# A countable mixture gives all fixed correctors one spatial label

Date: 2026-10-30. Author: `/root/matrix_source_trace`, following the
countable-mixture proposal from `/root`.
Status: proved conditional on the established NCF/SCF actual-family and
OLU receiver/classifier interfaces. This repairs the need for uniform
corrector constants for COUNTABLE FIXED exploration. It does not justify
a corrector index escaping to infinity with alpha, or prove dual coercivity.

Dependencies: SCF `geometry_smooth_corrector_sharp_family.md`, frozen
Git blob `72f13db5579718203715b49c4e43d7aaca2d88d1`; NCF and OLU with the
frozen references recorded there and in FCD.

## CCL1. Set up all fixed components and summable weights

Fix one original sharp family U_alpha and its prescribed tagged initial
laws. Let g_0=0,g_1,g_2,... be a countable family of FIXED admissible smooth
correctors. For each n, SCF gives corrected actual laws P_(n,alpha), with
identical initial tagged law and the same structural stable row interval.
Its repaired field is G_(n,alpha). Constants C_(n,T) may depend on n and
on each fixed physical horizon T.

There is a small admissibility threshold alpha_n>0 for each corrector.
For alpha>alpha_n, use the baseline g_0 construction at index n instead.
Every fixed index eventually uses its stated g_n. Enlarge C_(n,T) to
include the baseline constants. This handles the fact that no one
positive alpha need be admissible for every unbounded corrector norm.

Choose fixed weights w_n>0, sum_n w_n=1, with

    sum_n w_n C_(n,T)<infinity                         (CCL1)

for every integer horizon T. This is always possible for countably many
finite constants. For example choose unnormalized weights

    a_n=2^(-n-1)/(1+sum_(j=1)^n C_(n,j)), n>=1,

give n=0 any positive weight, and normalize. For each fixed j the tail
n>=j contributes at most sum 2^(-n-1) to its weighted constant; the
remaining indices are finite. Include all needed stopping, receiver,
pointwise comparison and moment constants in C_(n,j).

Draw N independently of the initial tagged state with distribution w,
and use P_(N,alpha). The mixture is ONE actual kinetic law on the enlarged
filtration retaining N. Its predictable row may depend on this initial
index. All components, and hence the mixture, have the same uniform
structural row bounds, zero symmetric drift, and no continuous velocity
covariance.

## CCL2. Use the original clipped field for every receiver

Let b_alpha=clip_[0,1] U_alpha. Although the corrected repaired fields
depend on n, their clipped values satisfy the GLOBAL pointwise comparison

    |clip G_(n,alpha)(t,z)-b_alpha(t,z)|
                                      <=c_n alpha.     (CCL2)

To check this, NCF's scalar repair changes a clipped corrected field by
at most alpha. SCF's affine correction is

    U_alpha^g=(U_alpha+alpha h)/b,
    |h|<=2||g||_infinity, |b-1|<=2alpha||g||_infinity,
    b>=1/2.

On 0<=U_alpha<=1 the clipped difference is at most C alpha||g||_infinity.
On U_alpha<0, a positive corrected value can only occur within that
same O(alpha||g||_infinity) boundary layer; on U_alpha>1 the analogous
upper-boundary argument applies. Thus the estimate is global, despite
the ancient field's unbounded growth. The baseline fallback also obeys
CCL2 with the enlarged c_n.

SCF's stopping deficit and CCL2 imply

    sup_(tau<=T) E_(n,alpha)|b_alpha(tau,Z_tau)-I|
                                        <=C_(n,T)alpha. (CCL3)

More importantly, use one fixed common finite receiving channel J,
chosen below the shared lower stable bound. Let K_t count its marked
jumps, and retain only the first L arrivals. The forced-BV version of
OLU's capped receiver argument gives the SCF field bound, and CCL2
then gives

    E_(n,alpha) integral_0^T 1_(K_(t-)<L) integral J(w)
         |b_alpha(t,X_t,V_t+w)-I| dw dt
                                 <=C_(n,T)(L+1)alpha.  (CCL4)

The extra receiver comparison costs only c_n alpha T integral J.
The BV-source correction in OLU costs at most L times its paid expected
variation; the same overshoot/count estimates apply. No likelihood norm
is being used to transfer CCL4 between different actual laws.

Weighting CCL3--4 by w_n proves these SAME bounds for the mixture with
one finite C_T. The common classifier is built from the ORIGINAL
b_alpha, whose sharp modulus is independent of n. Thus none of the
corrected modulus constants needs to be uniform in n.

A necessary scope distinction: CCL2 alone does NOT transfer full
absolute curvature or BV-source bounds to the raw original U_alpha.
The NCF repair has a central plateau; its controlled curvature does not
automatically bound raw curvature inside that plateau. The mixture does
retain the paid source/curvature of the INDEX-DEPENDENT repaired field
G_(N,alpha). For the common spatial classifier, CCL3--4 are the sufficient
interface, and no unsupported raw-U source assertion is made.

## CCL3. One uniform noisy classifier for the mixture

The mixture has the same structural velocity moment bound. Its fixed
channel count has the same rate and count-tail bounds as each component.
Apply OLU2 to CCL4 and the common spatial field

    m_alpha(t,x)=average_(a in B1) b_alpha(t,x,a).

On every fixed horizon the mixture's noisy binary risk satisfies

    R_alpha(exp(-s))<=C_T [ell(s)/s]^theta,
    s>=S_T, alpha*s<=1+sigma,                          (CCL5)

with the same positive structural exponent theta and OLU's logarithmic
ell. The finite constants depend on the chosen weighted budget sum,
not on the largest active corrector index. This is exactly the
fixed-observation-scale estimate needed before taking alpha to zero.

## CCL4. Simultaneous actual-law limits retain every fixed component

The distribution of N is fixed and tight on the discrete countable
space. Stable path tightness and the compact relaxed-control space
hold uniformly in n, because their constants use the shared structural
row bounds and the identical initial moment envelope. Consequently
one can extract a joint limit of

    (N,I,X^alpha,V^alpha,control^alpha).

For every fixed n, the event {N=n} is open and closed in the discrete
coordinate and has probability w_n>0. Hence joint weak convergence
implies convergence of the conditional component laws along the SAME
subsequence: test against 1_(N=n) times a bounded continuous path/control
functional and divide by w_n. No separate incompatible subsequences are
chosen for different correctors.

The martingale/control passage is OLU3 with N retained in past tests.
It gives an actual limiting law P and actual conditional laws P_n, all
with the same structural interval and physical transport. The initial
joint law is w tensor the limiting prescribed tagged initial law, so
N remains independent of the initial tag/state. Diagonal compactness
across integer horizons gives the corresponding global statement.

Apply OLU4 to the mixture risk CCL5. Gaussian tagged densities converge
in L1 at each fixed observation radius, so the limit has

    I=chi(t,X_t) for dt times P-almost every point       (CCL6)

for ONE Borel binary chi. Since P=sum_n w_n P_n and every w_n is
strictly positive, the same chi satisfies

    I=chi(t,X_t) for dt times P_n-almost every point,
                                      for EVERY fixed n. (CCL7)

A single global version can be chosen using finite exponentially
weighted occupation and the countable integer-horizon statements.
Both tag masses stay positive in every component, as their prescribed
initial tagged laws were identical.

## CCL5. Exact common-row scope

The prelimit mixture's row is predictable and may depend on N. It is
not claimed to be one deterministic state row independent of N. Each
fixed corrected component has its own SCF common state row before the
limit. After the limit, spatial readability CCL6 allows OLU5's
state-averaging argument for the mixture: its two tagged one-time
marginals solve the same weak forward equation with one uncolored
averaged row in the structural interval.

Each component separately has the analogous common tagged/uncolored
one-time row, because CCL7 holds there too. These component averaged
rows need not coincide across n. The conclusion being shared across
all correctors is the spatial LABEL chi, not an asserted equality of
all their control fields or a common Markov transition semigroup.

## CCL6. What postlimit corrector selection is now legitimate

A countable dense family of fixed smooth correctors can be included
before extraction. Once the common chi is known, any one member can be
selected for further analysis; its associated actual limiting law
still has that SAME chi. One may also include all rational finite
linear combinations of probes. This avoids a need for uniform
individual corrector constants merely to obtain simultaneous fixed
component readability.

Two different diagonal issues remain. First, CCL7 does not control a
sequence with n=n(alpha) escaping to infinity, or a dual optimizer whose
norm diverges with alpha. Second, density of {g_n} in L1 of the mixture
occupation does not by itself imply approximation of chi by g_n under
its OWN matching law P_n. The elementary domination is only

    P_n<=w_n^(-1) P,

and w_n may tend rapidly to zero. An approximation error under P can
therefore be amplified by the matching inverse weight. A proof using a
postlimit approximant must check the measure under which it approximates
chi and the constants in that transfer. CCL solves the common-label
problem for all fixed correctors; it does not silently solve this
self-indexed approximation problem or the FCD dual coercivity problem.
