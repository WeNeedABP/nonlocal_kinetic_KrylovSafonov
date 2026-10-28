# Holder regularity near a measurable log-periodic radial field

Date: 2026-10-28. Author: `/root/entropy_approximation`; original-classical
control closure developed with `/root/entropy_approximation/square_dini_audit`.
Status: new theorem candidate; independent full audit requested.
The unrestricted target remains open. This theorem permits persistent
full-amplitude radial oscillation with an arbitrary measurable phase law.

## LPW1. Exact coefficient class and conclusion

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, a finite P0>0 and B>=0. Write
w=exp(q)theta and dmu_c(w)=dq dtheta. For 0<P<=P0 let H_P consist of
all measurable even-in-theta functions A(theta,q) in [lambda,Lambda]
that are P-periodic in q, up to null sets. Let H_0 consist of all such
bounded angular functions independent of q.

Each coefficient in the class has ONE global number P in [0,P0], the
same at every base and on every radial window. For a window [a,a+L],
define the row approximation cost

    V_(P,L)(z,a)=inf_(A in H_P) int_S int_a^(a+L)
                       |k(z,exp(q)theta)-A(theta,q)|^2 dq dtheta. (LPW1.1)

The reference in this infimum may depend arbitrarily on the full base
z and on the window a. Its phase/angular dependence is unrestricted.
Assume, for every admitted base (or almost every base with the usual
representative repair),

    sup_(a in R) V_(P,L)(z,a)<=B.                       (LPW1.2)

There exist finite L_*>P0, gamma_*>0 and C_* depending only on
(d,sigma,lambda,Lambda,P0,B), such that (LPW1.2) at L=L_* implies the
EXACT authoritative classical Holder estimate on
`(1/2,1) times B_(1/2) times B_(1/2)`, with its Euclidean convention,
full receiving-velocity strip, essential source norm and original local
classical derivative hypotheses. Explicitly,

    ||f||_(C^gamma_*(Q_half))
                  <=C_* (||f||_(L_infinity(D))+||h||_(L_infinity(Q))). (LPW1.3)

In particular EVERY kernel satisfying

    k(z,exp(q+P)theta)=k(z,exp(q)theta)

for one global 0<P<=P0 has this uniform Holder estimate. No regularity
in its phase q mod P, angular variable, or base is required. The constants
do not deteriorate as P decreases to zero. For P=0, LPW1.2 is precisely
the optimized angular-window condition RWV; its pure angular case is
inherited prior work, not claimed new here.

A longer-window bound implies the same bound on every shorter window,
by restricting the longer reference and then minimizing. Thus the classes
are nested in L, including when their allowed global period differs from
one coefficient to another. Kinetic dilation translates q and preserves
P, dmu_c and the all-window hypothesis.

## LPW2. An explicit optimizer, without measurable selection

For P>0 and a window E=[a,a+L], identify a phase b in [0,P). Set

    J_E(b)={n in Z:b+nP in E},
    N_E(b)=#J_E(b),
    A_(z,E)(theta,b)
        =N_E(b)^(-1) sum_(n in J_E(b)) k(z,exp(b+nP)theta). (LPW2.1)

Use any value in [lambda,Lambda] when N_E(b)=0. For L>=P every phase
has a nonempty fiber apart from harmless endpoints. Extend this A
P-periodically in q. It is jointly measurable and belongs to H_P.
For any competitor C in H_P, the finite-fiber variance identity gives

    int_S int_E |k-C|^2 dq dtheta
      =int_S int_E |k-A_(z,E)|^2 dq dtheta
       +int_S int_0^P N_E(b)|C(theta,b)-A_(z,E)(theta,b)|^2 db dtheta.
                                                               (LPW2.2)

Thus it attains the infimum. The construction is valid for each actual
coefficient's deterministic P; it requires no joint pointwise evaluation
of weak-star equivalence classes in a compactness passage. For P=0 use
the usual radial average on E from RWV. Both choices lie in the same
bounded even multiplier space when regarded as functions of w.

For fixed bounded k and P, the optimized cost is continuous in the
window endpoints: adding or deleting total length delta changes the cost
by at most C delta, because every admissible reference is uniformly
bounded. Applying this estimate to the infima in both directions proves
continuity without differentiating the fiber counts. Consequently a
countable dense set of windows tests the hypothesis and its good base
set is measurable.

## LPW3. The analytic input genuinely allows continuum phase labels

LPE, `entropy_approximation_log_periodic_entropy.md`, proves actual phase
entropy and uniform conditional-restart communication for

    k_t(w)=A_t(theta,log|w| mod P)+d(t,w)+r_t(w),
    int |r_t(w)|^2 dmu_c(w)<=B,                         (LPW3.1)

with fixed global P in (0,P0], bounded predictable periodic A, bounded
deterministic d and full actual ellipticity. The P=0 angular case is ARE.
For each fixed phase b, the radial marks exp(b+nP) form a geometric
atomic channel. Its integrated posterior estimate has cost C(1+1/P),
proved by a two-edge annular-density bound for short marks and AE4's
common-observation/telescoping argument for long marks. Integrating b
across a phase interval of length P gives C(1+P0), independently of any
phase partition or radial smoothness. The actual square remainder is
paid on the same smoother by EAD, and deterministic d contributes zero
posterior displacement.

Thus (LPW3.1) excludes a nontrivial initial tag visible in current position
for almost every time. The uniformity under rare deterministic entrance
events and kinetic dilation is explicit in LPE6--7. It is not a statement
that a reference process can replace the actual law.

## LPW4. Closed periodic-reference controls, including zero period

Let U be the bounded even weak-star compact multiplier space used in
OCM, with finite reference measure `(1 wedge |w|^2)nu(dw)`. Regard a
periodic reference as an element of U. The set

    G={(P,A):0<=P<=P0, A in H_P}                       (LPW4.1)

is closed in [0,P0] times U. Here H_0 means angular homogeneity, not the
vacuous identity under a zero dilation.

To verify this, work on any compact logarithmic annulus and use ordinary
L1 dual tests in (q,theta). Bounded weak-star convergence in U implies
local weak-star convergence in these coordinates. If P_n tends to P>0,
translation by P_n passes to translation by P, because translation is
strongly continuous on the fixed L1 dual test. The exact periodic
identity then passes to the limit.

If P_n tends to zero, for any prescribed log displacement h choose an
integer m_n with |m_n P_n-h|<=P_n/2. Exact periodicity gives invariance
under m_n P_n. Translate the compactly supported L1 test and use its
strong translation continuity to pass to invariance under h. Uniform
boundedness controls this error independently of m_n. The limit is
invariant under every rational h, hence every real h by the same dual
continuity. A bounded measurable distribution on the log line invariant
under every translation is constant there, for almost every theta.
This proves A in H_0. Sequences with P_n=0 already have this invariance.
No pointwise phase convergence is used.

For each fixed compact increment annulus E_R={R^(-1)<|w|<R},

    F_R(A,k)=int_(E_R)|k(w)-A(w)|^2 dmu_c(w)            (LPW4.2)

is jointly weak-star lower semicontinuous: both factors converge weakly
in L2 on that finite annulus. The constraint F_R<=B is closed and convex.
For each FIXED period P, H_P is also convex. Global determinism of P is
important: a barycenter over different periods would not in general
retain a single period, and that stronger assertion is not used.

## LPW5. Original-classical realization, then the outer label limit

Assume that no finite L admits any positive uniform classical Holder
estimate for LPW1.2. Fix beta in (0,min(1,sigma)). For EACH fixed
alpha in (0,beta/4), choose lengths L_j tending to infinity and original
classical failures with divergent same-time alpha seminorm. Keep alpha
fixed throughout this inner sequence, as required by STF.

The exact STF normalization preserves the coefficient class. Let P_j
be its global period and choose the central-window reference A_j(z,w)
from LPW2 on [-L_j/2,L_j/2]. After a subsequence P_j tends to one
deterministic P_alpha in [0,P0]. Original normalized rows satisfy
F_R(A_j,k_j)<=B for every fixed R and all sufficiently large j.

Use OCM's DIRECT original-classical construction, with the periodic
paired-control delta in
`original_classical_log_periodic_realization.md`. Retain
(P_j,A_j,k_(j,delta_j)) along its actual finite-proposal laws. The
microscopic cutoff replaces only k below delta_j tending to zero by
lambda; it retains the original reference A_j. The central-window budget
may fail below that cutoff, which is not used. For each fixed R, the
annulus E_R is eventually inside the window and above the cutoff, so
F_R<=B still holds for every actual control. Outside the growing PDE
region and on repaired bad base sets, extend both entries by lambda.

All exact source, null-base-set, receiver-tail, overshoot and martingale
steps are OCM2--6 and OCM8--9. They use only the full stable bounds and
original classical tests, not a new Bellman approximation. In the
relaxed-control limit, (LPW4.1) and each closed F_R constraint survive.
The period coordinate is the SAME deterministic P_alpha for all controls.
Consequently the predictable barycenter of A remains in H_(P_alpha),
and Jensen followed by annulus exhaustion gives

    int |bar k_t(w)-bar A_t(w)|^2 dmu_c(w)<=B.           (LPW5.1)

The result is an actual sharp-profile martingale realization with global
budget B and one period P_alpha. Its unchanged clipped color, source,
energy and initial-label estimates are O(alpha). The color in elapsed
time is clip u_alpha(-t,z), with the standard x reflection if needed.

Only now take alpha_n decreasing to zero and apply LSP. Extract a
subsequence with deterministic P_(alpha_n) tending to P_* in [0,P0].
Retain the RAW reference/kernel controls in this outer passage as well.
Closedness of G and of all F_R constraints gives a limiting predictable
reference in H_(P_*) and the same global remainder budget. LSP removes
its one fixed finite channel J, so the actual residual multiplier is

    k_t^res(w)=bar A_t(w)-j(w)+r_t(w),
    j=J/nu,    int |r_t(w)|^2 dmu_c(w)<=B.              (LPW5.2)

The residual bounds are lambda/2 and Lambda. LSP also produces a
nontrivial initial tag visible in position at almost every time. If
P_*>0, LPE applies to (LPW5.2); if P_*=0, ARE applies. In both cases
-j is a bounded deterministic correction with zero posterior variation,
not an added infinite logarithmic remainder. The respective communication
theorem forbids that tag. This contradiction proves LPW1.3.

## LPW6. A concrete gain over bounded Hilbert radial factorization

Even exact log-periodicity can encode infinitely many independent base
labels. In dimension one choose a diffuse spatial probability coordinate
with independent centered Rademacher functions R_j(x), and partition one
period [0,P) into measurable sets E_j of strictly positive lengths.
For a0 strictly between lambda and Lambda and small fixed epsilon>0 set

    k(x,exp(q))=a0+epsilon R_j(x) if q mod P belongs to E_j,

and extend evenly to negative increments. This is an admissible exact
log-periodic kernel. Its angular-window variance about a scalar/radius-
independent mean grows linearly in window length (unless the phase field
is almost surely constant), so the new periodic entropy does not require
a finite global radial-variance budget.

For this frozen diffuse base prior, it cannot have a bounded Hilbert
factorization plus finite PRIOR-AVERAGED global logarithmic-square
remainder; in particular it cannot have a uniform row remainder bound.
No assertion about pointwise finite but nonintegrable row costs is needed.
Indeed,
suppose k=<b(x),c(w)>+r(x,w), with ||b||<=B0 and ||c||<=C0. Put
u_j=E[R_j b]. Bessel gives sum_j||u_j||^2<=B0^2; hence choose one j
with C0||u_j||<=epsilon/2. On EVERY occurrence of the phase set E_j
in EVERY period, the R_j projection of r has magnitude at least
`epsilon-C0||u_j||>=epsilon/2`, pointwise in q after averaging x.
Jensen gives a square cost at least epsilon^2/4 at each such q. Summing
the same positive phase length over the periods tending to q=-infinity
already gives infinite prior-averaged logarithmic square cost. Thus even
the small-increment square-Dini cost diverges, a contradiction. An added deterministic baseline
is absorbed into one Hilbert coordinate and does not alter this argument.
For general time/velocity-dependent factors, fix almost every physical
time and velocity and repeat with the diffuse SPATIAL coordinate. The
increment factor is then fixed, as required by the Bessel argument. The
construction does not use physical-time Rademachers.

This is a coefficient-class separation, not a classical counterexample.
There is an exact quantifier barrier to using this theorem as unrestricted
periodization. If L<=P0, choose the global period P=P0: ANY row restricted
to ANY one window of length L has a P-periodic extension, so its optimized
cost is zero. The reference is allowed to vary with the window, making
LPW1.2 vacuous at those short lengths. The proof supplies a sufficiently
long L_*(P0,B), which may and here does exceed P0 by nesting; it gives no
upper bound L_*<=P0. Choosing a new period after seeing that sufficient
window changes the class parameters and therefore its sufficient window
again. This cannot establish the unrestricted target by a circular
choice of period and window.

The remaining unrestricted frontier is radial activity without one
bounded global recurrence period or another proved entropy-reference
structure. Arbitrary elliptic measurable kernels need not satisfy LPW1.2
for the theorem's sufficiently long window and fixed budget. No complete
resolution of the authoritative unrestricted target is claimed.
