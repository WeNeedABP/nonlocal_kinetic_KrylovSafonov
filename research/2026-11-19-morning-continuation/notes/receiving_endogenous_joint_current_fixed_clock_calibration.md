# Endogenous linked features do not give a generic combined fixed clock

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **EJC32**, version 1.
Status: static full-tail countercalibration, with ONE smooth bounded
original field and ONE common population. Independent audit requested.
The native sharp modulus, source/history and ZDH capacity premises are
NOT constructed. The native signed gate and the target remain open.

The distinction is essential. This note disproves a proposed estimate
from the actual Brier optimizer, bounded linked exponential features,
full physical receivers, and the observer alone. It does not disprove
that estimate when the original native equation and its same-history
resources are added.

## 1. Precise question and fixed row constants

Use d=1 and any fixed 0<sigma<2. Fix the STC soft exponent
`0<a<min(1,sigma)` and any fixed m>0. We will select ONE fixed
observer amplitude from a compact positive interval. Its normalized
age is one, its full Levy measure is M, its density is K, and its
vertical endpoint is b(w)nu(dw), with

    nu(dw)=|w|^(-1-sigma)dw.

Choose the base amplitude small enough that b(w)<=1/2. The original
comparison row is exactly k_*=1, so lambda=Lambda=1, and the widened
feedback row is allowed in [1/2,3/2]. These are the ECF constants for
this original row. Every small and outer physical mark is retained.

For a probability population mu and one smooth W with 0<=W<=1, put

    g_0=exp(-kappa W),  g_1=exp[-kappa(1-W)],
    P_i=K*(g_i mu), P=P_0+P_1,
    u=P_1/P, beta_0=u^2, beta_1=(1-u)^2,
    E=int P_0 P_1/P.                                (EJC1)

Thus `g_0 g_1=exp(-kappa)` at EVERY original point. There is no
independent receiving feature for a tag and no substituted decision.
The barrier in this static construction is zero. Define the complete
original-row product reserve

    Res=int mu(dz) sum_i int dy beta_i(y)K(y-z)g_i(z)
          int nu(dw) Phi[(K(y-z-D0w)/K(y-z))g_i(z+D0w)/g_i(z)],
    Phi(r)=r-1-log r.                               (EJC2)

Let `A_i(z)=int beta_i(y)K(y-z)dy`,
`H(z)=g_0(z)A_0(z)+g_1(z)A_1(z)`, and
`c(z,w)=delta_w^2 H(z)`. The FULL best possible current comparison
gain over the stated row interval is exactly

    Gain=sup_(1/2<=q<=3/2)
           (1/2)int mu(dz)int (q-1)c(z,w)nu(dw)
        =(1/4)int mu(dz)int |c(z,w)|nu(dw).           (EJC3)

The maximizing row is even. In particular any annular or regularized
actual feedback gain is no larger. Write D_M E for the genuine Brier
own-amplitude dissipation and E_b for its genuine vertical endpoint
regret, with the STC/ECF paired normalizations.

We construct a fixed K,m,b and a sequence of such (mu,W,kappa) with

    [Res+Gain+m D_M E-E_b]/E -> -infinity.           (EJC4)

After exact kinetic scaling the input populations lie in one fixed
compact phase box, and EJC4 becomes divergence of
`h[Res+Gain+(m/h)D_(M_h)E-E_(b_h)]/E`. Therefore a generic structural
lower bound `-C E/h` cannot be obtained from just the static properties
listed above. No actual native law is asserted for these populations.

## 2. Exact inputs and the shifted rare-prior experiment

The complete sources read at this use point are:

- STC32, `alternative_soft_tempered_causal_log_kernel.md`,
  `b6bc8cd06a7b3428bcdbbf7f2278c0a88e8d29ce`;
- SBC32, `alternative_soft_endpoint_brier_clock_calibration.md`,
  `9452ce0c485fbc8b9e25409b83e4ab1e8c1cdd1c`;
- OAC32, `native_own_amplitude_endpoint_comparison_calibration.md`,
  `59b177240a99ab66b44aa179abd97c577d1784e0`;
- ECF32, `receiving_endogenous_exponential_full_curvature_feedback.md`,
  `3a84d5367bb3d220339101375361627eabb25540`.

Fix t0>0 small enough that 2t0<=1/2. For tau in [1,2], use OAC's
actual convolution semigroup with Levy measure tau N_m, where

    N_m=t0 int_0^1 s^m exp[-|w|^a/s^(a/sigma)]
                       delta_((s-1)w,w)nu(dw)ds.    (EJC5)

The endpoint is `tau t0 exp(-|w|^a)nu(dw)`. OAC proves, uniformly on
this compact amplitude interval,

    sup_x K_tau(x,v)<=C g(v),
    int K_tau(x,v)dx<=C h(v),
    c g(R)<=K_tau(0,R)<=C g(R),
    g(v)=(1+|v|)^(-2-sigma)exp(-|v|^a),
    h(v)=(1+|v|)^(-1-sigma)exp(-|v|^a).             (EJC6)

These are full density bounds with the same exponential coefficient,
not one-jump replacements. The fixed-order relative derivatives and
local comparison constants are also uniform in tau.

Choose C_*>2, set epsilon_R=g(R), and put the ideal color priors on
THREE DISTINCT SPATIAL FIBERS:

    nu_0,R=(1/2)delta_(0,0),
    nu_1,R=(1/2)[epsilon_R delta_(1,R)
                     +(1-epsilon_R)delta_(2,C_*R)]. (EJC7)

Both ideal color masses are exactly one half. The spatial offsets
one and two are fixed. This harmless change from OAC's coincident
spatial fibers is crucial for constructing ONE receiving field below.

Here are the full reasons OAC's posterior estimates survive the change.
On a fixed small output ball about (0,R), K_tau(y) is comparable to
epsilon_R by EJC6 and local relative comparison. The rare component
is epsilon_R times K_tau near (-1,0), a fixed strictly positive
quantity uniformly in tau. The far main component is at most
`C g((C_*-1)R)`, negligible relative to epsilon_R. Thus the actual
ideal posterior stays in a fixed compact subinterval of (0,1) there.
Near output zero its color-one posterior tends uniformly to zero.
The same vertical endpoint marks |w-R|<c consequently give
`D_b>=c R epsilon_R`. The risk upper bound uses the rare mass and
the far-main overlap; the latter is bounded by the same velocity-
marginal tail integral as OAC, regardless of its fixed x offset.
The ambiguity ball gives the risk lower bound. Hence

    c epsilon_R<=E_R(tau)<=C epsilon_R,
    D_(tau B0)E_R(tau)>=c R epsilon_R               (EJC8)

uniformly for tau in [1,2], with B0 the endpoint at amplitude one.

The priors EJC7 do not depend on tau. Therefore the SAME-PRIOR
amplitude identity, with all marks present, is still

    partial_tau E_R(tau)=D_(N_m)E_R(tau)>=0,
    int_1^2 D_(N_m)E_R(tau)d tau<=C epsilon_R.       (EJC9)

Take R_n=2^(2n). The summable Chebyshev bounds in OAC show that for
almost every ONE fixed tau in [1,2], all sufficiently large n satisfy

    D_(N_m)E_(R_n)(tau)<=R_n^(1/2)epsilon_(R_n).    (EJC10)

Fix one such tau once and for all. This fixes K=K_tau, M=tau N_m,
b and all kernel constants for the rest of the construction. In
particular m is not changed along the countersequence.

## 3. The actual endogenous posterior, including its opposite feature

Set `mu_R=nu_0,R+nu_1,R`. At its three atoms assign W=0 on the
color-zero atom and W=1 on the two color-one atoms. Let
`delta=exp(-kappa)`. The actual feature input measures are then

    g_0 mu_R=nu_0,R+delta nu_1,R,
    g_1 mu_R=nu_1,R+delta nu_0,R.                    (EJC11)

These are not declared equal to the ideal priors: the opposite
feature is present exactly. If P_i^0 denotes the ideal convolution,
the actual posterior satisfies

    P_0^delta=P_0^0+delta P_1^0,
    P_1^delta=P_1^0+delta P_0^0,
    u_delta=[delta+(1-delta)u_0]/(1+delta).           (EJC12)

For `r_delta=(1-delta)^2/(1+delta)`, direct algebra gives

    E_delta=r_delta E_R+delta/(1+delta),
    D_J E_delta=r_delta D_J E_R                    (EJC13)

for EVERY fixed translation-invariant symmetric Levy generator J.
The second identity follows directly from the exact Brier square
formula: total density is multiplied by 1+delta and every posterior
difference by (1-delta)/(1+delta). It applies simultaneously to the
true endpoint and the full own-amplitude generator. No posterior is
held fixed while a different population is inserted.

In what follows every beta, A_i and receiving field is constructed
from this ACTUAL delta-posterior. Choosing delta sufficiently small
at each finite R makes E_delta comparable to epsilon_R. There is
no circularity: its posterior depends only on the three prescribed
source values, and the receiving construction preserves those values.

## 4. A bounded smooth receiving field on each full fiber

Index the three atoms by j, with position x_j, velocity v_j, source
mass p_j, and prescribed own index I_j in {0,1}. For this actual
posterior define

    A_j(v)=int beta_(I_j)(y)K(y-(x_j,v))dy,
    a_j=A_j(v_j)>0,
    S_j(w)=A_j(v_j+w)+A_j(v_j-w).                   (EJC14)

Since 0<beta_i<1 and K is a probability density,

    0<A_j(v)<=1,   0<a_j<=1,   S_j(w)<=2.            (EJC15)

The kernel's relative derivatives imply
`|D_v^l A_j|<=C_l A_j`, with constants independent of the prior,
R, delta and j. The same relative bounds hold for S_j. In particular
all fixed derivatives of log S_j are uniformly bounded.

Choose ONE smooth function chi with

    chi(s)=0 for s<=0, chi(s)=s for s>=1,
    0<=chi(s)<=max(s,0),

and bounded derivatives of every positive order. For example take
chi(s)=s times a smooth cutoff from zero to one on [0,1]. Put

    Y_j(w)=chi(log[S_j(w)/(2a_j)]).                  (EJC16)

It is a smooth nonnegative EVEN function with Y_j(0)=0. Crucially,
it is GLOBALLY bounded, with no tail truncation:

    0<=Y_j(w)<=log(1/a_j).                          (EJC17)

Its positive-order derivatives are bounded by constants depending
only on the kernel and chi. At zero, symmetry gives
`Y_j(w)<=C|w|^2` for |w|<=1. STC's global translation moderation,
integrated against the same positive beta_i, also gives

    Y_j(w)<=C(1+|w|^a) for |w|>1,
    int Y_j(w)nu(dw)<=C.                           (EJC18)

These bounds are independent of how small a_j is. The growth bound
in EJC18 is used for uniform full-mark integrals, while EJC17 is
used to keep the original field globally bounded.

Choose kappa large enough that

    kappa>2 max_j log(1/a_j),

and prescribe the COMPLETE original velocity fiber by

    W(x_j,v_j+w)=Y_j(w)/kappa          if I_j=0,
    W(x_j,v_j+w)=1-Y_j(w)/kappa        if I_j=1.      (EJC19)

All prescribed values lie in [0,1], are smooth, and retain the exact
source values. Because the three x_j are distinct, extend them to
ONE globally smooth bounded W by smooth disjoint x cutoffs equal to
one near x_j, with the constant value 1/2 on the remaining region.
This is a convex interpolation of [0,1]-valued fiber functions.
Every physical velocity receiver from an atom stays on its SAME
original fiber, so EJC19 defines all small and outer receiving values
used in the current. No independent feature or per-mark choice is
substituted after the field is defined.

The own source feature equals one and its receiving feature is
exp(-Y_j(w)). The opposite source feature equals delta and its
receiving feature is EXACTLY delta exp(Y_j(w)). This last component
is retained in the estimates below.

Although a_j depends on delta, the choice of kappa is legitimate:
for each fixed R, as kappa tends to infinity the actual posterior
converges to its ideal positive posterior, and every a_j converges
to a strictly positive number. Thus EJC17's requirement and every
small-contamination requirement below hold for all sufficiently
large kappa. The subsequent field construction does not alter that
posterior because Y_j(0)=0.

## 5. The FULL physical reserve and best gain are at most C E

First consider the own feature at atom j. Its paired backprojected
current curvature is

    C_j^own(w)=exp[-Y_j(w)]S_j(w)-2a_j.

When log[S_j/(2a_j)]>=1 this is exactly zero. When that logarithm
is nonpositive, its absolute value is at most 2a_j. In the remaining
transition region it is bounded by a fixed multiple of a_j. Near
zero the relative second derivative and evenness give the sharper
quadratic bound. Consequently

    |C_j^own(w)|<=C a_j min(|w|^2,1).               (EJC20)

Let

    L_j(w)=int beta_(I_j)(y)K(y-z_j)
       log[K(y-z_j-D0w)K(y-z_j+D0w)/K(y-z_j)^2]dy.

Expanding Phi in the exact paired own reserve gives

    Res_j^own=(p_j/2)int
       [C_j^own(w)+2a_j Y_j(w)-L_j(w)]nu(dw).       (EJC21)

This is an identity, with no receiving minimization left implicit.
The full paired logarithmic kernel bound from STC is bounded by
`C|w|^2` near zero and `C|w|^a` outside. Since a<sigma, its integral
is finite and bounds `int|L_j|nu<=C a_j`. Equations EJC18 and EJC20
then prove

    0<=Res_j^own<=C p_j a_j.                        (EJC22)

For the opposite feature, let A_j^opp(v) be its true backprojection.
It is at most one and has the same relative derivative bounds.
Its receiving product is
`delta exp(Y_j(w)) A_j^opp(v_j+w)`. EJC17 and the derivative bounds
give the full paired curvature estimate

    |C_j^opp(w)|<=C(delta/a_j)min(|w|^2,1).          (EJC23)

For its Phi expansion the logarithmic feature ratio is +Y_j. Its
paired reserve is

    (p_j delta/2)int
       [exp(Y_j)(A_j^opp(v_j+w)+A_j^opp(v_j-w))
          -2A_j^opp(v_j)-L_j^opp(w)
          -2A_j^opp(v_j)Y_j(w)]nu.

Drop the last, nonpositive term for an upper bound. The first paired
difference is bounded as in EJC23; the paired logarithmic kernel
term is integrable with bound C A_j^opp(v_j). Thus

    0<=Res_j^opp<=C p_j delta/a_j.                   (EJC24)

Every integral in EJC20--24 is over the full original stable measure.
Small-mark cancellation follows from the actual smooth field, while
the bounded fiber values and a<sigma pay all outer tails.

By the homogeneous Brier first-variation identity,

    sum_j p_j a_j<=sum_j p_j sum_i g_i(z_j)A_i(z_j)
                                  =E_delta.        (EJC25)

Choose kappa, separately at each fixed R, still larger if necessary
so that

    delta sum_j p_j/a_j<=epsilon_R,  delta<=epsilon_R^2. (EJC26)

This is possible by the positive limiting a_j noted above. Summing
EJC20--26 proves, with a constant independent of R and kappa,

    Res+Gain<=C E_delta.                            (EJC27)

In particular EJC27 controls the FULL best row gain, not merely the
smaller lambda|c|/4 lower bound when different original rows are
present. Here lambda=Lambda=k_*=1, so the exact range is symmetric
and EJC3 is the complete optimum.

## 6. Divergence of the actual combined deficit

For the fixed kernel selected in Section 2, take the sequence R_n and
choose kappa_n as in EJC17 and EJC26. Equations EJC8, EJC10 and
EJC13 imply on the ACTUAL endogenous population

    E_delta <=C epsilon_R,
    E_b >=c R epsilon_R,
    m D_M E_delta <=C_m R^(1/2)epsilon_R.            (EJC28)

The harmless factor r_delta tends to one. Combining EJC27--28,

    Res+Gain+m D_M E_delta-E_b
       <=[C+C_m R^(1/2)-cR]epsilon_R
       <=-(c/2)R epsilon_R                         (EJC29)

for all sufficiently large members of the sequence. The risk is
also bounded below by c epsilon_R. Thus EJC4 follows. This conclusion
already uses one common mu, one globally smooth bounded W, both exact
linked exponential features, the true optimized Brier decision, the
full actual own-amplitude term, the full endpoint, and the entire
best original-row comparison gain.

For fixed theta>0 one may write alpha_n=theta/kappa_n. This merely
expresses the exponential parameter in native notation; it does not
assert that W_n is a native sharp-profile sequence.

## 7. Physical scaling and the remaining native distinction

With normalized c=1, take h_R=R^(-sigma) and apply the exact kinetic
map `S_h=diag(h^(1+1/sigma),h^(1/sigma))` to both the input population
and the smooth original field. Its three support points become

    (0,0), (R^(-1-sigma),1), (2R^(-1-sigma),C_*).

They lie in one fixed compact phase box and retain distinct spatial
fibers for each finite R. Risk has no determinant factor. Full
physical stable reserve and gain, the endpoint, and the current's
coefficient (m/h) times own-amplitude dissipation all acquire the
same factor h^(-1). Therefore the scaled ratio claimed in Section 1
also diverges negatively. No physical or observer tail is deleted by
this change of variables.

What has NOT been supplied is just as specific. There is no actual
Markov history generating these populations, no proof of the native
unit sharp modulus, no original drift/source passage on a time strip,
and no ZDH ordinary-time convex-capacity or receiving-height ledger.
The field has zero own-feature debit at the three isolated source
atoms, but that instantaneous property is not a zero-birth native
history. In particular one cannot infer that its original backward
PDE tangent preserves 0<=W<=1 at future times. Adding the real native
barrier/source work is not the same operation as adding a constant
to both exponents.

The resulting research consequence is narrow but stronger than SBC or
OAC alone: neither an isolated endpoint estimate nor a generic
combined `-C E/h` estimate follows from optimizer and linked-feature
algebra. Any successful ZDH/ECF signed comparison must use additional
ORIGINAL native history or sharp geometry in a substantive way. The
source-preserving history gate remains the next mathematical task.
