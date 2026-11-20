# Reference-paid costate curvature and weak kinetic rigidity

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **CHR34**.
Status: finite reference-potential estimate and a weak-limit rigidity
theorem for the NEW global costates. This is not an actual-cohort
occupation estimate and does not close the native anchor gate.

Complete inputs read: GOC34
**b6a1c46483001788ec0759b01f75c2ca90599b78**, independently audited
at **822b78a81b98c3f93c44e0a71ad6cd40956e35a6**; OHC34
**e38bb658a7c8500fd45cbc5ada16245785c23a00**; the entire literal
ZBU32 source **13364903477669cc33c67f721b252a011b191c57**; GAP34
**1d0b18639888913d2b5d41dc89ba2df8a4af8664**; and the two-jump
additive geometry in FJR34
**a0af6c20a9a60f2af23ddf1748d4f48c4c046728**. The reference used
below is legitimate because it tests the GLOBAL backward costate
equation. No native current or source budget is transferred to a
different physical law.

## 1. A legitimate fine objective makes tau/alpha bounded

Use GOC's global program, with omega bounded by one, a fixed
positive physical horizon T_*, and the original triangular phase
observer at one fixed fine age e_alpha. There is no derivative in
this observation age in the objective. Its source constraint is
still the complete weighted full-height constraint with allowance
d>0 and strict reference margin d-C_ref>=d/2.

For every feasible actual pair, stopped Dynkin gives

    int_0^T_* E F_I(t wedge tau_D)dt<=C_H,
    C_H<=A_hat T_*^2/2+d+o_stage.                   (C1)

The literal native classifier gives, for alpha m below its fixed
ceiling,

    J<=C_H/m+C T_*[e_alpha exp(C_1 m)
                      +e_alpha^(1+sigma)exp(C_2 m)].       (C2)

Choose a sufficiently small fixed c_*>0, set m=c_*/alpha, and
choose e_alpha=exp(-B/alpha), with fixed B larger than the two
displayed noise thresholds. At every finite alpha this is a
positive observation age. The classical source and output errors
are removed at that fixed age. Thus

    J_opt<=C alpha,
    0<=tau<=J_opt/(d-C_ref)<=C alpha.              (C3)

This is a property of this newly declared fine-overlap program.
It is not a bound for the multiplier of the older negative-current
selector. No lower bound for tau is asserted.

## 2. Uniform sublinear growth of the gauged data

Fix once and for all

    0<beta<min(1,sigma),

large enough to dominate the chosen coercive-field exponent and
all sufficiently small native alpha exponents. On bounded time
intervals write W_beta(z)=1+|x|^beta+|v|^beta.

The complete ZBU formulas imply, after making the classical errors
small,

    0<=alpha F_i,j(t,z)<=C(1+|z|)^(2alpha)
                                             +alpha P(t,z).   (C4)

The constant can be chosen independent of j. To check the cutoff
part, inside the approximation box W_j is controlled by the exact
native growth and its small approximation error. Outside that box
its bound M_j<=C(1+R_j)^alpha is at most C(1+|z|)^alpha. The
nonconstant E_j cutoff is supported where |z| is comparable to or
larger than R_j and satisfies the same estimate. The global anchor
barriers have the displayed small-power growth. Thus no factor
R_j^alpha is left at a fixed small receiving point.

Together with C3 this yields the uniform full-receiver bound

    0<=tau F_i,j(t,z)<=C W_beta(z).                (C5)

Set, as in GOC,

    psi_i=v_i-tau chi F_i,
    g_i=f_i+tau chi A_i-tau F_i,
    P_i=(U-ell)/2 int_A [delta_w^2 psi_i]_+nu(dw).

Here 0<=f_i<=1 and |A_i|<=A_hat+epsilon_stage on the live box.
Consequently

    |g_i(t,z)|<=C W_beta(z) on D_j,
    P_i>=0,                                      (C6)

with constants independent of U, j and small alpha. The costate
equation is exactly

    (partial_t+v.grad_x+L_ell)psi_i+g_i+P_i=0,      (C7)

with zero terminal value and true exterior value -tau chi F_i.
At each finite stage P_i is a bounded Borel function on the source
box, because the controlled annulus is finite. C7 is understood
in its backward mild sense; no classical regularity of v_i is used.

## 3. The constant baseline pays the positive curvature penalty

Let Z be the ADDITIVE kinetic stable process with row ell, started
at (t,z), and stop it at the true exit tau_D or T_*. Its subcritical
maximal moment satisfies

    E_(t,z) sup_(t<=s<=T_*) W_beta(Z_s)<=C W_beta(z).        (C8)

One elementary proof uses the stable maximal tail O(r^(-sigma))
for velocity, integrates that tail at exponent beta<sigma, and
uses X_s=x+(s-t)v+int_t^s L_r dr. Since beta<1, subadditivity
also gives the needed sum bounds. The same estimate pays a true
unbounded exit receiver and is independent of the source box.

GOC's exact mild representation against this baseline gives

    psi_i(t,z)= -E[tau chi(tau_D)F_i(tau_D,Z_tau_D)
                                      1_(tau_D<T_*)]
            +E int_t^(T_* wedge tau_D) [g_i+P_i](s,Z_s)ds.
                                                               (C9)

The general upper value bound from GOC is psi_i<=C(T_*-t), up to
the displayed structural A term. C5--8 therefore imply

    E_(t,z) int_t^(T_* wedge tau_D) P_i(s,Z_s)ds
                                      <=C W_beta(z).       (C10)

This is an actual additive-reference potential estimate for the
positive curvature penalty. Its origin is the global value
equation, not a guessed reference-action bound for the original
row. The negative true exit value in C9 is moved to the right
and paid by C8; it is not dropped with the wrong sign.

Choosing the constant row as an admissible control in GOC's
gauged value formula also gives psi_i>=-C W_beta. Together with
the upper bound and the prescribed exterior value,

    |psi_i(t,z)|<=C W_beta(z)                       (C11)

globally. On each fixed source compact its magnitude near T_*
is at most C_K(T_*-t), by the same subcritical moment calculation.

## 4. Explicit reference coverage gives a Lebesgue curvature estimate

Let K=[t_1,t_2] times a compact phase box, with
0<t_1<t_2<T_*. Start the baseline at time zero from one fixed
bounded phase point. There are a larger fixed box D_0 and c_K>0
such that its law killed on D_0 has density at least c_K on the
phase part of K for every time in [t_1,t_2]. This is a statement
about the constant additive reference only.

For completeness, choose a nonzero finite Gaussian jump subkernel
rho gamma_V(dw)<=ell nu(dw). Its complement is an independent
additive even Levy process. Restrict that residual path to an
event of bounded phase supremum; for a sufficiently large bound
its probability is positive uniformly over this finite time
interval. Require exactly two Gaussian jumps, one in each of two
disjoint time windows inside the elapsed interval. Conditional on
their times s_1<s_2, the output is

    V_t=v+residual_V+w_1+w_2,
    X_t=x+t v+residual_X+(t-s_1)w_1+(t-s_2)w_2.

The mark-to-output Jacobian has absolute determinant
(s_2-s_1)^d, bounded above and below on these windows. For all
bounded target outputs and bounded residual paths the required
Gaussian marks stay in a fixed bounded set, where both Gaussian
densities have a positive minimum. The complete path then stays
inside a larger fixed D_0. Integrating the positive clock event
and residual event proves the lower density uniformly. This
argument keeps the residual noise independent of the selected
Gaussian marks, as is valid for this additive baseline.

For every native box containing D_0, its killed baseline dominates
the same event. Apply this lower bound to the nonnegative P_i in
C10. It follows that

    (U-ell) int_K int_A [delta_w^2 psi_i(t,z)]_+nu(dw)dzdt
                                                   <=C_K. (C12)

This is genuine LEBESGUE source coverage. It is not the unsupported
promotion of a weighted native actual-law estimate to complete
fibres. The costate is defined at all starting sources, and C10
has just provided its reference budget.

## 5. Weak-limit velocity concavity is rigorous

Consider any sequence of these finite experiments with alpha_n->0,
U_n->infinity, expanding source boxes, and controlled annuli A_n
which eventually contain every fixed compact annulus away from
zero. Retain the native fine choice and ordered finite-stage errors
above. C11 gives a subsequence converging weakly star in L-infinity
on every compact to psi_infinity, with the same sublinear growth.

For every compact source K and every fixed finite mark annulus E,
C12 gives

    int_K int_E [delta_w^2 psi_n]_+nu ->0.          (C13)

Testing against nonnegative compact source/mark functions and
passing to the local weak limit yields

    delta_w^2 psi_infinity(t,x,v)<=0               (C14)

for almost every (t,x,v,w). Velocity convolution then yields a
smooth midpoint-concave representative; equivalently the velocity
Hessian is nonpositive as a distribution. Thus, for almost every
(t,x), psi_infinity is a concave function of v. A concave function
with a two-sided sublinear bound is constant: any nonzero supporting
slope would contradict the sublinear lower bound on an opposite
ray. Therefore

    psi_infinity(t,x,v)=a(t,x).                   (C15)

This is a weak-costate statement. It gives no convergence of
psi_n at a prescribed native anchor or under its changing
optimized occupation measure.

## 6. Transport and sublinear growth remove the spatial dependence

After another subsequence g_n has a local weak-star limit g with
|g(t,x,v)|<=C W_beta(x,v). Drop the nonnegative P_i from C7 to get

    (partial_t+v.grad_x+L_ell)psi_n+g_n<=0.

Pass to distributions on each fixed compact. The nonlocal tails
are legitimate because beta<sigma; L_ell of a compact velocity
test decays like |v|^(-d-sigma), and C11 gives a uniform integrable
tail. The limit C15 has L_ell a=0, so

    partial_t a+v.grad_x a+g(t,x,v)<=0.            (C16)

Fix a nonnegative smooth time-position test and average C16 with
a unit-mass smooth velocity bump centered at R e and of width
comparable to R, whose mean is exactly R e. Divide by R. Its
g term is O(R^(beta-1)), and its time derivative term is O(1/R).
Let R tend to infinity. This gives e.grad_x a<=0 in distributions.
Repeat with -e to obtain equality. Since beta<1,

    psi_infinity(t,x,v)=a(t)                      (C17)

on the connected full phase domain. This is the exact kinetic
transport step; no source inheritance for a separately chosen
convex envelope has been asserted.

The compact-velocity test in C16 also gives a distributional upper
bound on a'(t). Hence the bounded a has a local BV representative.
The uniform near-terminal bound following C11 gives a(T_*^-)=0.
No assertion about its value at the original initial anchors is
made by weak convergence alone.

## 7. Exact remaining obligation

C10--12 provide a source-preserving regularization estimate for
the GLOBAL dual costate, and C17 is a rigorous weak kinetic
rigidity consequence. They do not by themselves contradict the
native two-colour configuration. The first variations, multipliers,
native fields and optimized laws vary with the sequence. Weak
Lebesgue convergence does not transfer costate values or products
to those concentrating source measures.

A useful next step is a uniform value comparison or finite-operation
estimate linking the phase-flat weak costate to its actual initial
and receiving values, with the full running height and exit prices
retained. Fast symmetric controls may also create rare compensating
excursions, so a communication conclusion cannot be inferred simply
from their availability. The original unrestricted target remains
unresolved.
