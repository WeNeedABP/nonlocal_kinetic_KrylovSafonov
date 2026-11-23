# Negative height curvature aligns the gray correction with the row constraint

Date: 22 November 2026. Author: /root/original_communication.
Identifier: **NCA35**.
Status: proved pointwise paired-mark decomposition and exact finite-annular
repair cost. Independent audit requested. The remaining Gaussian
decision current is not estimated here.

## 1. The actual JCL test and source variables

Use JCL35, exact **c3aaaaf860bce0fd447a14af6e8a5dca8e0a2e58**, read
completely, at one actual phase z and one fixed positive Gaussian
observation. Its globally capped fields obey max(f_0,f_1)=H.
Write beta=B/H, ell=exp(-B), g_l=exp(-beta f_l), and

    phi_0=K^*exp(theta),  phi_1=K^*exp(-theta),
    h=sqrt(g_0 g_1),  Gsum=g_0+g_1,
    Psi=g_0 phi_0+g_1 phi_1-2h+R(Gsum-1-ell),
    A=delta_w^2 Psi.                                         (N1)

The decision and both phi_l are the SAME old observed decision as in
JCL. They are not recomputed at a receiver. Take R>=1+exp(B/2),
so its original-height first derivatives b_l are nonpositive.

Suppose index i is active, f_i(z)<H, and j=1-i. Then g_j(z)=ell.
Put

    d=delta_w^2 f_i(z),  t=g_i(z),  rho=sqrt(ell/t)<=1,
    b_i=-beta t[phi_i(z)+R-rho].                              (N2)

This is the exact averaged height derivative in JCL, not a new
multiplier. Consider the marks with d<0.

For a signed receiver write Delta_s g_l=g_l(z+s(0,w))-g_l(z).
Define the nonnegative exponential remainder

    B_s=g_i(z+s(0,w))-t+beta t
                         [f_i(z+s(0,w))-f_i(z)],
    S=B_++B_-+delta_w^2 g_j.                                 (N3)

All these are actual receiving values. Since the inactive field g_j
is at its global minimum ell, delta_w^2 g_j>=0. Thus

    delta_w^2 g_i=beta t |d|+B_++B_-,
    G:=delta_w^2 Gsum=beta t |d|+S>=beta t |d|>0.              (N4)

This proves the basic negative-height-curvature alignment with the
positive gray correction R G, including both true receivers.

## 2. A universal square bound uses only the receiving remainder

For u>0,

    u-1-log u >= (u-1)^2/[2 max(1,u)].

For u>=1 this follows by integrating (s-1)/s from 1 to u and
replacing s by u in the denominator; for u<=1 integrate
(1-s)/s from u to 1 and replace the denominator by 1.
Since every g value is at most one, it implies

    |Delta_s g_i|^2<=2 B_s.

Also Delta_s g_j>=0 and Delta_s g_j<=1, so
|Delta_s g_j|^2<=Delta_s g_j. Consequently

    sum_(l=0,1; s=+,-)|Delta_s g_l|^2<=2S.                    (N5)

The right side is S, not merely G. The favorable LINEAR contribution
beta t |d| has not been spent to absorb a cross term.

## 3. Exact height/decision decomposition and retained linear credit

At every source and receiver the capped relation gives

    Gsum=ell+max(g_0,g_1),  h=sqrt(ell)*sqrt(Gsum-ell).

The function -2 sqrt(ell)*sqrt(u) is convex for u>0. Its tangent
at the source u=t therefore yields the paired inequality

    -2 delta_w^2 h >= -rho G.                                (N6)

Expand each product in N1 exactly:

    delta_w^2(g_l phi_l)
      =phi_l delta_w^2 g_l+g_l delta_w^2 phi_l
                              +sum_s Delta_s g_l Delta_s phi_l.

Using N3--6 and phi_l>0 gives

    A >= b_i d
       +(R-1)S+sum_l g_l delta_w^2 phi_l
                              +sum_(l,s)Delta_s g_l Delta_s phi_l. (N7)

Here b_i d=|b_i||d| is positive. Its coefficient is EXACT:
the active height coefficient is phi_i+R-rho, precisely the
factor in N2. It is not replaced by a smaller generic R/2 credit.

Apply Young's inequality to the last sum with
epsilon=(R-1)/4 and use N5. Define the literal decision quantity

    D_R=sum_l g_l delta_w^2 phi_l
                   -(1/(R-1))sum_(l,s)|Delta_s phi_l|^2,
    c_R=(R-1)/2.                                             (N8)

The result is

    A >= |b_i||d|+c_R S+D_R,              on d<0.              (N9)

Since |b_i|>=beta t(R-1), this also implies the weaker but convenient

    A >= c_R G+D_R
      >= c_R beta t |d|+D_R.                                 (N10)

N9 is preferable when matching the actual material/height source:
it preserves the complete linear term b_i d.

In particular the conflicting negative raw objective can occur only on

    {d<0,A<0}
       subset {d<0, D_R<-|b_i||d|-c_R S},                     (N11)

and there

    |A| <= [-D_R-|b_i||d|-c_R S]_+.                          (N12)

Thus the decision-dependent part must overwhelm BOTH the aligned
linear height credit and the remaining exponential receiving reserve.
This is a sourcewise statement and keeps the actual Gaussian
backprojections. It is not a refitted observed coefficient.

All formulas are paired and hold for arbitrary mark size. At a
fixed classical stage with a positive Gaussian band the terms have
the ordinary O(|w|^2) core and bounded tail, so they can be integrated
against the COMPLETE stable measure. No small or large receiving
mark has been removed.

## 4. Exact price of enforcing the one height constraint

Now fix the finite controlled annulus E from JCL/SLO and m=nu/2 there.
At this source the true height requirement is

    int_E q(w)d(w)m(dw)<=c,    a<=q<=b,                        (N13)

with its full outside stable contribution already included in c.
There is at least one feasible row. Let Q=b-a.

The pointwise minimal-height row

    q_min=a on {d>0},  q_min=b on {d<0}

is feasible, because it minimizes the left side of N13. On {d=0}
choose q_min to maximize the raw objective: b where A>0, a where
A<0, and any common value where A=0.

Let q_free be an unconstrained maximizer of int_E q A dm: choose b
where A>0 and a where A<0. On A=0 choose q_min, so ties create no
unnecessary constraint loss. In particular q_free=q_min on {d=0}. The only places where q_free and q_min
differ are

    C_+={d>0,A>0},  C_-={d<0,A<0},  C=C_+ union C_-.          (N14)

Set

    e=[int_E q_free d dm-c]_+,
    D=Q int_C |d|dm.

Feasibility of q_min gives 0<=e<=D. If e=0 there is no repair.
Otherwise choose an even 0<=lambda<=Q on C with
int_C lambda |d|dm=e; for example lambda=Q e/D on C.
The repaired row

    q=q_free-sign(d)lambda on C,  q=q_free elsewhere           (N15)

is feasible and loses exactly

    int_E(q_free-q)A dm=int_C lambda |A|dm.                    (N16)

In fact the exact optimal value loss equals the fractional knapsack

    V_free-V
      =min {int_C lambda |A|dm:
             0<=lambda<=Q, int_C lambda|d|dm=e}.              (N17)

To see this, outside C the free row already equals the minimal-height
row, so moving it can only worsen the height constraint and the
objective. On C any change is a partial move toward q_min. A change
strictly exceeding the necessary height improvement can be scaled
back, improving the objective; zero-cost ties were already treated.
Weak-star compactness on the finite annulus gives attainment.
All quantities are even, so the construction preserves mark evenness.

N12 quantifies the entire C_- part of N16--17. The C_+ repair reduces
a positive raw objective, but the repaired contribution there remains
nonnegative. It does not create an additional negative current.

A useful unconditional lower bound for the constrained optimal value
follows by testing q_min itself:

    V >= a int_E A dm
         -Q int_(E intersect {d<0})
                          [-D_R-|b_i||d|-c_R S]_+ dm.         (N18)

Positive excess contributions have only been dropped. If both heights
are inactive, the constraint is automatic and V>=a int_E A directly.
Adding the unchanged outside a-stable row leaves the same error
integral on E and retains a times the FULL raw paired current.

## 5. What this does and does not pay

The sourcewise repair is now explicit. On negative active-height
curvature the gray term is aligned with the required height-improving
endpoint. Any remaining adverse repair is confined to N11 and is
priced by the actual Gaussian decision curvature and increment squares
in D_R. The exact linear b_i d remains available to cancel the
corresponding height-source subtraction in a complete current.

This does not bound the integral in N18 by the signed JCL functional,
by its fine-face gap, or by a paid covariance-copy action. D_R may
have either sign and its coefficient-weighted integral is precisely
a remaining mathematical obligation. N18 alone also does not remove
the material term, the scalar source or the actual height constraint.
No structural constant independent of the observer scale is asserted
for an unproved bound on D_R.

SLO35 supplies an actual self-consistent optimizer law on a fixed
positive band. N9--18 apply to that law and its literal objective.
Neither statement supplies the missing optimized propagation theorem.

This source was preserved directly through the GitHub blob API during
the observed execution-environment outage. No local save or repository
reference update is claimed.
