# Whole auxiliary audit: many-copy phase area

CANDIDATE_VERSION: `many_copy_phase_area_20261025b.md`, Git blob
`120925b5945fd4d7ba7eba55b5fd5788d48d2e98`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate written review by
`/root/extremal_profiles`, requested by root. The reviewer read the complete
frozen candidate and reconstructed its algebra and stochastic limiting
argument. The reviewer had inherited the project's exact target and some
preceding research context, but did not help derive this candidate. This
is LLM mathematical scrutiny, not formal verification or expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: MPA1–MPA4, in one position and one velocity
dimension, sufficiently many fixed blocks, full increment-even stable
bounds, and the explicitly assumed existing nonexplosive coordinate-jump
process. No spatially selected/replaced block, arbitrary-set occupation,
or unrestricted target Holder theorem is established.

VERDICT: **NO_GAP_FOUND** in the frozen auxiliary statements.

## 1. Exact Gram determinant and jump identities

Let P project onto the centered subspace, set e_i^c=P e_i, and let
ell_N^2=|e_i^c|^2=1-1/N. Centered X,V satisfy
X dot e_i^c=X_i and V dot e_i^c=V_i. A jump w in physical block i sends
V to V+w e_i^c, hence

    A_new=A,
    B_new=B+2V_i w+ell_N^2 w^2,
    C_new=C+X_i w.

Subtracting C_new^2 from A B_new gives exactly

    Delta_new=Delta+2(A V_i-C X_i)w
                        +(A ell_N^2-X_i^2)w^2.

For A>0, Q=I-X tensor X/A on the centered subspace yields

    h_i^2=A|Q e_i^c|^2,
    k_i=A(QV) dot (Q e_i^c),
    Delta=A|QV|^2.

Thus h_i^2>=0 and k_i^2<=h_i^2 Delta. Separately,

    sum_i k_i^2=A^2 B-2AC^2+AC^2=A Delta.

At A=0, centered X=0 forces C=Delta=k_i=h_i=0, so the jump and claimed
generator right-hand sides vanish. The zero h_i convention is consistent.

Under free transport, centered X'=V and V'=0. Therefore A'=2C, C'=B,
B'=0 and Delta'=2CB-2CB=0. Adding the fixed epsilon^2 does not change
this invariance. No spatial derivative remainder was discarded.

## 2. Finite bad-block count and signs

For N>=3, discarding X_i^2>A ell_N^2/2 removes fewer than
2/ell_N^2<=3 indices; the candidate's bound four is safe. Remaining
blocks have h_i^2>=A ell_N^2/2>=A/3, so its weaker A/4 bound is valid.
Discarding k_i^2>(c_*^2/4)A R_epsilon^2 removes at most4/c_*^2 further
indices by the exact sum identity. All surviving blocks have |c_i|<=c_*
and h_i>=sqrt(A)/2. No independence assumption enters this counting.

For the logarithm, multiplication of the two post-jump squared radii
gives the stated quartic. At |c_i|<=1/2 it is at least1+t^2+t^4;
the second difference is nonnegative for every t and is at least
(log3)/2 on [1,2].

For the inverse test, with q=p/2, the baseline c=0 satisfies the
displayed a_p min(t^2,1) lower bound. When |c|<=1/2,
1+t^2+/-2ct >=(1+t^2)/2. Differentiating twice in c bounds the positive
second derivative of the sum of inverse powers by
8q(q+1)2^(q+2)t^2(1+t^2)^(-q-2). Its first derivative at zero vanishes.
The Taylor remainder is consequently at most (B_p c^2/2)min(t^2,1),
and the chosen c_* leaves at least a_p/2 of the positive baseline.

The bad-block majorants also have the asserted integrability. Near zero
the centered differences are uniformly O(t^2), since t<=1/2 stays away
from the potential collapse. At t=1, the logarithmic singularity is
integrable and the inverse-power bound is integrable precisely for p<1.
For t>=3 both post-jump normalized squared radii are at least(t-1)^2,
so the inverse centered difference is positive. The zero endpoint uses
sigma<2; the tail uses sigma>0.

Changing variables t=h_i |w|/R_epsilon therefore gives the stated
h_i^sigma R_epsilon^(-sigma) factor, with an additional
R_epsilon^(-p) for the inverse test. Since good h_i>=sqrt(A)/2 and
every h_i<=sqrt(A), the finite number of adverse terms is absorbed by
sufficiently many favorable terms. Evenness supplies the centered
integral without a drift correction. The constants can depend on
sigma,lambda,Lambda,p,N but not epsilon or the current configuration.

## 3. Killed positive-time bound and limiting conventions

The span A_t is continuous because positions are time integrals of the
cadlag velocities of the assumed nonexplosive process. Thus exit from
(a^2,b^2) occurs continuously in A; killing a positive F_epsilon at that
exit adds only a nonpositive loss. Velocity jumps themselves do not
change A. Simultaneous multi-block jumps and continuous velocity
martingale parts are expressly excluded in the candidate, as required
by the coordinate-generator calculation.

For fixed epsilon, F_epsilon<=epsilon^(-p). On A<b^2 its entire jump
generator has an absolute bound C b^sigma epsilon^(-p-sigma), by the
same scaled centered estimates. Although separate spatial derivatives
can be unbounded at large velocities, their actual transport contraction
is identically zero. Stop first on bounded velocity/configuration sets,
apply the smooth local Dynkin formula retaining actual overshoots, then
remove this localization. Bounded endpoints, the displayed generator
bound, and nonexplosion justify the passage; no velocity moment is needed.

Writing y_epsilon=E[1_(t<tau)F_epsilon], the resulting distributional
inequality includes the nonpositive killing measure and is

    y_epsilon' <= -c lambda N a^sigma
                  E[1_(t<tau)F_epsilon^(1+sigma/p)]
               <= -c lambda N a^sigma y_epsilon^(1+sigma/p).

The final inequality is Jensen on a subprobability measure; dividing by
its survival mass would introduce an unjustified factor and is not done.
The scalar comparison gives the asserted C a^(-p)t^(-p/sigma) bound,
independent of y_epsilon(0), once t>0. Any downward singular variation
from killing is favorable. Monotone convergence as epsilon decreases
then proves MPA3.1, including exclusion of positive surviving mass on
Delta_t=0. Multiplying by A_t^(p/2)<=b^p proves MPA3.3 and explains
exactly its (b/a)^p dependence.

## 4. Interfaces and limitations retained

The proof is self-contained apart from the usual stopped Dynkin and
scalar comparison facts for the assumed actual process. It does not
construct a process for every raw measurable target kernel; its claim
does not require that extension. The upper span b is used only for
bounded-generator localization, while the coercive constant uses the
lower span a.

The spatial-span factor A^(sigma/2) is essential: at A=0 all velocity
jumps leave Delta=0. Fixed-block permutation invariance does not authorize
replacing particles according to current ranks; such replacements would
change the observable and require additional terms. The inverse-area
bound rules out near-collinearity under the stated span stop, but by
itself supplies no control of concentration on arbitrary spatial sets.
All of these limitations are correctly retained in MPA4.

ISSUES: no material error found in the frozen scope. No claim about the
unresolved full target follows from this audit.

MOST_FRAGILE_STEP_RECONSTRUCTED: the absolute generator bound at fixed
epsilon and bounded span, followed by localization removal without
velocity moments and the subprobability Jensen/ODE limit.

SOURCE_AND_HYPOTHESIS_CHECKS: complete frozen source read; full even
stable bounds, one-dimensional Gram structure, p<1, 0<sigma<2,
sufficiently large fixed N, nonexplosion, absence of simultaneous jumps,
and actual killing convention checked explicitly.
