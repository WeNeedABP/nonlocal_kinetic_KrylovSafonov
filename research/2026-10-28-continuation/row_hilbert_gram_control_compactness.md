# Compactness of Hilbert increment factors through deterministic Gram controls

Date: 2026-10-28. Author: `/root/row_budget`; localized trace/feature
reconstruction discussed independently with `/root`.
Status: complete auxiliary candidate; separate reconstruction requested.
The aim is a Hilbert-factor analogue of the row-window compactness theorem.
This note does not claim an unrestricted coefficient estimate.

## HGC1. Actual-factor data and conclusion

Use the stable finite reference measure

    m(dw)=(1 wedge |w|^2)|w|^(-d-sigma)dw,
    H0=L2(m), M=m(R^d\{0})<infinity.

For each n consider a conservative kinetic law with X'=V (or the common
reflected convention X'=-V), no continuous velocity martingale, zero
symmetric-truncation velocity drift, and actual predictable even stable
multiplier k_n(t,omega,w) between the fixed lambda and Lambda. Suppose
a retained baseline has a representation

    h_n(t,omega,w)=<b_n(t,omega),c_n(t,w)>_(H_n),
    ||b_n||<=sqrt(R), ||c_n||<=sqrt(R),                 (HGC1.1)

where R<infinity is fixed. The spaces H_n may be arbitrary real separable
Hilbert spaces, and their dimensions need not be bounded. The increment
factor c_n is deterministic in physical time, strongly jointly measurable
in (t,w), and even in w; b_n is strongly predictable as an H_n-valued
process. Assume one uniform initial beta-moment bound with
0<beta<min(1,sigma), and retain a common finite time horizon. Together
with the stable characteristic bounds these are the actual-path tightness
hypotheses used below. The baseline
h_n need not be positive. Its bound is |h_n|<=R. Assume that on every
fixed compact increment annulus A_Q={Q^(-1)<|w|<Q}, eventually

    integral_(A_Q)|k_n-h_n|^2 dmu_log <= B             (HGC1.2)

at every actual control, apart from dt times law-null sets. This follows
from central row windows whose lengths tend to infinity; cutoff errors
below delta_n->0 do not matter on a fixed annulus.

After joint actual-path/control compactness, there is a limiting actual
multiplier k_t and a baseline

    h_t(w)=<b_t,c(t,w)>_(ell2),
    ||b_t||_ell2<=sqrt(R), ||c(t,w)||_ell2<=sqrt(R),    (HGC1.3)

with b_t predictable and c deterministic jointly measurable in t,w,
such that

    integral |k_t(w)-h_t(w)|^2 dmu_log(w)<=B
                                      for dt times P-a.e. (HGC1.4)

The actual stable martingale characteristics are preserved exactly as
in MRP/RWC. The new assertions are the uniform Hilbert-factor closure,
determinism of c, and the global row budget. A separate conditional
state average may turn b_t into a Borel b(t,z); it does not increase
the norm or the remainder budget.

## HGC2. A compact deterministic Gram space

For each original c define

    G(t,w,w')=<c(t,w),c(t,w')>,
    (Q_G f)(w)=integral G(w,w')f(w')m(dw').

The Gram kernel is symmetric, even in each increment, and bounded by R.
Q_G is positive. More strongly, for any measurable E and any finite
orthonormal family f_1,...,f_N in L2(E,m),

    sum_j <Q_G f_j,f_j> <= R m(E).                    (HGC2.1)

Indeed let C_E:L2(E,m)->H map f to integral_E c(w)f(w)m(dw).
It is Hilbert--Schmidt with norm squared integral_E||c(w)||^2m(dw)
at most R m(E). The displayed sum is at most that Hilbert--Schmidt norm.

Let G_R be the set of L-infinity equivalence classes G on m times m
satisfying the bound, symmetry, evenness, positivity and all inequalities
HGC2.1. Give it the weak-star topology. Each displayed condition is
closed, since <Q_G f,g> is the L-infinity/L1 pairing of G with f times g.
It is therefore compact and metrizable; L1(m times m) is separable.
It is also convex. One could equivalently define it as the closed convex
class cut out by these explicit tests; no pointwise value G(w,w) is used.

For G in G_R, taking E equal to the whole increment space in HGC2.1
shows that Q_G is positive trace class and

    Tr(Q_G)<=R M.                                    (HGC2.2)

To see this directly, use one fixed orthonormal basis of H0, sum its
first N quadratic forms, and send N to infinity. For each measurable E,
the same argument on L2(E,m) gives

    Tr(1_E Q_G 1_E)<=R m(E).                          (HGC2.3)

## HGC3. A closed domination condition replaces varying Hilbert spaces

Let H_R be the compact weak-star ball of even h in L-infinity(m) with
|h|<=R. Pair (G,h) is admissible if for every f in H0,

    |integral h f dm|^2 <= R <Q_G f,f>.               (HGC3.1)

Every original pair from HGC1.1 is admissible by Cauchy--Schwarz in H_n.
The set of admissible pairs is closed in G_R times H_R: m is finite,
so f belongs to L1(m), and f(w)f(w') belongs to L1(m times m). Both
sides of HGC3.1 are continuous in the two weak-star variables. A countable
dense family of f already tests the inequality by continuity in H0.

Adjoin k in MRP's compact stable multiplier space U. On each A_Q the
functional integral |k-h|^2 dmu_log is jointly lower semicontinuous,
exactly as in RWC2. Thus all actual constraints live in one compact
metrizable control space of triples (G,h,k), independent of n and H_n.

## HGC4. Time relaxation retains a deterministic Gram barycenter

Along each actual law retain

    eta_n(dt,dG,dh,dk)=dt delta_(G_n(t),h_n(t),k_n(t)).

Its first marginal lambda_n(dt,dG)=dt delta_(G_n(t)) is deterministic.
Pass to a deterministic subsequence lambda_n->lambda=dt mu_t(dG), then
to a joint actual-path/control subsequence. The first marginal of eta
equals lambda almost surely, because forgetting h,k is continuous on
the compact measure space. This is pathwise equality of marginals.

Predictably disintegrate eta=dt q_t(dG,dh,dk). Its first marginal is
the deterministic mu_t at almost every time. Define weak-star barycenters

    G_bar(t)=integral G mu_t(dG),
    h_bar(t)=integral h q_t(dG,dh,dk),
    k_bar(t)=integral k q_t(dG,dh,dk).

Then G_bar is deterministic and lies in G_R. For every fixed f,
Jensen and HGC3.1 give

    |<h_bar,f>|^2
       <=integral |<h,f>|^2 q_t
       <=R integral <Q_G f,f> q_t
       =R <Q_(G_bar(t)) f,f>.                         (HGC4.1)

No independence of G,h,k inside q_t is assumed. A countable dense test
family makes HGC4.1 simultaneous almost surely for all f.

By closed-support passage, HGC1.2 holds on each annulus for limiting
relaxed controls. Countable annulus exhaustion gives their global budget.
Jensen for their difference then gives

    integral |k_bar-h_bar|^2 dmu_log<=B.               (HGC4.2)

The actual martingale generator depends only on k, so the standard
joint martingale passage is unchanged by adjoining G and h.

## HGC5. Reconstruct one common measurable Hilbert increment factor

Write Q_t=Q_(G_bar(t)), and fix an orthonormal basis e_j of H0. Put

    c_j(t,w)=(Q_t^(1/2)e_j)(w).

These functions have jointly measurable representatives. Indeed Q_t is
weak-operator measurable and uniformly bounded; separability makes Q_t e_j
strongly measurable. Uniform polynomial approximation to sqrt(x) on
[0,R M] makes Q_t^(1/2)e_j strongly measurable. L2-valued measurable
maps have joint representatives by approximation with simple functions.

For every measurable E, Tonelli and the trace identity give

    integral_E sum_j |c_j(t,w)|^2 m(dw)
       =sum_j ||1_E Q_t^(1/2)e_j||_2^2
       =Tr(1_E Q_t 1_E) <=R m(E).                     (HGC5.1)

The middle equality follows either from Hilbert--Schmidt norms and
cyclic trace or by approximating Q_t with finite-rank positive operators.
Thus sum_j|c_j(t,w)|^2<=R for m-almost every w. On the exceptional set
define c=0. The vector c(t,w)=(c_j(t,w)) belongs to ell2 and is strongly
jointly measurable, with norm at most sqrt(R). Since the Gram kernel is
even in w, the range of Q_t^(1/2) consists of even functions; choose
the feature representatives even by symmetrizing. This does not increase
the pointwise norm bound.

HGC4.1 supplies a bounded linear functional on the range of Q_t^(1/2):

    Q_t^(1/2) f -> <h_bar(t),f>,

well defined and of norm at most sqrt(R). Extend it to the closure of
that range and apply the Hilbert-space Riesz theorem. There is one minimal
vector b_t in H0, perpendicular to ker Q_t, with

    h_bar(t)=Q_t^(1/2)b_t,  ||b_t||_2<=sqrt(R).         (HGC5.2)

It can be chosen predictably, with no abstract unverified selection:

    b_t=lim_(epsilon down to 0)
              Q_t^(1/2)(Q_t+epsilon Id)^(-1) h_bar(t). (HGC5.3)

The domination inequality proves existence of the minimal vector in
HGC5.2; spectral calculus then identifies the approximants as
Q_t(Q_t+epsilon Id)^(-1)b_t, which converge strongly and have norm at
most sqrt(R). Each approximant is predictable by measurable functional
calculus and simple-vector approximation. Hence the strong limit is
predictable. Expanding b_t in the basis e_j and using HGC5.1 gives

    h_bar(t,w)=sum_j <b_t,e_j> c_j(t,w)
             =<b_vec(t),c(t,w)>_(ell2)                 (HGC5.4)

in L2(m), and after choosing representatives for m-almost every w.
The series converges pointwise absolutely by Cauchy--Schwarz, so these
versions give the required joint representation. Equations HGC4.2 and
HGC5.4 prove HGC1.3--HGC1.4.

## HGC6. Null sets, averaging, and actual-law scope

All increment statements are equivalence-class statements with respect
to m. Since m and dmu_log have the same null sets off zero, representative
repairs do not change any relevant integral. The countable annular and
Hilbert tests permit one simultaneous dt times law full-measure set.

Given the actual current phase, conditional averaging of b_vec preserves
its norm bound, leaves deterministic c(t,w) unchanged, and reduces the
row norm of r=k-h by conditional Jensen. Thus the EAD entropy theorem
can be applied to the actual one-time measures with these averaged
state coefficients. This does not replace the path law or assert a
Markov selection.

The proof depends crucially on G_n(t) being deterministic. A Gram field
depending on the actual state could have a random first marginal after
conditioning on the path; the reconstructed increment factor would then
depend on the history and would not meet EAD's stated factor structure.

Sources: RWC and RTB in this continuation for actual-control compactness;
MRP4 for smooth-test martingale passage; EAD for the eventual entropy use.
