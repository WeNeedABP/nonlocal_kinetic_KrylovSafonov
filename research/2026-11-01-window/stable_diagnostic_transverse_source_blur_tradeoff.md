# Compact transverse escape does not by itself survive blur proportional to age

Date: 2026-11-02. Author: `/root/stable_diagnostic/audit_entropy`.
Status: exact source-geometry interface and finite-activity diagnostic;
independent audit requested. The diagnostic lacks the target's stable
lower activity and is NOT a counterexample to the target or an actual
counterexample to the strengthened lower-active current criterion.

Sources inspected: DBP, `../2026-10-30-second-window/clock_disjoint_birth_probe_channels.md`,
blob `0232fe7c171b01ec675076e2812631088fec4909`; TSE,
`../2026-10-30-second-window/age_transverse_source_linear_escape.md`,
blob `b91e31ae31e83f6eafd7db70bee6a8b3f3575cb4`; and RDG, blob
`6fefb9c7a7ffa56877e9e6583cae62a15ab2f27f`.
The diagnostic below uses the SAME compound-Poisson law and fixed
first-jump receiver as AJO, `../2026-10-30-second-window/flux_actual_finite_activity_joint_source_obstruction.md`,
blob `9d82e6530dfd845314bcca137b92234dc6da56d1`.

## TBT1. The exact neighborhood estimate supplied by DBP

Let E be the fixed compact Lusin carrier in DBP3. Its normal n and
offset b are continuous only on E. The accepted marks satisfy a fixed
normal gap delta, bounded incoming velocity and bounded increment.
At a later occupied point IN E, continuity and the actual short-time
velocity maximal bound contradict that gap on a good path. This is
exactly why DBP15 gives

    N_h(E)<=C h+C exp(-h0/h),  h N_h<=m,

where m is the whole old base occupation. It says nothing about the
old conditional velocity at a nearby point outside E. For any metric
neighborhood E_r one can combine these two facts to obtain

    N_h(E_r)<=C h+C exp(-h0/h)+m(E_r\E)/h.           (TBT1)

Compactness implies m(E_r\E)->0, but supplies no rate relative to h
when r is prescribed to be hR. The modulus of n,b on E does not change
that fact: it compares two points already in E. In particular it is
not a distance-to-E lower bound for the postbirth path.

There is a complementary constraint. Bounded receivers, the velocity
maximal estimate and exponential age tails imply that for sufficiently
large fixed C0, and all small h, a fixed positive fraction of the recent
mass lies in E_(C0 h). Indeed keep ages at most A h, choose A to retain
most exponential mass, and keep velocity increments at most a fixed
constant on that interval. Source positions then move by at most
C0 h, including the time displacement. Since N_h(E)->0, the cap gives

    m(E_(C0 h)\E)>=c h                                (TBT2)

for some c>0 whenever the retained source has positive mass and a
fixed remaining horizon. Thus even an o(h) boundary-mass condition
at every large multiple of h would contradict the assumed source
scenario; it cannot be obtained from its compactness alone.

## TBT2. Reuse the full compound-Poisson actual law from AJO

Use AJO's one-dimensional constant-rate compound-Poisson law

    V_t=sum_(j<=N_t) W_j,  X_t=int_0^t V_s ds,

starting at zero. N has rate lambda>0 and Gamma is smooth, even,
compactly supported, and positive on (-3,3). Its row is the SAME
lambda Gamma(w)dw before and after every jump. It has both signs,
zero drift, the stable upper bound, all finite-horizon moments, and
the O(age) maximal upper estimate used by TSE, but NO stable lower
floor. Retain W_count=2^(-N_t), the whole population
mu_t=E[(2-W_count)delta_(X_t,V_t)], and its whole receiving source.

Use AJO's fixed first-jump acceptance eta, where 0<=eta<=1 is smooth,
supported in (1,2) and nonzero. Impose a compact birth-time band I0
inside an interior band I, and put E=I times {0}. The resulting actual
source is

    S(dt,dx,dv)= (lambda/2)e^(-lambda t)1_I0(t)
                              dt delta_0(dx)Gamma(v)eta(v)dv.

A fresh Bernoulli acceptance of probability eta(w) realizes this
literally as a selected birth; its averaged population is the same.

It has positive mass and a terminal margin; every incoming velocity
is zero and every receiver lies in (1,2), with a fixed transverse gap.
The receiving affine moment matrix is strictly positive. The old
conditional velocity on E is zero, because its no-jump part is
e^(-lambda t)delta_(0,0) and every emitted spatial marginal has a
density. Thus n=1,b=0 is a constant Lusin hyperplane on E. The ORIGINAL
future compound-Poisson process continues after the accepted birth.

Write (Y_a,U_a) for an independent copy of its position/velocity
increments over age a, started at zero. The exponentially discounted
actual recent population is exactly

    n_h(t)= (lambda/2) int_0^t h^(-1)e^(-(t-s)/h)
       e^(-lambda s)1_I0(s) int Gamma(w)eta(w)
                Law((t-s)w+Y_(t-s), w+U_(t-s))dw ds.  (TBT3)

The accepted birth weight is 1/2, and later actual A counts continue
to change the whole population, so the pathwise recent cap h n_h<=mu
is unchanged. For each positive age, the accepted w has a continuous
density and a nonzero coefficient a in position, independently of the
future increments. Therefore N_h(E)=0 exactly. At exact position the
fixed-rational-velocity recent entropy diverges as h tends to zero,
by RDG5's same weak-uniform-integrability argument: n_h converges
narrowly to S, its E mass is zero, but the limiting source has positive
mass on E and is dominated there after the velocity observation.

## TBT3. Spatial blur hR keeps this diagnostic entropy bounded

Fix R>0 and observe the same pair through the full-phase degree-three
Student with A_h=diag(h^2 R^2,R^2); the independent product Student
with the same scales gives the same conclusion. Write its kernel K_h.
For t in [0,T], the observed old measure obeys

    m_h(t,z)>=e^(-lambda T) K_h(z).

Let M_a be the number of actual future jumps during age a and let
R_Gamma bound the mark support. Then |U_a|<=R_Gamma M_a and
|Y_a|<=a R_Gamma M_a. For each receiving path the observed kernel is
translated by (a w+Y_a,w+U_a); after whitening its displacement has
norm at most C_R(1+a/h)(1+M_a). Student shift moderation gives

    E KL(K_h(. -(a w+Y_a,w+U_a)) || K_h)
       <=C log[1+C_R(1+a/h)]+C E log(1+M_a)
       <=C log[1+C_R(1+a/h)]+C lambda a.              (TBT4)

This is a pointwise density-ratio upper bound integrated against the
translated density; it does not require a transport derivative.
Convexity of KL controls the mixture in TBT3. Its unnormalized age
integral is uniformly finite, since after a=h u the exponential weight
is bounded by C exp(-u/2) for h lambda<=1/2, and
int_0^infinity exp(-u/2)log[1+C_R(1+u)]du<infinity.

More explicitly, if N_h(t)=mass(n_h(t)), then N_h(t)<=C_lambda and

    D(n_h*K_h || m_h)
       <=N_h log[N_h/e^(-lambda T)]
          +(lambda/2)int_0^t h^(-1)e^(-a/h)
             e^(-lambda(t-a))1_I0(t-a)
                [C log[1+C_R(1+a/h)]+C lambda a]da.

The first term is bounded above uniformly in N_h in [0,C_lambda],
and the second uniformly in h and t. Finally
psi(r)-r log r<=1 for r>=0, so the regularized entropy differs upward
from this raw entropy by at most the old mass. Therefore

    sup_(0<h<h*) int_0^T H_psi(m_h(t),n_h*K_h(t))dt<infinity. (TBT5)

The bound may depend on R, lambda and T. The zero-spatial-blur entropy
divergence and TBT5 coexist for this SAME source and physical law.
This adds a different observation-scale conclusion to AJO rather than
reproving its joint-source obstruction: AJO lets R shrink with h and
finds large observed SOURCE tests, whereas TBT5 holds R fixed and
bounds the total RECENT entropy at position scale hR. They are
compatible statements about the same law and receiver.

## TBT4. Exact consequence for the current route

Compactness, Lusin continuity on E, a fixed transverse receiver, bounded
source velocities, the O(age) velocity maximal bound, the recent cap,
and even the exact escape N_h(E)=0 do not alone justify replacing
FSC's fixed-h fine spatial limit by spatial blur proportional to hR.
The finite-activity example verifies that logical limitation with an
actual kinetic path and an actual accepted birth population. It does
not test the additional stable lower activity, and cannot refute a
theorem using that activity to gain quantitative observation separation.

A proof using a shear interval of order h must therefore supply an
additional SAME-LAW separation/entropy-retention estimate at spatial
scale hR, or use a different chronological cancellation. Weak recent-
source convergence and the exact-set DBP15 estimate do not supply it.
