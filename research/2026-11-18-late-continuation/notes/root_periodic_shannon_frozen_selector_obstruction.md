# A negative full periodic Shannon current for the exact folded selector

Date: 2026-11-18 UTC. Author: `/root`.
Identifier: **SHC31**, version 2.
Status: proved frozen-source calibration; independent audit requested.
This does not supply the macroscopic native history or a target counterexample.

The Brier obstruction NGC31 does not by itself prove a Shannon
obstruction. This note supplies the latter for the EXACT periodized
full-stable observer in PES31. The whole output/full-mark Shannon
current is strictly negative at one actual product birth and one
finite fixed contrast. The smooth transported calibration field is not asserted to solve the
original kinetic equation; its exact selected row and local drift
inequalities are imposed at the birth. The exact folded selector realizes that row;
all local native work and every fixed linear/exponential native reserve
tend to zero. The raw spatial decoder has zero material derivative on
these birth slices. Thus the new common true logit does not authorize
an instantaneous coercivity theorem. An actual-history argument remains
necessary.

## 1. Precise ancestry and the unchanged observer

The construction adapts NGC31 v1,
`native_full_output_selector_snapshot_obstruction.md`, blob
`3dcf64a90d5c76ea2d2901f02f65e3953930d6be`. That source establishes
the Brier version and the local/global distinction; those claims are
not relabeled as Shannon results. The new observer is FSO31 v3,
blob `886f185b8dce8a461e410146edb7e2fae466f03c`, periodized exactly
as in PES31 v1, blob `210c6c8c7e9a2eee279b6496916faa87397e9b4e`.
The original CPB v2 selector is
`9c264371414cff9e6206dfe9c9abb6c36147c00d`.

Fix scalar d=1 and ANY `0<sigma<2`. Set observation age r=1,
original lower ellipticity parameter lambda=1, and observer intensity
`a=1/16`. The original physical selector will have lower row 1/2,
so this observer copy has at most one eighth of that lower row.
Choose a finite period P exceeding the structural PES threshold and
also exceeding 2L_0 for some fixed L_0>0. The period is held fixed.
Only the independent output is reduced modulo P; no physical state,
coefficient, source velocity, or mark is periodized.

Let the full stable observer noise be

    (B,A)=(integral_0^1 u dL_u, L_1),

where L has Levy measure `a |w|^(-1-sigma)dw`. Independently let V
have a centered Gaussian density rho of variance tau^2>0. Write

                     Z=B-A,       U=V+A.

The torus variables `(Z mod P,U mod P)` have a smooth strictly
positive density k_P(s,eta). This follows directly from the full
stable positive smooth density, independent Gaussian convolution,
and PES's positive periodization. Its physical coordinates are
`s=y_x-y_v mod P`, `eta=y_v mod P`; this is an invertible integer
linear map of the output torus.

## 2. A nonconstant velocity posterior without a finite-variance assumption

For real xi,eta the exact joint characteristic function is

    E exp(i xi Z+i eta U)
      =exp(-tau^2 eta^2/2)
         exp[-a c_sigma integral_0^1 |(u-1)xi+eta|^sigma du],

    c_sigma=integral_R (1-cos w)|w|^(-1-sigma)dw>0.       (SHC1)

All integrals are finite for 0<sigma<2. Put k=2pi/P. The torus
Fourier coefficient at (1,1) has stable exponent
`a c_sigma |k|^sigma/(1+sigma)`. The product of the coefficients
at (1,0) and (0,1) has stable exponent
`a c_sigma |k|^sigma[(1+sigma)^(-1)+1]`, with the SAME Gaussian
factor. They differ. Consequently Z mod P and U mod P are not
independent. This replaces NGC's finite-covariance argument, which
would not be valid for the full stable observer.

There is therefore some `L in [L_0,P)` for which

                   k_P(s-L,eta)/k_P(s,eta)                (SHC2)

depends on eta. Indeed, if this ratio were independent of eta for
every such L, the conditional eta-density given s would be invariant
under each of those shifts. Their differences contain an interval
about zero, hence generate every torus translation. Smooth positivity
would then make the conditional density independent of s, contradicting
SHC1. Fix one such L once and for all.

Use the genuine equal tagged product birth

    mu_0(dx,dv)=(1/2) delta_0(dx) rho(v)dv,
    mu_1(dx,dv)=(1/2) delta_L(dx) rho(v)dv.              (SHC3)

The periodic observed populations, in the (s,eta) coordinates, are
`P_0=k_P(s,eta)/2` and `P_1=k_P(s-L,eta)/2`. Put P=P_0+P_1
and u=P_1/P. The posterior is not invariant under the physical
output direction `D_1w=(w,w)`, which changes eta while fixing s.

Both populations have positive minima on the fixed output torus.
Thus the TRUE Shannon scores

    beta_0=-log(1-u),       beta_1=-log u

are bounded smooth functions, with bounded derivatives of each fixed
order. There is no artificial label noise.

## 3. Bounded backprojections force a negative-curvature part

Let K be the SAME periodic full-stable observer density at age one.
For `x_0=0,x_1=L` define

    B_i(v)=integral_(torus) K(y-(x_i+v,v)) beta_i(y)dy.
                                                               (SHC4)

Each B_i is bounded, smooth, and P-periodic in v. Pair all full
physical marks, writing `delta_w^2 B_i(v)=B_i(v+w)+B_i(v-w)-2B_i(v)`
and `nu(dw)=|w|^(-1-sigma)dw`. Define

    D=(1/2) sum_i integral dmu_i integral delta_w^2 B_i(v) nu(dw),
    A_abs=(1/2) sum_i integral dmu_i integral |delta_w^2 B_i(v)|nu(dw),
    N_-=(1/2) sum_i integral dmu_i integral (-delta_w^2 B_i(v))_+nu(dw).
                                                               (SHC5)

All these quantities are finite: at small marks use the bounded
second derivatives; at large marks use bounded score values. Exact
translation-invariant Shannon algebra gives

    D=integral integral P(y)
              KL(Ber(u(y)) || Ber(u(y+D_1w)))dy nu(dw)>0,
    A_abs=D+2N_-.                                       (SHC6)

For clarity, the first identity follows by summing
`P_i(y)[beta_i(y+D_1w)-beta_i(y)]` over the two tags; the sum is
precisely P(y) times the displayed KL divergence. The paired formula
SHC5 equals that unpaired integral because the mark law is even.
Strict positivity follows from the noninvariance proved in Section 2.

Moreover `N_->0`. Otherwise positivity of rho and of the full mark
density, together with continuity, would imply
`delta_w^2 B_i(v)>=0` at every v,w for both tags. Each B_i would
be midpoint-convex and hence convex, then constant because bounded.
This contradicts D>0. This argument uses the full output score,
not a selected adverse output patch.

## 4. One finite fixed contrast and its exact folded realization

Choose ONE finite Lambda large enough that

                         (1/2)D-Lambda N_-<0.            (SHC7)

It depends only on the fixed construction, not on alpha below. Put
`r_0(w)=min(w^2,1)` and `psi(t)=t/sqrt(1+t^2)`. At the two source
slices set

    q_M(x_i,v,w)=(Lambda+1)/2
        -(Lambda/2) psi(M delta_w^2 B_i(v)/r_0(w)).       (SHC8)

This is an even row in `[1/2,Lambda+1/2]`. On the FULL output and
FULL mark integral, dominated convergence as M tends to infinity gives

    J_(q_M):=(1/2) sum_i integral dmu_i integral
                         q_M delta_w^2 B_i nu
      -> ((Lambda+1)/2)D-(Lambda/2)A_abs
       =(1/2)D-Lambda N_-<0.                            (SHC9)

Fix one finite M with `J_(q_M)<=-c_*<0`.

Take a smooth cutoff chi, equal to zero near x=0 and one near x=L,
with values in [0,1]. For a fixed C>=1 and sufficiently small alpha
define ONE smooth bounded global field

    W_alpha(t,x,v)
       =[1-chi(x-tv)] alpha^2[C+M B_0(v)]
         +chi(x-tv){1-alpha^2[C+M B_1(v)]}.              (SHC10)

Since both scores are nonnegative and bounded, `0<W_alpha<1`.
Its material derivative `T W_alpha=(partial_t+v partial_x)W_alpha`
is EXACTLY zero everywhere. At t=0 and x=x_i, every true velocity
receiver remains on that same flat spatial branch, and

    H_alpha=min(W_alpha,1-W_alpha)
                         =alpha^2[C+M B_i(v)].           (SHC11)

Consequently the EXACT CPB folded selector

    q_alpha(t,z,w)=(Lambda+1)/2
       -(Lambda/2) psi(delta_w^2 H_alpha(t,z)
                         /[alpha^2(1+t)^(-2)r_0(w)])    (SHC12)

agrees with q_M on both birth slices. It is one common physical row,
not a row chosen after observing the immutable tag. A smooth fold
regularization in the remote gray band leaves these slices and all
their velocity receivers unchanged. No source-receiver symmetry is
assumed or manufactured.

## 5. Local native work, material tests and reserve costs

At the actual birth, uniformly in v on each source slice,

    |W_alpha-i|<=C_M alpha^2,
    A_(W_alpha)=integral |delta_w^2 W_alpha|nu<=C_M alpha^2,
    integral q_alpha |Delta_w W_alpha|^2 nu<=C_M alpha^4,
    T W_alpha=0.                                       (SHC13)

All marks are included. The bounded compact-velocity raw decoder
g_alpha from RSD has the same O(alpha^2) bit error there. Since chi
is flat near the two x_i at t=0, both its time and spatial derivatives
vanish there, including after compact velocity averaging. Thus

                       T g_alpha(0,x_i,v)=0             (SHC14)

for every v. Any common true logit material test at this birth is
therefore zero. This is an instantaneous assertion, not a bound on
the entire future integral in PES10.

If a strict nonnegative local native reserve is desired, on
`0<=t<=H_0` put

    F_alpha=H_alpha+alpha^2 C_0(H_0-t).                  (SHC15)

Choose C_0 after the fixed observer and selector constants. Then
F_alpha is globally nonnegative and, on both birth slices,

    B_(q_alpha) F_alpha<=-c A_(W_alpha),
    |B_(q_alpha)F_alpha|<=C alpha^2,
    E F_alpha(0)<=C alpha^2.                            (SHC16)

There is no fold-corner contribution on these birth slices. For each
fixed theta>0 the exponential `h_alpha=exp(-theta F_alpha/alpha)`
has, there, full curvature source O(theta alpha) and full jump
convexity source O(theta^2 alpha^2). This follows from SHC13 and
`|Delta F_alpha|<=C alpha^2 min(|w|,1)`: the exponential remainder
is quadratic with a uniformly bounded finite-stage exponential factor.
Thus the instantaneous linear NLA reserve, and every fixed bounded
exponential correction of the type `epsilon(1-h_alpha)`, vanish as
alpha tends to zero. A logarithmic far-range barrier can instead be
added exactly as in NGC12--14 if that additional frozen convention
is required; its Gaussian-prior averages have the same vanishing
orders. No fixed-future strict source is claimed in either version.

## 6. The exact PES Shannon current stays negative

For the unweighted immutable-tag prior SHC3 the physical Shannon
current is exactly J_(q_M), independently of alpha. Its full-stable
observer copy debit is `D_copy=aD>=0`, because its exact age generator
is the constant row a. Thus the entire frozen PES current is

                 X_log+D_q-D_copy=J_(q_M)-aD<-c_*.     (SHC17)

The physical production obeys `D_q>0` and `D_copy<=D_q/8`, exactly
as in PES. In particular even the sufficient lower-current expression
satisfies

                  X_log+(7/8)D_q
                    =J_(q_M)-(1/8)D_q<-c_*.            (SHC18)

Replacing the immutable bit by g_alpha changes X_log by O(alpha^2)
at this fixed positive age and finite period: use the same paired
bounded score derivatives and full-tail estimate as PES11. Adding
the local NLA or any fixed bounded exponential native reserve changes
the current by a term tending to zero. The strict negativity persists.

This proves failure of a UNIVERSAL INSTANTANEOUS sign theorem for
the periodic true Shannon current, even with its actual folded row,
full native local source, exact common material test and full mark
production. It does not refute PES15, NLA11, or a nonlinear-reserve
history gate: those require one macroscopic original-law evolution
whose native errors and work stay small throughout. SHC10 produces
future curvature where its transported spatial transition is sampled;
no such small-work continuation is supplied by the frozen construction.
Section 7 below proves that the unchanged transported template cannot
have one under the stated actual-stop hypothesis. The original target
remains open.


## 7. The transported Shannon template provably cannot keep small work for a fixed future

This is a direct application of the already proved FHR31 v1,
`alternative_forecast_receiving_record_history_obstruction.md`,
blob `d6a8bbb834c7aa901b4dc058dcfe8e0b396f942d`. Its full proof was
reread. The result is not presented as a new first-record theorem.

For the present SHC field, all that proof needs holds exactly:

    0<W_alpha<1,       T W_alpha=0,
    sup_(t,x,v)|W_alpha(t,x,v)-chi(x-tv)|<=C_M alpha^2,
    E_i|W_alpha(0,Z_0)-i|<=C_M alpha^2.                  (SHC19)

The backprojections are bounded, so the displayed uniform receiving
value estimate includes EVERY true velocity receiver. Gaussian initial
velocities cause no loss: the forecast coordinate X_t-tV_t begins at
X_0, and its complete jump maximal estimate does not involve V_0.

Let the two actual continuations have the same fixed even row bounds
as above (or any fixed bounds q_0,q_1), and genuine stopping times
with `P_i(tau_i<H)<=1/8`. Retain literal stopping receivers. FHR's
common first-record measure, at the SAME physical time and forecast
coordinate, has mass

    p_H>=c_(sigma) q_0 H^(1+sigma)
                      /[R_0^sigma+q_1 H^(1+sigma)]>0,

where R_0 is a fixed bound for the two initial positions. Its bounded
stopping formula and full receiving comparison give

    sum_i E_i integral_0^(tau_i) A_(W_alpha)(t,Z_t)dt
       >=(2/q_1)[(1-C_M alpha^2)p_H-C_M alpha^2].        (SHC20)

Thus, on every fixed positive horizon with this small true-stop
probability, the SAME transported SHC template must spend a positive
amount of original-law curvature. It cannot satisfy the native
O(alpha) work budget throughout that horizon. This is an actual-history
obstruction to extending this particular frozen example, not merely
absence of a checked global equation.

For bounded small horizons and fixed nonzero entrance position radius,
FHR gives p_H>=c H^(1+sigma). A putative O(alpha) work budget would
therefore force `H<=C alpha^(1/(1+sigma))`; a global continuation of
SHC16's stronger O(alpha^2) folded source would force
`H<=C alpha^(2/(1+sigma))`. These implications retain the stated
small-stop premise and do not assert that the negative Shannon
current persists for that entire shrinking horizon.

Version record: the complete frozen-current v1, blob
`9d5559e84f37fd9e54437872f622801bd219b6d2`, is preserved in
`../versions/root_periodic_shannon_frozen_selector_obstruction_v1.md`.
Version 2 adds the explicit original-equation scope sentence and this
application of the inherited FHR receiving theorem.
