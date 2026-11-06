# Stochastic centers pay quadratic variation, but terminal overlap is not automatic

Date: 2026-10-26. Author: `/root/alternative_analysis/flatness_independent`.
Status: auxiliary finite-step comparison and scoped control diagnostic;
author checked, independent audit requested. No derivative-free flatness
or target Holder theorem is claimed.

Provenance: the root suggested using center semiconvexity to replace
turning variation by quadratic variation. The finite-step Jensen proof
below was derived by this author. `/root/alternative_analysis` supplied
the stronger final-interval grid quantization diagnostic in SCC4; this
author checked its signs, multidimensional constants and overlap bound.
Inputs are the audited fixed-center envelopes and cone calibration FCS.

## SCC1. Exact center Jensen inequalities

Let

    U(t,x,c)=sup_v[f(t,x,v)-kappa|v-c|^2],
    L(t,x,c)=inf_v[f(t,x,v)+kappa|v-c|^2],

on the same admitted compact velocity domain. Assume uniform velocity
oscillation <=epsilon, rho=sqrt(epsilon/kappa) sufficiently small,
and centers in a fixed convex interior ball. FCS gives the structural
contact bound B_kappa and |U-g|,|L-g|<=epsilon, where g=f(t,x,0).

The functions U+kappa|c|^2 and -L+kappa|c|^2 are convex in c. Therefore,
for any integrable center increment D with conditional mean zero and
with c+D in the admitted ball,

    U(t,x,c)<=E[U(t,x,c+D)]+kappa E|D|^2,
    L(t,x,c)>=E[L(t,x,c+D)]-kappa E|D|^2.              (SCC1.1)

The expectation can be conditional on an arbitrary past record that
fixes (t,x,c). This is ordinary convex Jensen, with no differentiation
of the envelope or stochastic chain rule for a nonsmooth function.

## SCC2. A rigorous finite-step stochastic-center comparison

Partition a backward duration T into N equal steps delta=T/N. Let
C_0=c and let C_(j+1)=C_j+D_j be a martingale in the admitted center
ball. The conditional law of D_j may depend on the past, but its mean
must be zero after the next spatial control has been chosen. Define

    X_(j+1)=X_j-delta C_j+delta u_j,   |u_j|<=rho,       (SCC2.1)

where u_j is chosen before D_j using the available past. Keep the
whole comparison inside the original time/space domain. One convenient
center is a bounded symmetric random walk, frozen when it approaches
the boundary closely enough that the next jump might leave the ball.
Its next increment remains mean zero and its entire path stays admitted.

For one step, fixed-center cone comparison gives

    U(t_j,X_j,C_j)
       <=max_(|u|<=rho) U(t_j-delta,X_j-delta C_j+delta u,C_j)
                                                    +B_kappa delta.

Choose an arbitrarily accurate maximizer before drawing D_j, then use
(SCC1.1) at that selected spatial endpoint. Iteration and conditional
expectation prove

    U(t,x,c)<=sup_(adapted u_j)
       E[U(t-T,X_N,C_N)+kappa sum_(j<N)|D_j|^2]
                                                    +B_kappa T. (SCC2.2)

This joint objective remains correct if the center rule depends on
the past controls. The analogous lower inequality is

    L(t,x,c)>=inf_(adapted u_j)
       E[L(t-T,X_N,C_N)-kappa sum_(j<N)|D_j|^2]
                                                    -B_kappa T. (SCC2.3)

Finite-grid approximate maximizers/minimizers make the choices Borel;
their total approximation error can be sent to zero. No continuous
feedback SDE or stochastic viscosity representation theorem is needed
for these finite-N inequalities. Every spatial step is the existing
original cone comparison; only the CENTER Jensen move is artificial.

For a common center rule with quadratic-variation bound Q, replacement
by g gives

    g(t,x)<=sup_u E g(t-T,X_N)+2epsilon+B_kappa T+kappa Q,
    g(t,x)>=inf_u E g(t-T,X_N)-2epsilon-B_kappa T-kappa Q. (SCC2.4)

The center cost is genuinely quadratic variation, not total turning.
For an ordinary martingale center it also equals
E|C_N-C_0|^2. It does not grow merely because the number of steps grows.

## SCC3. The corresponding valid viscosity inequalities

At a joint smooth upper test for U, semiconvexity implies
D_cc^2(test)>=-2kappa I. Combining this with its fixed-center cone
inequality gives, for every nu>=0,

    U_t+c dot U_x-rho|U_x|-nu Delta_c U
                                       <=B_kappa+2d kappa nu. (SCC3.1)

At a joint lower test for L, semiconcavity gives D_cc^2(test)<=2kappa I,
and therefore

    L_t+c dot L_x+rho|L_x|-nu Delta_c L
                                       >=-B_kappa-2d kappa nu. (SCC3.2)

These viscosity inequalities are exact consequences of the contacts.
They suggest a center Brownian motion dC=sqrt(2nu)dB and backward
spatial velocity -C+u, |u|<=rho. The cost 2d kappa nu T agrees with
kappa times its expected quadratic variation. Equations (SCC2.2)--(SCC2.4)
are the independently justified discrete comparison; no unproved
continuous-time representation is silently needed for them.

The stronger mixed center-gradient Hamiltonian from FCM also remains
available. Passing to (SCC3.1)--(SCC3.2) discards that gradient coupling
and permits arbitrary adapted controls in the spatial rho-ball. The
following diagnostic concerns precisely this relaxed control class.

## SCC4. Brownian-center noise does not force uniform terminal overlap

Consider the relaxed dynamics

    dC_s=sqrt(2nu)dB_s,   dX_s=(-C_s+u_s)ds,
    |u_s|<=rho,                                         (SCC4.1)

with rho,nu>0. One may stop/freeze C at an admitted center boundary;
its conditional quadratic-variation bound only becomes smaller.
Fix a terminal T and a short last interval of length Delta. At its
beginning observe (X_0,C_0)=(X_(T-Delta),C_(T-Delta)). Choose a lattice
G_0=ell Z^d, with ell sqrt(d)<=rho Delta, and let G be a nearest
lattice point to X_0-Delta C_0. Resolve ties by a fixed Borel rule.
Then

    |(G-X_0)/Delta+C_0|<=rho/2.

On the last interval use the causal bounded control

    u_s=projection_(B_rho)[(G-X_0)/Delta+C_s].          (SCC4.2)

It uses only the stored beginning-of-interval record and current center;
it does not use future Brownian increments. On the event

    E={sup_(T-Delta<=s<=T)|C_s-C_0|<=rho/2},

the projection is inactive. Hence dX_s/ds=(G-X_0)/Delta throughout
that interval and X_T=G EXACTLY. The conditional maximal inequality
gives, uniformly in the starting record,

    P(E^c|F_(T-Delta))<=C_d nu Delta/rho^2=:eta.        (SCC4.3)

Use instead the disjoint shifted lattice
G_1=ell Z^d+(ell/2)e_1 for a second control. Its terminal law has mass
at least 1-eta on G_1, while the first has mass at least 1-eta on G_0.
For their maximal common submeasure m,

    m(total)<=mu_0(G_0^c)+mu_1(G_0)<=2eta.             (SCC4.4)

Thus the common terminal mass can be made arbitrarily small, for ANY
fixed rho>0 and nu>0, by decreasing Delta and the lattice spacing.
The construction works in every dimension, on arbitrary starting laws,
and uses admissible bounded adapted spatial controls. If an interior
spatial domain is needed, choose Delta small compared with its margin;
all last-interval displacements are bounded by the center bound plus
rho times Delta.

This does NOT claim that these controls are generated by one original
kinetic solution's exact center-gradient feedback. It also does not
rule out an occupation-time comparison or the scalar crossing proof.
It shows that a uniform terminal common-part theorem for the relaxed
controlled integrated-Brownian family is false. Treating its center
noise as automatic Gaussian smoothing would therefore leave a real gap.

## SCC5. What is proved and what remains

Stochastic center motion can indeed be charged by kappa times quadratic
variation. This removes the logarithmic TURNING charge at the level of
the comparison inequality. It replaces that difficulty by a different
one: obtaining a useful common observation for the terminal or
time-visible occupation of upper/lower calibrated evolutions.

The arbitrary-control terminal-overlap statement that would most
directly close (SCC2.4) is refuted by SCC4. A successful continuation
must retain additional exact center-gradient compatibility, use a
different observation such as carefully paid occupation time, or prove
another comparison mechanism. No generic kinetic Harnack estimate is
being assumed as the missing step, and the all-dimensional flatness
question remains open.
