# Curvature headroom gives an exact raw-optimizer gain

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **KHG37**.
Status: proved finite-annulus convex-dual and actual-current comparison;
independent audit requested. The retained signed material price and
its native complete-current payment remain open.

## 1. Exact sources and the question being answered

Read ACK37, `repair_complete_current_and_averaged_knapsack.md`, exact
`65edddc55ca7611ab0347c268f35e01bee519765`, with independent audit
`180f7bec6c85dc42b0d7a0f07577844bc0e0fd02`; HCC37,
`repair_joint_hinge_complete_current_and_raw_optimizer.md`, exact
`cdac4e0e23ff24d79836323b9d8d1a80bf60df68`, with audit
`652943deb2e74e2d1736b35bb0d978ae25e29c83`; and HSL37,
`7a6ca0eca9566c36bd31aef0cc2f789ce284c7c5`. Their full SLO35 and
PGC35 antecedents and matching audits were read earlier in this run.

The root asked whether an enlarged upper control bound can extract
more from actual raw optimality than the single binding negative-
curvature comparator. It can supply a quantitative L1 variation gain
and a dual-multiplier times FULL curvature gain. The proof below keeps
the signed p c term and distinguishes the raw multiplier lambda>=0
from the shifted completed multiplier rho=lambda+p>=p.

## 2. Produce simultaneous box and full-curvature slack honestly

Fix one classical cap stage and a symmetric controlled annulus E.
Let m=nu/2 on E and L_E f=int_E delta_w^2 f dm. Suppose the inherited
reference row has the same full constant background a>0 and is

    q_ref=a+r_ref 1_E, 0<=r_ref<=Q_0=b_0-a,
    A_(q_ref)f_i+delta_0 J_i<=C(t), i=0,1,
    0<delta_0<=a,
    J_i=(1/2)int_ALL |delta_w^2 f_i|nu(dw).             (K1)

This is the ordinary SLO reference premise with its original positive
curvature allowance delta_0. All exterior physical marks remain in J_i
and in the reference generator.

Before constructing a new actual law choose a fixed number

    0<kappa_h<=delta_0/4,
    delta=delta_0-2kappa_h>=delta_0/2,
    b>=b_0+2kappa_h, Q=b-a.                            (K2)

Both the curvature allowance and the enlarged upper row are now fixed
structural data. This is an explicitly relaxed source constraint, not
an unannounced margin added to an existing optimized law. Define the
new sourcewise comparison row

    r_0=r_ref+kappa_h on E,
    q_0=a+r_0 1_E.                                    (K3)

It has two-sided box headroom

    kappa_h<=r_0<=Q-kappa_h.                           (K4)

Its source inequality has FULL-curvature slack, because

    A_(q_0)f_i+delta J_i
       <=C+kappa_h L_E f_i-2kappa_h J_i
       <=C-kappa_h J_i.                              (K5)

Here |L_E f_i|<=J_i includes the original small and large receiving
tails through J_i. The extra row was added only on the finite annulus.
No reference history or altered physical posterior was introduced.

Allow the new actual source level C+eta, eta>0, and let h_i=f_i+u
with u'=-C-2eta. Then every feasible actual row satisfies
A_q h_i+delta J_i<=-eta, while q_0 has the stronger pointwise bound

    A_(q_0)h_i+delta J_i<=-2eta-kappa_h J_i.             (K6)

HSL/SLO constructs the new actual law with these declared parameters
and the fixed chosen observation objective. No optimality for the
old upper bound b_0 is transferred to that new law.

## 3. One active source and its exact raw dual

At a source with active cap i put

    d(w)=delta_w^2 f_i,
    c=C+eta-Yf_i-aL_1 f_i-delta J_i,
    A(w)=the covariance-AVERAGED RAW delta_w^2 Psi,
    V(c)=max_{0<=r<=Q, int_E r d dm<=c} int_E r A dm.   (K7)

The wrong cap equals H and its constraint is strictly automatic when
delta<=a; hence only the active constraint needs a multiplier. At a
common H plateau both constraints are automatic and one can take the
multiplier zero. The same statement may first be written with both
constraints; complementarity then gives the single active form.

Equation K5 yields the exact margin

    c-int_E r_0 d dm>=eta+kappa_h J_i.                 (K8)

In particular there is strict feasibility. Finite-annulus box
compactness and scalar convex duality give an attained multiplier
lambda>=0 such that

    V(c)=lambda c+Q int_E(A-lambda d)_+dm.              (K9)

This is the UNshifted multiplier. Coercivity at large lambda follows
from the strict feasible row, so no infinite multiplier is required.
One can choose the smallest dual minimizer measurably; equivalently,
use the measurable minimum of this continuous convex scalar dual.
All claims may also be read pointwise for any minimizing lambda.

## 4. A quantitative gap that retains the full averaged raw variation

Define the gain over q_0 at the SAME actual marginal by

    G=V(c)-int_E r_0 A dm.

Substitute K9 and add/subtract lambda int r_0 d. This is an exact
identity:

    G=int_E {Q(A-lambda d)_+-r_0(A-lambda d)}dm
                                     +lambda(c-int_E r_0 d dm). (K10)

The first integrand equals
(Q-r_0)(A-lambda d)_+ +r_0(A-lambda d)_-. By K4 and K8,

    G>=kappa_h int_E |A-lambda d|dm
                              +lambda(eta+kappa_h J_i). (K11)

Both gains are nonnegative. This is stronger than merely knowing
that the raw optimum beats one feasible comparison row. It measures
the FULL absolute annular variation of the averaged raw test after
subtracting a scalar multiple of the covariance-independent height
curvature, and also retains a multiplier times the full J_i.

There is no interchange of absolute value and observer expectation:
A is averaged BEFORE K9--K11. In general K11 does not dominate
E_N int |A_N-lambda d|, and that stronger statement is not used.

A useful finite-stage multiplier bound follows from
G<=Q int_E|A|dm:

    lambda(eta+kappa_h J_i)<=Q int_E|A|dm.              (K12)

It controls the multiplier through the actual raw seminorm. Replacing
that seminorm by the crude bound ||A||_infinity m(E) introduces
annulus dependence; K12 is NOT a uniform-stage or singular-face
multiplier bound without an additional estimate of that seminorm.

## 5. Exact shifted form and the signed material price

For a nonnegative active height price p=-b_i, as in HCC, put

    C_comp=A+p d, rho=lambda+p>=p.                     (K13)

Then K11 is equivalently

    G>=kappa_h int_E |C_comp-rho d|dm
                         +(rho-p)(eta+kappa_h J_i).    (K14)

The completed residual value remains EXACTLY

    p c+V(c)=p c+int_E r_0 A dm+G.                    (K15)

Alternatively ACK's shifted dual gives

    p c+V(c)
       =inf_{rho>=p}{rho c+Q int_E(C_comp-rho d)_+dm}.  (K16)

Equations K14--K16 preserve the signed p c term. When c<0 it is
negative. The nonnegative factor multiplying J_i in K14 is rho-p,
not rho and not automatically p. Neither the lower constraint rho>=p
nor strict headroom implies rho-p>=p. In particular a small raw dual
multiplier lambda may coexist with a much larger material source
price p. No claim that the raw variation gain alone pays p c is made.

## 6. Same-actual-prior complete-current comparison

Let q_* be the NEW actual optimized row for the chosen objective and
the parameters K2. At its actual mu_t, all material terms and every
observer-copy term are independent of the physical row being compared.
Thus the exact complete averaged-current comparison is

    Complete_current(q_*)
       =Complete_current(q_0)+int G(t,z)mu_t(dz)
       >=Complete_current(q_0)
          +int [kappa_h int_E|A-lambda d|dm
                            +lambda(eta+kappa_h J_i)]mu_t(dz). (K17)

The equality is interpreted almost everywhere where actual raw
optimality holds; an independently prescribed nonnegative terminal
multiplier can be retained on its positive region. All comparisons
use the SAME mu_t, old decisions, observation rule and material fields.
The comparator q_0 is not declared to generate that prior, and no
Dynkin formula for a q_0 history is used.

For the hinge objective, q_0's pointwise source term can exploit K6:
with p=(2/L)E int K P_i dy, its favorable source contribution is at
least p[(delta+kappa_h)J_i+2eta]. The joint receiving and actual copy
must still be included in Complete_current(q_0). K17 does not turn
that comparison current into a passive decision current.

## 7. Enlarging b also leaves surplus negative-curvature capacity

The original reference alone and K1 give

    c-int_E r_ref d dm>=eta+2kappa_h J_i.

Let N_-=int_(E,d<0)|d|dm and N_+=int_(E,d>0)d dm.
Since r_ref<=Q_0,

    c>=-Q_0 N_-+eta+2kappa_h J_i.                     (K18)

In particular on c<0,

    |c|<=Q_0 N_- -eta-2kappa_h J_i<Q_0 N_-.

The new available negative capacity is Q N_-, with Q>=Q_0+2kappa_h.
Thus the binding comparator's required capacity fraction is at most
Q_0/Q<1. More precisely the all-negative box row r=Q1_(d<0)
has source slack at least

    c+Q N_- >=(Q-Q_0)N_-+eta+2kappa_h J_i.              (K19)

These facts are genuine headroom statements. They do not say that
the additional negative-curvature marks have favorable raw objective,
nor that a completed repair can ignore its material price. The
fractional knapsack still ranks those marks by their ACTUAL averaged
raw coefficient per unit curvature.

## 8. Constants and actual-law bookkeeping

All row parameters in K2 must be chosen before the later native
height/stage limits. Increasing b at a fixed prior enlarges a linear
feasible set and cannot lower its raw value. Increasing b and then
reconstructing a self-consistent actual law changes mu_t, the decision
and A; no monotonicity of the resulting nonlinear risk is implied.

The source-height ledger uses delta>=delta_0/2 and therefore retains
a structural own-height and integrated-J budget. Physical tightness,
Gaussian coarse overlap and related phase constants can depend on
the chosen b. They must be recomputed for that fixed enlarged interval;
they are not claimed uniform as b tends to infinity. The headroom
construction already works with the finite choice b=b_0+2kappa_h.

The new usable resource is K11/K17: exact positive raw variation
plus lambda times FULL curvature, on the original actual law and
with every source/copy term kept. A closing proof still has to
compare a concrete adverse complete-current term to these resources.
The signed-price issue identified in ACK and HCC remains visible
in K15--K16 rather than being removed by notation.
