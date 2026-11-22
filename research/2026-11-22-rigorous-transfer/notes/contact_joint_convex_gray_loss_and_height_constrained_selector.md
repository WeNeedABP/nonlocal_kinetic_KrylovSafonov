# A jointly convex gray-corrected loss and the height-constrained row program

Date: 22 November 2026. Author: `/root/contact_envelope`, with the
square-root Hessian and the remaining weighted gate independently
checked by `/root`.
Identifier: **JCL35**.
Status: exact loss, source, finite-translation and finite-annular
selection identities. No optimized propagation or self-consistent
entropy-maximizing law is asserted.

## 1. Exact ancestry and the new reason for revisiting selection

The complete sources GTD28
`product_gaussian_interval_translation_duality_and_minimax.md`,
**da3fd1b359c637835e9a0ed875ad77878966ae4f**, and UCO34
`duality_union_control_optimum_and_same_test_value_gap.md`,
**c4f8463fba3cdaf25e23a1486ad0afadf7c4086a**, were read in full.
GTD already proves the general joint-convex translation identity,
its coefficient-weighted KKT defect, and the free-row minimax gate.
UCO already licenses same-test comparisons over a finite control
union under its stated source and observer premises.

The present interface uses the GLOBAL bounded DCC caps and a different
explicit loss. Its fine face retains the actual negative gray term.
The two height inequalities reduce to one scalar row constraint at
each active phase. Neither fact retroactively solves GTD's minimax
gate or imports UCO's observer hypotheses into a Gaussian problem.

## 2. One actual pair and an exact signed functional

Let 0<=f_i<=H, max(f_0,f_1)=H be the globally defined DCC pair.
For one common original comparison row k retain
A_k f_i<=C(t), C>=0, with every original velocity receiver.
Set beta=B/H for fixed B>0, ell=exp(-B), and
g_i=exp(-beta f_i). For a common positive phase Gaussian K put

    a_i=K(g_i mu),   theta(y)=(1/2)log[a_1(y)/a_0(y)],
    N=2 int sqrt(a_0 a_1),  U=2 int sqrt(g_0 g_1)dmu.          (J1)

The mass of mu is M. Both g_i lie in [ell,1], so
|theta|<=B/2. With a fixed regularizer R>0 define

    F_R=N-U+R int(g_0+g_1-1-ell)dmu
       =(N-U)-R int[1-exp(-beta D)]dmu,
    D=f_0+f_1-H=min(f_0,f_1).                                (J2)

Thus the exact gray correction is retained. At two genuine zero-gray
anchors with positive masses and exponential vectors (1,ell),(ell,1),
the coarse value is strictly positive for every positive Gaussian.
At a fixed classical stage, the zero-observation limit is
-R int[1-exp(-beta D)]dmu<=0. No positive plateau residue was dropped.
The functional is signed away from the entrance.

Introduce the source/decision loss, for h_i in [0,H],

    L_R(h,theta)=exp(theta-beta h_0)+exp(-theta-beta h_1)
          -2exp[-beta(h_0+h_1)/2]
          +R[exp(-beta h_0)+exp(-beta h_1)-1-ell].             (J3)

Its infimum in theta is attained at the ratio in J1 after observing
the actual prior. The negative source-only term and the gray term
are independent of that decision. Define

    C_z(h)=int K(y-z)L_R(h,theta(y))dy,
    b_z=partial_h C_z(f(z)).                                  (J4)

The old decision is held fixed in all receiving comparisons.
Euler's identity gives int C_z(f(z))dmu=F_R.

## 3. Joint convexity, monotonicity and the complete scalar source

Write g_i=exp(-beta h_i),
x=g_0 exp(theta), y=g_1 exp(-theta), and h=sqrt(g_0g_1).
For increments s_i=-beta dh_i and t=dtheta, the full Hessian
quadratic form of J3 is exactly

    Q=x(s_0+t)^2+y(s_1-t)^2
               -(h/2)(s_0+s_1)^2
               +R(g_0 s_0^2+g_1 s_1^2).                      (J5)

Minimizing its first two terms in t gives
h^2(s_0+s_1)^2/(x+y). Since x+y>=2h, the possibly negative
remaining coefficient is no worse than -h/2. Moreover

    (h/2)(s_0+s_1)^2
       <=cosh(B/2)(g_0 s_0^2+g_1 s_1^2).                     (J6)

This is weighted Cauchy--Schwarz, since g_0/g_1 lies in
[exp(-B),exp(B)]. Consequently R>=cosh(B/2) makes L_R jointly
convex in the ORIGINAL heights and the decision, on the whole
height box. If R is strictly larger, its height Schur complement
has the explicit reserve R-cosh(B/2).

Also

    partial_(h_0)L_R=-beta[x-h+R g_0],
    partial_(h_1)L_R=-beta[y-h+R g_1].

Both are nonpositive whenever R>=exp(B/2), uniformly in theta.
Their exact sum is

    -sum_i partial_(h_i)L_R
                     =beta[L_R+R(1+ell)].                     (J7)

Choose, for example, R=1+exp(B/2). With b_z from J4, the original
upper height source may therefore be used with its correct sign.
Its total scalar debit is

                   -beta C(t)[F_R+R(1+ell)M].                 (J8)

The bracket is nonnegative: before averaging it is
x+y-2h+R(g_0+g_1). For fixed B,R, the additive part of J8 has
size O(M C/H). This is an exact source identity; it is not a
relative-current estimate for F_R.

## 4. Finite translations and the original coefficient remain literal

For one common phase translation h and arbitrary true receiving
height vector f'(z) in [0,H]^2, joint convexity gives

    D_h(y,z)=L_R(f'(z),theta(y+h))-L_R(f(z),theta(y))
       -partial_f L_R(f(z),theta(y)).(f'(z)-f(z))
       -partial_theta L_R(f(z),theta(y))
                                      [theta(y+h)-theta(y)]>=0. (J9)

The actual old optimizer satisfies

    int K(y-z)partial_theta L_R(f(z),theta(y))mu(dz)
                 =exp(theta)a_0-exp(-theta)a_1=0.             (J10)

After changing variables in the receiving Gaussian and integrating,
J9--10 yield the exact unweighted common-translation inequality

    int[C_(z+h)(f'(z))-C_z(f(z))
                              -b_z.(f'(z)-f(z))]dmu>=0.      (J11)

For an actual row q(z,w), the same identity instead contains

    int int q K D_h dmu dy
       +int[theta(y+h)-theta(y)] H_q(y,w)dy,
    H_q=int q(z,w)K(y-z)partial_theta L_R(f(z),theta(y))dmu.   (J12)

Only H_1 vanishes. No output-dependent physical row is selected.

For the paired original receivers define

    A(z,w)=C_(z+Lw)(f(z+Lw))+C_(z-Lw)(f(z-Lw))
                                      -2C_z(f(z)),
    d(z,w)=b_z.[f(z+Lw)+f(z-Lw)-2f(z)].                       (J13)

In free kinetic coordinates the exact physical material part is
int b_z.Yf(z)dmu. Using the ORIGINAL comparison row k in the
height source gives the complete lower current, before the copy,

    -beta C(t)[F_R+R(1+ell)M]
          +(1/2)int int[q(z,w)A(z,w)-k(z,w)d(z,w)]dmu nu(dw). (J14)

Replacing k by an optimized q without paying that change would be
incorrect. J11 implies int A dmu>=int d dmu at every common mark;
it does not imply a sourcewise inequality or control int k d.

All identities can first be used on finite symmetric annuli. The
bounded height box and bounded decision make the Gaussian
backprojections ordinary bounded smooth tests. At a fixed classical
stage the full paired receiving expressions have the usual core
and tail integrability. No divergent incoming/outgoing parts are
separated.

## 5. The exact one-constraint finite-annular selection problem

Here is an independent pointwise constraint formulation, available
for either J13 or the JSC Jensen-gap test. Fix a finite symmetric
controlled annulus E and use q=a outside it, with a<=q<=b inside.
Suppose 0<delta<=a and require the actual pointwise height conditions

                   (Y+L_q)f_i+delta J_i<=C_allow(t,z),
    J_i=(1/2)int |delta_w^2 f_i|nu(dw).                       (J15)

At any source with f_i=H, Yf_i=0 and every paired increment is
nonpositive. Hence its left side is at most zero for EVERY allowed
q. Thus at most ONE of the two constraints is nontrivial.

At a phase with active index i put m(dw)=nu(dw)/2 on E and

    d_i(w)=delta_w^2 f_i,
    c=C_allow-Yf_i-delta J_i
                     -(a/2)int_(outside E)delta_w^2 f_i nu(dw). (J16)

The true outside receiving tail appears explicitly. For fixed mu,
old decision and source phase, maximizing the actual q-dependent
gap current is the linear program

    V=max { int_E q(w)A(z,w)m(dw):
              a<=q<=b, int_E q(w)d_i(w)m(dw)<=c }.            (J17)

The material term is fixed while this row is varied. Therefore A,
not an afterward substituted A-d_i, is the objective.

Assume a strict feasible reference q_ref with
int q_ref d_i<=c-epsilon, epsilon>0. Such a margin is available by
allowing C_allow=C_ref+epsilon for a previously established DCC
row on this same finite annulus. Weak-star compactness of the
bounded row interval and the finite annular measure give attainment.
Finite-dimensional separation of its two moment coordinates gives
the exact dual

    V=inf_(eta>=0) {eta c+
       int_E[b(A-eta d_i)_+-a(A-eta d_i)_-]m(dw)}.             (J18)

The multiplier is attained and finite. Complementarity holds.
An optimizer uses b where A-eta d_i>0 and a where it is negative;
on the zero set a value in [a,b] can be chosen to meet the active
constraint. The whole construction respects increment evenness
because A and d_i are even. The zero set must not be silently
discarded when the constraint is binding.

Writing J_ref=int q_ref A, the same strict margin gives

    eta<= [V-J_ref]/epsilon
         <=(b-a) int_E |A|m /epsilon.                         (J19)

This is a finite-stage bound, NOT a structural relative entropy
bound. If d_i vanishes identically and the constraint has slack,
eta=0 is available and the rule is simply the entropy-maximizing
endpoint choice. The arbitrary/canonical adverse row of TSL/TCS
is not imposed in that case. If both heights are inactive, there
is no constraint.

For a finite approximate row whose constraint excess is e>0,
mixing it with q_ref in the proportion e/(epsilon+e) restores
feasibility exactly. This records a legal slack repair; it does
not assert a uniform approximation error or a smooth
self-consistent feedback law.

## 6. What is still required

J3 supplies an explicit joint-convex signed gray gauge with a strict
height Schur reserve and a paid O(1/H) source. J17--19 supply the
literal entropy-aware row problem constrained by both actual
height sources, including their full receiving tails.

They do not prove that the optimized COMPLETE quantity in J14
controls a positive copy reserve or a relative fine-face clock.
Even if a proposed sourcewise raw current A is zero, d may have
both signs and the original k may correlate with those signs.
J11 alone then gives only int d<=0, not int k d<=0. Joint
convexity and arbitrarily enlarging a formal upper row do not
remove this gate.

The TCS35 instantaneous calibration, exact
**44afd17a489c7653b00d24c2da281a1c0ad2b12a**, also shows that a
fixed gray coefficient R and an arbitrarily small instantaneous
birth cannot repair the canonical-selector current by themselves.
Its actual native history is absent; this is a method test only.

Finally the optimizer depends on the old observed population.
One must construct an actual self-consistent or variationally
near-optimal evolution before integrating its current. UCO's
same-test method is relevant, but its compact-shift observer
premises and source costs must be reverified for this exact
Gaussian bounded-field setting. Neither that construction nor
a new unrestricted target conclusion is claimed here.

This source was frozen through the GitHub blob API during the
observed execution-environment outage; no local save or branch
update is asserted.
