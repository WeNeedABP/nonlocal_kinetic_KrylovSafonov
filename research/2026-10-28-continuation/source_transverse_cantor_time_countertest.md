# An AC occupation with a singular trace along a smooth transverse line

Date: 2026-10-28. Author: `/root/source_geometry`.
Status: exact countertest of the one-population L1 cone-CDF trace step,
plus a persistent finite-jump-source version. This is not a two-AC-tag
counterexample and not a stable-lower-bound counterexample.

## TCT1. Free martingale construction

Let Tau have a singular nonatomic probability law nu supported in
[1/3,2/3], and let B be independent and uniform on [-1,1]. Reveal both
at time zero. On 0<=t<=1 define

    X_t=B t+(2-B)Tau,        V_t=B.                  (TCT1.1)

Thus X'=V, V is bounded and cadlag, and V is a martingale. All paths
have constant velocity, so this example has the strongest possible
velocity equicontinuity. There is no noise source yet.

For each deterministic t and each u!=t, conditioning on Tau=u gives

    X_t=2u+(t-u)B,

an absolutely continuous uniform law on the interval centered at 2u
with radius |t-u|. Nonatomicity gives nu({t})=0 for EVERY deterministic
t. Hence every spatial marginal has the ordinary density

    rho(t,x)=integral [1/(2|t-u|)]
                     1_{|x-2u|<|t-u|} nu(du),       (TCT1.2)

with arbitrary values where the expression is infinite. Tonelli gives
integral rho(t,x)dx=1 for every t. In particular the physical-time-
retaining occupation is absolutely continuous and rho is L1 globally.
There is no exceptional deterministic time carrying an atom or a
singular spatial marginal.

Let H(t,x)=P(X_t<=x) and let j(t,x)dx=E[V_t delta_(X_t)(dx)]. Then

    |j|<=rho,   partial_t H=-j,   partial_x H=rho,    (TCT1.3)

as distributions, so H is W^{1,1}_loc and has the cone bound
|H_t|<=H_x. Path continuity gives weak continuity of the spatial
marginals; because every marginal is nonatomic, their CDF is jointly
continuous in (t,x). Thus this is a continuous, cone-monotone,
W^{1,1} mass potential with bounded reference velocities.

## TCT2. The smooth transverse trace is exactly the Cantor CDF

Along the deterministic line x=2t,

    X_t<=2t
      iff (2-B)(Tau-t)<=0
      iff Tau<=t,

since 2-B>=1. Consequently

    H(t,2t)=nu((−infinity,t]).                       (TCT2.1)

This trace is continuous, nonconstant, and singular as a function of
time. Its distributional time derivative is nu, not an L1 density.
The line is uniformly transverse to EVERY reference trajectory:
2-V>=1. Each reference path crosses it exactly once, at time Tau.
Thus even transversality bounded away from zero, all-time AC marginals,
and the bounded-velocity cone condition do not give an AC trace along
one prescribed smooth curve.

For each individual reference path the relative position
X_t-2t=(B-2)(t-Tau) is affine with nonzero derivative. Its time-erased
occupation is absolutely continuous, and its inverse crossing map as
a function of the spatial level is Lipschitz. The singularity appears
only when the random crossing TIME is conditioned on the prescribed
level zero. This is exactly the distinction in MFC3--5.

This improves the old deterministic-focus diagnostic in one precise
respect: the reference marginal remains AC and nonatomic at every
deterministic time. It improves the free-Cantor-translation diagnostic
in another: the reference spatial occupation itself is an L1 density.
Neither improvement supplies the missing AC observed population.

## TCT3. Full spatial support can be added without repairing the trace

Take a fixed mixture with positive weight of the law above and a
stationary population V=0 whose position has a smooth strictly positive
probability density g on R. The mixed V remains bounded and is still
a martingale in the filtration containing the mixture index. Every
spatial marginal is AC with full support, and (TCT1.3) still holds.
Its CDF on x=2t is a positive multiple of the singular CDF in TCT2
plus a smooth function. The nonzero singular part therefore remains.

No initial spatial atom and no lack of full support is responsible for
this one-reference trace failure.

## TCT4. A persistent diffuse finite-jump source still does not pay the hitting trace

Let J be an independent compound Poisson martingale with a symmetric
finite absolutely continuous Levy measure m(dw) of positive mass. One
may take m smooth and strictly positive on a fixed pair of annuli, with
bounded support. Define the ACTUAL law

    V_t=B+J_t,
    X_t=(2-B)Tau+B t+integral_0^t J_s ds.             (TCT4.1)

Its velocity is a cadlag martingale, its drift is zero for symmetric
truncation, and its actual jump compensator is the deterministic
m(dw)dt. The positive finite jump source is present at every time; it
is not switched off after the first jump. Convex source identities for
admissible tests whose displayed terms are finite hold in the ordinary
sense; no moment for arbitrarily fast-growing convex tests is asserted.

Conditioning on Tau=u and the entire J path, the only remaining random
variable B again enters X_t with coefficient t-u. Since nu({t})=0,
every deterministic spatial marginal and the spacetime occupation are
absolutely continuous, exactly as in TCT1. These statements concern the
original law, not a changed law on a no-jump event.

Put q=integral_R m(dw). Let theta be the first time in [0,1] at which X_t-2t<=0, with a cemetery
value if none occurs. Initially X_0=(2-B)Tau>0. On the event E that J
has no jump in [0,1], which has probability exp(-q)>0 and is
independent of (Tau,B), one has theta=Tau. Therefore, as positive
measures on [0,1],

    Law(theta) >= exp(-q) nu.                       (TCT4.2)

The conditional hitting-time law thus has a nonzero singular part,
despite an actual persistent diffuse-time jump source and L1 spatial
occupation with no exceptional atomic time. A component with independent
smooth full-support initial position and the same J source can again be
mixed in if desired; its position need not remain stationary.

This construction does NOT satisfy the stable lower bound near zero:
its jump activity is finite. Adding an independent stable infinite-
activity source eliminates the no-jump event used in (TCT4.2), and no
singular crossing conclusion is claimed for that modification.

If one wants a bounded-velocity cone reference inside this finite-jump
law, the fixed weight 1_E selects the original free population, with
its density and singular trace unchanged up to a constant. This is a
legitimate pathwise reference occupation, but no martingale law under
that future weight is asserted.

## TCT5. Exact bearing on the L1 research question

The example rules out the implication

    continuous W1,1 mass CDF + |H_t|<=B H_x
    + all deterministic spatial marginals AC and nonatomic
    + uniformly transverse smooth observed curve
        => absolute continuity of the CDF trace on that curve.

It does NOT rule out rank constancy when the OBSERVED population also
has an L1 spacetime density and is spatially segregated from the
reference population. The single observed curve x=2t has singular
occupation in the spacetime plane, so it fails that essential premise.
The two-AC-population criterion remains a genuine open interface.

For the actual stable problem, any proof must use the second observed
occupation and/or persistent infinite small-jump activity. The entire
collection of fixed-frame time-erased coarea statements, even combined
with one reference L1 density and a finite diffuse source, is not enough.
