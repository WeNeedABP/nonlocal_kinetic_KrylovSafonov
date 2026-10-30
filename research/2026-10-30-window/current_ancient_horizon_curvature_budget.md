# Explicit all-horizon budgets from the ancient sharp geometry

Date: 2026-10-30. Author: /root/sharp_current.
Status: complete auxiliary refinement; independent audit requested.
This uses the FULL ancient two-anchor sharp field. It does not prove
soft scalarization, a scalar forward defect, or unrestricted Holder
regularity.

## AHB1. Statement

Let u_alpha be the STF/STE ancient homogeneous sharp failure profile,
with its exact two unit-separated anchors, sharp same-time modulus,
and STE's spacetime modulus with coefficient 1+C alpha. Use MRP's
prescribed initial tagged law, with

    E|Z0|^beta<=C_init,
    E|U_alpha(0,Z0)-I|<=C_init alpha,
    0<beta<min(1,sigma),    0<alpha<=beta/8,

where U_alpha(t,x,v)=u_alpha(-t,-x,v) so the actual transport is X'=V.
Any equivalent spatial-reflection convention gives the same estimates.
Define, for T>=0,

    D_alpha(T)=alpha [1+log(2+T)](2+T)^(alpha/sigma).       (AHB1.1)

Constants below depend on d,sigma,beta, the fixed stable interval,
the sharp-profile constants and C_init; they do NOT depend on T or
alpha in the displayed range.

(i) Under EVERY existing actual kinetic law with those initial moments
and fixed stable upper bound,

    ||sup_(t<=T) dist(U_alpha(t,Z_t),[0,1])||_2
                                  <=C D_alpha(T).       (AHB1.2)

(ii) The original MRP law can be chosen on [0,infinity), with U_alpha
a true square-integrable martingale on each finite horizon. Its
unclipped bracket and jump energy satisfy

    E[M]_T <= C[D_alpha(T)+D_alpha(T)^2].                 (AHB1.3)

Its clipped deficit and clipped-source total variation are at most
C D_alpha(T).

(iii) A single TSC actual law Q can likewise be chosen on
[0,infinity), with the SAME initial law and the fixed bounds
lambda/2<=k^Q<=Lambda+lambda/2. Writing e_I=1-2I and

    Y=I+e_I U_alpha=Y0+N-A,

A is continuous, predictable and increasing, and its full curvature
domination holds on every finite interval:

    dA >= (lambda/4) int |D_w U_alpha|nu(dw) dt.

On this one law,

    EA_T <= C D_alpha(T),
    EA_T^2 <= C[D_alpha(T)+D_alpha(T)^2],
    E int_0^T int |D_w U_alpha|nu(dw)dt <= C D_alpha(T),  (AHB1.4)

and for F=clip_[0,1] U_alpha,

    sup_(t<=T) E|F(t,Z_t)-I|
       +E TV(B^F;[0,T])
       +E int_0^T Gamma_(k^Q) F(t,Z_t)dt
                                  <= C D_alpha(T).     (AHB1.5)

In particular, the horizon may depend on alpha: if
`alpha log(2+T_alpha)->0`, all quantities in (AHB1.4)--(AHB1.5)
that are not squared brackets tend to zero. This is a genuine use of
ancient availability; the finite terminal diagnostics LSG/RSG have no
such global continuation.

## AHB2. Stable maximal moments with the correct time scale

Let V have zero symmetric-truncation drift, no continuous martingale
part and an even jump multiplier bounded above by a fixed Lambda'.
For T>0 split velocity jumps at r=T^(1/sigma). The compensated part
with |w|<=r has bracket expectation at most C T r^(2-sigma).
Doob's L2 inequality and concavity give

    E sup_(t<=T)|M_t^(<=r)|^beta
                      <=C (T r^(2-sigma))^(beta/2).

The part with |w|>r has finite activity. Since beta<1, the beta power
of its total absolute displacement is bounded by the sum of the beta
powers. Its expectation is at most

    C T int_(|w|>r)|w|^beta nu(dw)
                      <=C T r^(beta-sigma).

Evenness removes the finite-annulus drift when the truncation threshold
crosses one. Both displayed expressions equal C T^(beta/sigma).
Therefore

    E sup_(t<=T)|V_t-V0|^beta <=C T^(beta/sigma).       (AHB2.1)

Also

    sup_(t<=T)|X_t| <=|X0|+T sup_(t<=T)|V_t|.

These estimates require no Markov property or coefficient regularity.

## AHB3. The exact gauge bound pays the logarithm

Put p=1+sigma. Let R_T>=2 dominate the symmetric STE spacetime gauges
from every point `(-t,-X_t,V_t)`, t<=T, to both fixed anchors. Their
coordinates are bounded by the normalization. The gauge formula gives

    R_T <= C[1+T^(1/sigma)+sup_(t<=T)|V_t|
              +(sup_(t<=T)|X_t|+T sup_(t<=T)|V_t|+T)^(1/p)].

Using the transport bound and weighted arithmetic-geometric mean,

    T^(1/p) V_*^(1/p)
       =(T^(1/sigma))^(sigma/p) V_*^(1/p)
       <=C(T^(1/sigma)+V_*),

one obtains

    R_T <= C[1+T^(1/sigma)+|X0|^(1/p)+V_*].

With r_T=(2+T)^(1/sigma), (AHB2.1) implies

    E(R_T/r_T)^beta <= C.                              (AHB3.1)

The two-anchor STE range estimate is

    sup_(t<=T) dist(U_alpha(t,Z_t),[0,1])
                         <= C alpha(1+log R_T)R_T^alpha.

Write R_T=r_T W. Because alpha<=beta/8,

    E[(1+W)^(2alpha)(1+log(1+W))^2] <=C_beta E(1+W)^beta<=C.

It follows that the L2 norm of the last range bound is at most
`C alpha r_T^alpha(1+log r_T)`, which is (AHB1.2).
No unspecified polynomial-in-T constant was inserted.

## AHB4. Original martingale and sign-control budgets

For the original MRP martingale M, use the elementary inequality

    r^2-r <= dist(r,[0,1])+dist(r,[0,1])^2.

Since `E(M0-M0^2)<=E|M0-I|<=C alpha`, martingality and (AHB1.2)
give (AHB1.3). The original clipping identity
`clip(r)=r+r^--(r-1)^+` bounds its expected source variation by the
expected terminal overshoot, and its tagged deficit by the initial
deficit plus that overshoot. Both are at most C D_alpha(T).

For the TSC finite-annulus laws, the exact path identity is

    Y=Y0+N-A,
    A_t=(lambda/4)int_0^t int_(annulus)|D_w U_alpha|nu(dw)ds.

Their fixed structural interval permits (AHB1.2) on the NEW laws.
Taking expectations and using Y_T>=-O_*, where O_* is the maximal
overshoot, yields

    EA_T <= E Y0+E O_* <= C D_alpha(T).

The usual bounded localization followed by uniform integrability pays
this identity. At those localizations, integration by parts in A Y gives

    EA_T^2/2 <= EA_T+2E[A_T O_*].

Cauchy--Schwarz, (AHB1.2) and a quadratic inequality consequently give

    EA_T^2 <= C[D_alpha(T)+D_alpha(T)^2].

The estimates are independent of the annulus. TSC's fixed-annulus
continuous-field passage then gives the full curvature domination,
with a possible extra nonnegative limiting drift as already allowed
there. This proves (AHB1.4).

For completeness the clipped-source bound does not need a hidden
unclipped-energy estimate. Apply Tanaka to Y^- and (Y-1)^+.
Their nonnegative convexity compensators C^- and C^+ satisfy

    EC^-_T <= EO_*,
    EC^+_T <= EO_*+EA_T.

The clipped deficit's finite variation is bounded by A+C^-+C^+,
so its expected total variation is at most C D_alpha(T). Its terminal
mean is at most `E Y0+EO_*`. Squaring this [0,1]-valued semimartingale
then bounds its full martingale bracket, and hence its jump energy,
by its terminal mean plus twice the source variation. This proves
(AHB1.5). The boundary choices in the convex derivatives affect none
of these inequalities because all their slopes lie in [-1,1].

## AHB5. One law on all horizons

For fixed alpha, construct the MRP or TSC laws on horizons n=1,2,... .
Their restrictions to every fixed horizon H have the same actual
stable bounds and the estimates above with T=H, independent of n>=H.
Retain the initial tag, phase path, and compact relaxed control measure.
MRP's path/control compactness on successive finite horizons, followed
by a diagonal subsequence, gives a law on the local cadlag path space
over [0,infinity). Only finite intervals enter the argument.

For MRP, continuity of the same ancient field and the uniform moment
envelopes pass each finite-horizon martingale identity. For TSC, they
pass the supermartingale identities for Y and for Y+C_m, where C_m
is each fixed finite-annulus curvature clock. A local Doob--Meyer
decomposition gives A; uniqueness makes the decompositions on nested
horizons agree. Its continuity and curvature domination follow by
the exact argument in TSC3. The predictable kernel barycenter and
the actual kinetic characteristics pass as in MRP4.

Thus no consistency of the initially chosen finite-horizon laws was
assumed. The construction obtains one global law and all displayed
budgets on its actual finite-horizon restrictions.

## AHB6. A weighted infinite-horizon consequence

For 0<epsilon<=1 and alpha<=sigma epsilon/2, integration by parts
against (1+t)^(-epsilon), using (AHB1.4), gives

    E int_0^infinity (1+t)^(-epsilon)dA_t
                                            <=C alpha/epsilon. (AHB6.1)

Indeed the boundary at infinity vanishes and the remaining integral
is bounded by a constant times

    alpha epsilon int_0^infinity
       (1+t)^(-1-epsilon+alpha/sigma)[1+log(2+t)]dt,

which is at most C alpha/epsilon. The same estimate controls the
weighted absolute velocity-curvature clock by A's domination.
This is a signed-control result on Q, not a transfer to scalar dynamics.

## AHB7. The remaining obstruction is unchanged

These explicit rates remove an unspecified horizon constant, but do
not supply the desired soft-source primitive. Under dilation by R,
the initial unit gap becomes R^(-alpha)=1-alpha log R+o(alpha log R).
That normalization debit is the same logarithmic scale as the enlarged
horizon budget. It cannot be omitted when combining a long-time limit
with SGM's Gaussian observation comparison.

In particular, (AHB1.4) bounds action on the one sharp field. It does
not identify the tagged forward generator on arbitrary smooth tests,
and it does not make DLS's likelihood constant horizon-independent.
The next genuine obligation is a SAME-LAW signed primitive or tagged
scalar forward estimate that gains beyond this logarithmic debit.

Dependencies reconstructed: STE1/6 in
`../../sharp_temporal_extension_of_same_time_profiles_20261027a.md`;
MRP's actual law and compactness in
`../../sharp_profile_relaxed_martingale_realization_20261027a.md`;
TSC1--4 in `../2026-10-29-window/binary_two_sided_sign_curvature_reduction.md`.
