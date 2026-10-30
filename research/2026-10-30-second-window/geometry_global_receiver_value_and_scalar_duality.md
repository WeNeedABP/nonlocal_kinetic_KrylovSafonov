# A genuine global receiver value and its scalar-residual dual

Date: 2026-10-30. Author: `/root/matrix_source_trace`.
Status: proved bounded-payoff variational construction and exact finite
dual identities, subject to independent audit. This repairs the missing
GLOBAL optimization interface in FCD/PMC. It does not prove that a scalar
residual vanishes, and it does not transfer the two cap compensators to
an arbitrary optimizer.

Input correction: the inherited sharp profile is only CONTINUOUS. This
version uses full EXISTING actual laws and TRC's original-martingale
receiver baseline. It is independent of PMC's classical-cutoff premise
and never applies a classical generator or Ito formula to U_alpha on
an arbitrary law.

Sources checked:

- TRC, `geometry_tagged_raw_curvature_and_scalar_corrector.md`, blob
  `afc999334f3c6f3c8ddb0922259e0e5ea9697632`, constructed from MRP's
  actual martingale of the continuous sharp profile.
- FCD, `geometry_finite_probe_corrector_duality.md`, blob
  `21f3d6bdc13b0bee52f9821f4f5179e020b7aa34`.
- OLU, `../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md`,
  blob `dff516979027fa63cb85d0d789f7e5fd17514f06`, read in full. In
  particular OLU2--4 need the capped receiver estimate, original sharp
  spatial modulus and uniform phase moment; they do NOT separately use
  a cap stopping estimate after that receiver bound has been obtained.

## GVR1. One full actual-law class

Fix a physical horizon T and the original continuous sharp family
U_alpha. Write nu(dw)=|w|^(-d-sigma)dw. Let C_alpha consist of ALL
EXISTING actual full stable-comparable tagged kinetic laws
with the prescribed initial joint law of (I,X0,V0), even predictable
multiplier q in [lambda/2,Lambda+lambda/2], zero symmetric velocity
drift and no continuous velocity covariance. Rows may retain the
initial tag, past history and initial randomization. The physical
relation is X'=V. Existence for every candidate Borel row is not assumed.

Split out one fixed globally positive even finite channel

    J(w)=j0(1+|w|)^(-d-sigma),
with j0 small enough that J(w)dw is at most half the common lower
stable bound. Retain its count N_t as part of the augmented canonical
law. Its compensator is the deterministic rate q_J dt, q_J=integral J.
Thus its usual
Poisson Chernoff bound is uniform over C_alpha. Independence of N from
the physical future is neither assumed nor needed.

The class is nonempty: TRC supplies a member, denoted
P_alpha^b. It is convex as a class of augmented path laws. An initial
independent mixture of two admissible laws has the same initial tagged
phase law; conditional averaging of their predictable compensators on
the observed filtration keeps the multiplier inside the same convex
even row interval. The selected J channel keeps its deterministic
compensator under this averaging.

Every member has the same structural maximal beta-moment estimates,
0<beta<min(1,sigma), and the same path/control tightness as OLU3.
No compactness or minimizer-existence assertion at fixed alpha will be
needed below.

## GVR2. A bounded receiver cost that is O(alpha) for the baseline

Put b_alpha=clip_[0,1] U_alpha and define the deterministic receiving
deficit

    Psi_alpha(t,x,v,i)
      =integral J(w)|b_alpha(t,x,v+w)-i|dw.

It is bounded by q_J. With weights a_n=(n+1)^(-2), define the linear
path-law cost

    J_alpha(P)
      =E_P integral_0^T a_(N_(t-)) Psi_alpha(t,Z_(t-),I)dt.     (GVR1)

In particular 0<=J_alpha(P)<=T q_J. This use of J_alpha for the cost
is distinct from the fixed jump density J(w).

For the baseline let

    A_L=E_b integral_0^T 1_(N_(t-)<L) Psi_alpha dt.

TRC3 and L>=1 give A_L<=C_T(L+1)alpha.
Tonelli and discrete summation by parts give the exact identity

    J_alpha(P_b)=sum_(L>=1)(a_(L-1)-a_L) A_L.

The coefficient sum satisfies

    sum_(L>=1)(L+1)(a_(L-1)-a_L)=1+sum_(n>=0)a_n<infinity.

Consequently

    J_alpha(P_b)<=C_T alpha.                              (GVR2)

Conversely, for EVERY P in C_alpha and every integer L>=1,

    E_P integral_0^T 1_(N_(t-)<L) Psi_alpha dt
                                      <=L^2 J_alpha(P).   (GVR3)

This follows pointwise because a_(N_(t-))>=L^(-2) on the
recorded-count event. There is no change of physical law or stopping
of the future in either identity.

More generally any decreasing strictly positive summable count weight
works. The polynomial weight is convenient because its inverse grows
only like L^2.

## GVR3. Actual approximate GLOBAL minimizers for arbitrary bounded payoffs

Let F_alpha be any bounded measurable functional on this augmented
canonical path space, with |F_alpha|<=M. It may depend on alpha and
have arbitrary path or spatial complexity. The real infimum

    v_alpha(F)=inf_(P in C_alpha)
                        [J_alpha(P)+alpha E_P F_alpha]

is finite and the class is nonempty. By the definition of infimum,
choose an ACTUAL member P_alpha^F whose objective is within alpha^2
of v_alpha(F). Comparing with P_alpha^b gives

    J_alpha(P_alpha^F)
      <=J_alpha(P_alpha^b)
          +alpha(E_b F_alpha-E_(P_alpha^F)F_alpha)+alpha^2
      <=(C_T+2M)alpha+alpha^2.                            (GVR4)

This is a genuine global approximate minimization. It does not claim
that PMC's local cap selector minimizes this functional. Bounded
measurable payoffs cause no attainment problem because only an
alpha^2-approximate minimizer is selected. Uniformity depends on M,
not on payoff complexity, derivatives or a likelihood norm.

## GVR4. Receiver cost alone retains the original spatial classifier

Suppose P_alpha in C_alpha satisfies J_alpha(P_alpha)<=C_* alpha.
Repeat OLU2 with the common original field b_alpha. On |V|<=R,
changing receiving variable to a=V+w in B1 and using GVR3 yields

    E integral 1_(N_(t-)<L, |V|<=R)
         |m_alpha(t,X_t)-I|dt
      <=C(1+R)^(d+sigma)L^2 C_* alpha,

where m_alpha(t,x)=|B1|^(-1)integral_B1 b_alpha(t,x,a)da. There is
no missing receiving ball: the physical process has full marks.

The spatial modulus and level-set separation are EXACTLY those of
OLU2, because no corrected field is used. Taking
epsilon=alpha s/[16(1+sigma)] gives the same nearest-level-set
classifier, with error bounded by

    C{(1+R)^(d+sigma) C_* L^2/s+R^(-beta)+exp(-3s/4)}
        +P(N_T>=L).                                     (GVR5)

Use the Poisson bound with L(s)<=C ell(s),

    ell(s)=1+log(2+s)/log(e+log(2+s)),

chosen so P(N_T>=L(s))<=C(2+s)^(-2). For all sufficiently large s,
R=(s/[C_* L(s)^2])^(1/(d+sigma+beta)) is admissible; enlarging the
threshold and constants handles C_*=0 and the bounded remaining
range. The resulting noisy binary risk is

    R_alpha(exp(-s))
       <=C_(T,C_*) [ell(s)^2/s]^theta0,
    theta0=beta/(d+sigma+beta)>0,
    s>=S_(T,C_*), alpha s<=1+sigma.                     (GVR6)

Only the capped RECEIVER estimate, phase moment and original sharp
spatial modulus enter this argument. The optimizing law need not
inherit PMC's individual cap compensators, repaired-field BV, or
full curvature budget. Those are distinct claims and are not made.

The same actual-law/control compactness and fixed-positive-noise
L1 passage used in OLU3--4
apply. Every such family has a subsequential full stable-comparable
actual limiting law with the prescribed initial tags and

    I=chi(t,X_t) for dt times P-almost every point.        (GVR7)

This conclusion is uniform for all alpha-dependent payoff families
with one fixed bound M in GVR3. Countable mixtures with uniformly
bounded M retain the common original-field classification proof.

## GVR5. Every scalar-forward probe is a bounded path payoff

Fix the scalar comparison multiplier m in the structural interval.
For a compact smooth phase-time test phi, let A_m be its FULL kinetic
generator. Define

    F_(phi,alpha)
       =phi(T,Z_T)-phi(0,Z_0)
                       -integral_0^T A_m phi(t,Z_t)dt.   (GVR8)

It is bounded uniformly in alpha by

    B_phi=2||phi||_infinity+T||A_m phi||_infinity.

The latter is finite for compact smooth phi by the symmetric
second-difference convention. For every actual P with row q,

    E_P F_(phi,alpha)
      =E_P integral_0^T (L_q-L_m)phi dt.                (GVR9)

Multiplying GVR8 by 1_(I=i) gives the corresponding TAGGED scalar
forward residual, with the same bound. These tagged tests are the
ones needed to identify separate scalar forward equations for both
colors; vanishing uncolored residuals alone do not imply that.

There is also a separate exact FINITE-ANNULUS change-of-law identity.
Choose an actual reference law and a bounded payoff F. Its Doob
martingale g_t=E_reference[F|F_t] is bounded. On a finite annulus E,
the predictable conditional jump increment xi_t(w), obtained by
disintegrating the marked jump covariance of g, satisfies
|xi|<=2||F||_infinity. The martingale may also have orthogonal or
continuous parts; no pure point-process representation is assumed.
For an equivalent finite-annulus row change from k_t to q_t, the
purely discontinuous likelihood has predictable covariation with g
equal to the integral of (q-k)xi. Girsanov and boundedness give

    E_q F-E_reference F
       =E_q integral_0^T integral_E(q-k)xi_t(w)nu(dw)dt. (GVR10)

The initial law is unchanged, so E_q g_0=E_reference F. This is the
exact path-payoff/row-residual identity; no replacement of xi by a
state derivative or scalar-harmonic corrector has been made.
If the reference physical law and payoff ignore the channel flag,
xi may be taken for the physical mark. For a general augmented-count
payoff use the separate selected/unselected conditional increments.
Holding the selected J intensity fixed, GVR10 uses the UNSELECTED
increment, since only that channel's intensity changes by q-k.
The strict remaining lower intensity from GVR1 makes the finite-annulus
likelihood legitimate. This identity is not asserted for arbitrary
infinite-activity full row changes.

The limiting processes have no fixed deterministic jumps. Therefore
the bounded endpoint and integrated test expectations pass under the
established path convergence. A residual tending to zero does have
its asserted limiting scalar-forward meaning.

## GVR6. Exact finite duality, and where a residual can remain nonzero

Take finitely many normalized payoffs F_1,...,F_n from GVR8, allowing
tag factors, so each has absolute value at most one. Put

    R(P)=(E_P F_1,...,E_P F_n),
    V_alpha(c)=inf_(P in C_alpha)[J_alpha(P)+alpha c.R(P)].

The image of C_alpha under P -> (J_alpha(P),R(P)) is bounded and
convex. Its Euclidean closure is compact and convex. Passing to that
closure changes no infimum of a continuous linear objective and does
not assert that every closure point is an actual law at this fixed
alpha. Ordinary finite-dimensional compact convex minimax gives,
for every fixed M<infinity, the EXACT identity

    sup_(||c||_1<=M) V_alpha(c)
       =inf_(P in C_alpha)
                     [J_alpha(P)+alpha M||R(P)||_infinity]. (GVR11)

The function V_alpha is finite, concave and alpha-Lipschitz in the
l1 norm. A maximizing multiplier exists on the displayed compact
ball. Approximate primal laws suffice for all identities and for
GVR4--7. If an attained maximizing multiplier is in the INTERIOR
and the minimizing residual face is used in the finite-dimensional
closure, its convex residual set contains zero. At the corresponding
closure point the cost equals V_alpha(c), and comparison with the
baseline bounds it by (C_T+M)alpha. Actual laws approaching that point
can therefore be chosen with

    J_alpha(P)<=(C_T+M)alpha+alpha^2,
    ||R(P)||_infinity<=alpha^2.

This is a genuine conditional finite-probe closure: a fixed M and an
interior maximizing multiplier would give cheap actual approximants
and vanishing limiting residuals. Interiority is not proved.

In particular GVR11 repairs the absence of a genuine global value
in FCD. It also makes the remaining amplitude issue explicit:
for fixed M, every alpha^2-approximate minimizer on the left has
J_alpha<=(C_T+2M)alpha+alpha^2, but a maximizing multiplier may sit
on ||c||_1=M with a nonzero outward residual.

The scalar reference law is in C_alpha and has R=0 for all these
probes, but its only general receiver-cost bound here is T q_J.
Consequently comparison with that law yields at best

    ||R(P)||_infinity <=T q_J/(alpha M)+o(1)

for an approximate minimizer of the right side. Taking M large
enough from this estimate destroys a uniform O(alpha) receiver-cost
constant as alpha tends to zero. Normalizing c.F to a unit payoff
simply removes its amplitude and does not fix this issue.

An exact convex diagnostic is the segment joining the attainable
pairs (J,R)=(alpha,1) and (1,0). A residual-zero point exists. Yet
for every fixed M and alpha<1/(1+M), minimizing J+alpha M|R| gives
(alpha,1). The coefficient needed to favor residual zero is of
order 1/alpha. This is a finite-dimensional diagnostic of the stated
duality inference, not a kinetic law or a counterexample to the
authoritative target.

## GVR7. Why optimizing terminal cap sum alone loses the required tag

For kappa=1/2-alpha, define

    S_kappa(u)=min(u,kappa)+min(1-u,kappa).

Both endpoint values are S_kappa(0)=S_kappa(1)=kappa. A symmetric
two-state chain U_t in {0,1}, jump rate r>0, initial I=U_0 with both
tag masses one half, has S_kappa(U_t) identically kappa. Nevertheless

    P(U_T != I)=(1-exp(-2rT))/2>0.

Thus a terminal cap-sum objective cannot distinguish preservation of
the initial tag from transitions between its two endpoint wells.
At an endpoint, one of the individual caps has positive drift in
this chain: it fails NCF's simultaneous small-source cap inequalities.
The old field here is not an original-row harmonic sharp family,
so this is not a counterexample to NCF or PMC. It identifies the
exact invalid implication: NCF uses the cap-sum endpoint identity
AFTER obtaining both cap compensators; minimizing that sum does not
recover those two constraints.

A fixed-field constrained law class imposing both cap inequalities
would be convex through its integrated linear constraints, but PMC's
corrected cap field depends on the payoff. Its laws cannot simply be
treated as members of one such fixed constrained class. The receiver
cost GVR1 is a common-field alternative which avoids that dependence
and is sufficient for spatial readability, at the explicit cost of
not asserting the full cap/curvature structure.

## Remaining concrete obligation

Establish residual interiority inside the uniformly low receiver-cost
class, or an exact penalty/coercivity estimate whose multiplier bound
is independent of alpha, for a finite tagged probe family sufficient
to force scalar communication. Equivalently, one needs new information
about the attainable pairs (J_alpha,R) beyond the cheap baseline and
the possibly expensive residual-zero scalar law. GVR1--11 provide a
genuine global value on actual laws and the exact bounded-amplitude
dual; they do not supply that information by themselves.

## Dated addendum: fixed finite smooth families resolved (2026-10-30)

The finite-family obligation just stated is now resolved by FPS,
`geometry_finite_probe_scalarization_from_annular_stability.md`,
blob `babe5ce19f7d6d57fba5f5a0855d46aa5cdcaa43`, independently
audited with no gap found in `bridge_audit_finite_probe_scalarization.md`,
blob `8046848cfbdd874d667379daddd27be14e77b62d`.

For EVERY FIXED finite tagged smooth family, scalar Gram perturbations
produce a uniformly nondegenerate residual polytope. Fixed large-annulus
changes from the enriched TRC baseline, followed by fixed likelihood
barriers, approximate its vertices while retaining O(alpha) sharp
budgets. A finite initial mixture has exact zero residual. Thus the
missing cheap residual ball and alpha-uniform finite dual coercivity
do hold for that fixed family. The earlier conditional algebra remains
valid and records why additional construction was needed.

The constants depend on probe derivatives, family size and a positive
Gram eigenvalue; they may diverge as the family grows. Passing to a
countable scalar equation with a retained readable bit, or controlling
the measurable occupation separator in CBF, remains open. This
addendum does not assert the authoritative Holder estimate.
