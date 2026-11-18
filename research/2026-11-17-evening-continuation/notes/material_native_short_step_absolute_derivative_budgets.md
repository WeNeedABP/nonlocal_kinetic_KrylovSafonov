# Absolute native curvature and transport in the short-step channel test

Date: 2026-11-18 UTC. Author: /root/material_time.
Identifier: **NDS28**, version 2.
Status: complete derivative and native-budget strengthening of NAC28;
independent audit requested. It does not supply SAC's strict favorable
curvature drift or a macroscopic native counterexample.

## 1. The same fixed actual law and terminal field

Use exactly NAC28 v2, source
`1b1a1746a39813d08532aafa169729289bdc69bb`:

    q(x,v,w)=lambda+b(x)1_E(w),

where E is one fixed symmetric finite annulus, b is smooth with bounded
first and second derivatives, 0<=b<=b_max, and b_max>0. The unchanged
initial colors have their fixed compact phase priors. The complete
Cauchy baseline and the actual accepted annular jumps are retained.
Let g be the fixed smooth terminal spatial classifier in NAC, chosen
with bounded first and second derivatives. Set

    F_h(t,x,v)=E_(x,v) g(X_(h-t)),  0<=t<=h,
    tau=h-t.

This is the same bounded native Doob field, not a new stopped or
refitted population. All constants below may depend on the fixed
channel, b, g and a fixed upper bound h_* on h, but not on h itself.

The new estimates are

    ||partial_x^a partial_v^b F_h(t)||_infinity
           <=C tau^b,     1<=a+b<=2,               (NDS1)

where a,b are nonnegative derivative orders. In particular

    ||F_v||_infinity<=C tau,
    ||F_vv||_infinity<=C tau^2.                     (NDS2)

No positive moment of the baseline Cauchy path is needed for these
bounds. The terminal function and all differentiated acceptance
coefficients are bounded.

## 2. Differentiate finite candidate patterns, not a likelihood ratio

Use NAC's actual construction: an additive Cauchy baseline plus a
dominating Poisson process of rate

    R_E=b_max nu(E)<infinity.

Condition on the complete baseline path and on the finitely many
candidate times 0<s_1<...<s_N<=tau and candidate marks w_j in E.
For each acceptance pattern epsilon in {0,1}^N define its path by

    X_s^epsilon=x+s v+B_s
                  +sum_(j:s_j<=s) epsilon_j(s-s_j)w_j,

where B_s is the baseline's integrated velocity increment. The
candidate acceptance probability at time s_j is

    p_j^epsilon=b(X_(s_j-)^epsilon)/b_max.

It depends only on the earlier entries of the pattern. The exact
conditional probability of the full pattern is the product of
p_j^epsilon when epsilon_j=1 and 1-p_j^epsilon otherwise. Denote
this product by w_epsilon(x,v). Then, exactly,

    F_h(t,x,v)
      =E sum_epsilon w_epsilon(x,v) g(X_tau^epsilon). (NDS3)

For a fixed pattern,

    partial_x X_s^epsilon=1,
    partial_v X_s^epsilon=s,

and all second derivatives of X_s^epsilon vanish. Each x derivative
of a factor in NDS3 is bounded by a fixed constant, while each v
derivative supplies an additional factor at most tau. The same
holds for derivatives of g(X_tau^epsilon), with factor tau for
one v derivative and tau^2 for two.

Differentiate the products DIRECTLY. Factors may equal zero; no
logarithmic derivative or division by an acceptance probability is
used. Since every undifferentiated factor belongs to [0,1], for
a+b=1 or 2 the sum of absolute differentiated terms is bounded by

    C tau^b 2^N(1+N+N^2).                          (NDS4)

The Poisson expectation of 2^N(1+N+N^2) is uniformly finite for
tau<=h_*. This proves NDS1 by dominated differentiation. The same
argument proves continuity of the derivatives in (x,v). It also
makes clear that an arbitrary rough row would not admit this estimate:
the bounded derivatives of this ONE fixed coefficient b are used.
The candidate marks are never removed from the actual law.

## 3. The full paired stable curvature is O(tau)

Since 0<=F_h<=1, the centered velocity second difference obeys

    |delta_w^2 F_h(t,x,v)|
       <=min(C tau^2 |w|^2, 4).

For the complete sigma=1 stable measure this implies, uniformly in
all phase points,

    A_F(t,x,v):=int |delta_w^2 F_h|nu(dw)
       <=C int_R min(tau^2 w^2,1)|w|^(-2)dw
       <=C tau.                                    (NDS5)

The split is at |w|=1/tau; at tau=0 both sides are zero because
F_h(h,x,v)=g(x) has no velocity dependence. The estimate includes
all large marks and all compensated small marks. The actual row
is bounded, so

    |L_q F_h|<=C A_F<=C tau.                         (NDS6)

The analogous first-difference estimate from NDS2 also gives

    int q(x,v,w)|F_h(t,x,v+w)-F_h(t,x,v)|^2 nu(dw)
       <=C tau.                                    (NDS7)

This is a direct full-generator estimate, in addition to NAC's
sharper probabilistic derivation of its native bracket bound.

## 4. Backward equation and the absolute transport budget

The actual Doob field satisfies

    (partial_t+v partial_x)F_h+L_q F_h=0.            (NDS8)

Here NDS8 can be justified without presuming a new rough-coefficient
regularity theorem. The baseline kinetic semigroup is explicit;
the additional operator b(x)L_E is a bounded finite-jump perturbation.
Its convergent Poisson/Duhamel expansion is precisely NDS3. First
localize the terminal function by a smooth compact cutoff in BOTH
position and velocity to use the usual Feller semigroup equation,
and then pass to the bounded spatial terminal
function. On compact phase sets this limit is locally uniform.
In the weak backward equation, compact phase tests have integrable
full stable adjoints and compactly supported transport terms, so
bounded convergence passes that equation to the limit.

NDS1 gives continuous spatial derivatives through order two, and
NDS5 supplies the uniform paired integrable bound for the nonlocal
term. Dominated convergence makes L_q F_h continuous locally in
(t,x,v). The weak time equation therefore has a continuous local
right side and supplies the classical local time derivative. The
possibly unbounded separate term v F_x causes no global first-moment
assumption: the material derivative in NDS8 is combined before any
expectation is taken. Equivalently one can use kinetic cutoffs in
this local equation. Thus NDS8 and NDS6 yield

    |T F_h(t,x,v)|<=C(h-t).                          (NDS9)

For the SAME full original law, with no stop and no receiver deletion,

    E int_0^h [A_F(t,Z_t)+|T F_h(t,Z_t)|]dt<=C h^2.   (NDS10)

In fact the deterministic uniform bounds already prove NDS10.
Together with NAC1, this gives a native short-step family for which
fidelity, martingale bracket, absolute material transport and absolute
paired stable curvature all have order h^2.

## 5. Exact information consequence and its limitation

NAC proves for this same fixed row, fixed priors and fixed observer

    H(I|Y_0)-H(I|Y_h)>=c h.

Therefore adding the TWO ABSOLUTE budgets in NDS10 to the native
error parameter does not rescue a uniform linear short-step payment,
or a payment by its beta power with beta>1/2. The field and its
terminal target still depend on the declared short horizon h.

This does NOT provide the strict favorable drift used by SAC:

    (T+L_q)u >= c int |delta_w^2 u|nu(dw).

Indeed F_h itself is a martingale, so its left side is zero while
its absolute curvature need not vanish. An increasing convex
transform has a positive birth term, but no comparison of that
birth with the full absolute paired curvature is asserted here.
The two disjoint bounded BSH hinges and their special outward row
have not been substituted into NAC.

A fixed macroscopic future strip, a genuinely favorable curvature
reserve, or another quantitative geometric condition could still
pay the actual signed current. NDS excludes only the proposed
uniform short-step payment using the listed absolute native budgets.
It is not an original-target counterexample.

Provenance: NAC28 v2 supplies the actual common law, finite annular
construction and entropy debit; its independent material audit is
`0260ae8a7303fd1f6236d8891c2b79eb72f33e14`. The finite-pattern
derivative argument and NDS1--10 are derived here.

Version 2 preserves version 1 exactly and clarifies that the
semigroup-domain terminal cutoff is compact in the full phase space,
as requested by the independent receiving audit. No estimate changes.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
