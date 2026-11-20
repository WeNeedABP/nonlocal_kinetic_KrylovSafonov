# Actual jump occupation compactness and a source-centre contact limit

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **JOC34**.
Status: proved fixed-classical-stage compactness consequences of
KVC and OHC/DCC. They produce an actual limiting occupation pair,
a weighted jump-flux limit and source-centre contact. They do not
produce a bounded-row limiting Markov law or receiving contact.

Complete inputs read: KVC34 **0d6ed1f763eed074e3edb7b51440e6dca69327f8**,
independently audited at **6d803c605fd4214322f42dfec3825732b43edadd**;
DCC34 **813ea29d621ab081a8ae44ffb27cabaed1ffaf48**, audited at
**0f04011e0d16e2b81cfe08b01e4637bfd9488631**; OHC34
**e38bb658a7c8500fd45cbc5ada16245785c23a00** and its audit;
FPV34 **bed8ef805cbb79403469507174f723a8c27fb999**.

All constants in this note may depend on the FIXED classical
native field, source box, and positive fine age. Only the auxiliary
upper row and the finite annuli are allowed to vary in the stated
compactness assertion. Native parameters are not silently sent
to a limit inside these constants.

## J1. The complete actual truncated jump energy is bounded

Use KVC's true stopped law with live |V|<=V_*. Its martingale
bracket is the compensated killed-jump square. Thus KVC gives

    E int_live int_(nonexit) q|w|^2 nu <=9V_*^2.     (J1)

An exiting mark with |w|<=2V_* contributes at most 4V_*^2 to
its squared original displacement, times the true exit count.
All larger marks exit. Since each path exits at most once,

    E int_live int q min(|w|^2,1)nu
                                  <=C(1+V_*^2).   (J2)

This is an ACTUAL q-weighted bound, independent of U and of its
annulus. It is not an unweighted source curvature estimate. In
particular high velocity activity can concentrate in time while
obeying J2.

## J2. Original source budgets give large receiving tightness

For OHC/DCC retain an earlier horizon T<T_*. The fixed coercive
field P grows like the beta power of the flight phase, beta>0,
and the stopped height occupation is at most C_H. A true exit
before T keeps its nonnegative exit height for at least T_*-T.
Consequently

    E[P(tau,Z_tau)1_(tau<=T)]<=C_H/(T_*-T).        (J3)

Thus the true exit measures are uniformly tight, including their
unbounded velocity receiving values. Since the live source is in
a fixed phase compact, every sufficiently large mark exits and
has P(receiver)>=c|w|^beta. Compensation gives

    int_0^T int mu int_(|w|>R) q nu
                    <=C C_H (T_*-T)^(-1)R^(-beta) (J4)

for R larger than a fixed multiple of the source radius. This
is independent of U. It uses the already paid full-height source,
not an upper-row stable tail bound.

## J3. The actual phase marginals are compact in an averaged topology

Adjoin a cemetery point to the fixed compact source closure D.
Turn each subprobability live marginal into a fixed-mass measure
by putting its lost mass at that point. Equip this compact space
with any bounded metric equivalent to Euclidean distance on D
and with the cemetery separated from D. Denote its transport
distance by W_1.

Coupling two times by the actual stopped path and using KVC's
window estimate gives

    int_0^(T-h) W_1(mu_i(t+h),mu_i(t))dt<=C sqrt(h), (J5)

where the cemetery convention is understood. For completeness,
the cemetery-status changes cost at most the true window exit
probability, whose integrated value is at most h.

This implies relative compactness in L1([0,T];W_1). One elementary
proof replaces each curve by its time-average measure on intervals
of a finite time mesh. Convexity of W_1 bounds the integrated
replacement error by the averaged within-interval distances in
J5 (or its window version), hence by C sqrt(mesh size). For a
fixed mesh the finite tuple of average measures lies in a compact
product of probability-measure spaces on D plus the cemetery.
Finite nets followed by decreasing meshes prove total boundedness.

Therefore a sequence of actual rows U_n tending to infinity has
a subsequence whose live marginals converge in this averaged
transport metric. After a further subsequence they converge
narrowly for almost every ordinary time. No path-space tightness,
transition density, or Markov property of the limit is inferred.

## J4. A weighted jump-flux limit and its exact weak kinetic equation

Set gamma(r)=r^2/(1+r^2). Push the measures

    dt mu_i^n(t,dz) q_i^n(t,z,w)nu(dw) gamma(|w|)

to (t,z,r,omega), where r=|w|>0 and omega=w/|w|. By J2 they
have uniformly bounded mass. Include the boundary r=0 and retain
omega there. J4 removes loss at r=infinity on the earlier horizon.
Compactness of finite measures yields a weak subsequential limit
Gamma_i on this blown-up mark space. It is symmetric in omega.

For every smooth compactly supported phase test f,

    delta_(r omega)^2 f(z)/gamma(r)
          ->omega^T D_v^2 f(z)omega as r->0.       (J6)

Thus any mass of Gamma_i at r=0 defines a positive matrix measure
and contributes the corresponding second-order term to the weak
forward equation. At r>0 the limit is the ordinary paired jump
flux divided by gamma. Its dependence on time and source phase
need not have a density relative to dt mu_i.

Let Xi_i^n be the true exit measure, with its receiving phase.
By J3 it also has a weak subsequential limit Xi_i. Passing the
actual stopped Dynkin identity against smooth compact space-time
tests gives exactly

    int f(0,z)mu_i(0,dz)
      +int_0^T int mu_i(t,dz)(partial_t+v.grad_x)f
      +(1/2)int [delta_(r omega)^2 f/gamma(r)]dGamma_i
      -int f(t,z_exit)dXi_i=0,                    (J7)

for tests vanishing near T. Formula J6 defines the integrand at
r=0. Large marks are legitimate by J4 and boundedness of the
test; no actual receiving value is clipped in Xi_i.

J7 is a linear occupation/flux identity. It permits time atoms in
Gamma_i, including limits of fast finite martingale bursts. It is
NOT an assertion that a bounded or merely state-dependent stable
row generates the limiting pair. The exit measure may also retain
the honest limit of continuous source-box exits.

## J5. Fixed-age posterior tests and DCC contact pass on their own carrier

Assume the OHC/DCC source box was chosen so each live cohort has
a fixed positive minimum mass on [0,T]. Fix e>0 and H. KVC's
compact-shift and derivative bounds imply a Lipschitz dependence
of the observed densities, normalized by a fixed positive kernel,
on W_1 of the compact incoming measures. The positive mass gives
the same bound for their actual posterior tests. Backprojection
and its fixed-order derivatives then yield, along the J3 subsequence,

    Phi_i^n ->Phi_i in L1_t C_b^k, for every fixed k, (J8)

for the fixed positive-age wedge tests. The varying upper-age face
is deterministic and already included. Constants depend on e
and the fixed source compact. The claim concerns derivatives for
which the chosen kernel has the stated L1 bounds.

Take the DCC near-optimal laws, for which tau_n remains bounded.
Extract tau_n->tau and exhaust the controlled annuli. At every
fixed finite mark annulus, the source residual

    R_i^n=delta^2 Phi_i^n-tau_n chi delta^2 F_i

converges in L1_t uniformly on compact source/mark sets: F_i is
one FIXED classical field. Narrow convergence of mu_i^n almost
everywhere in t and dominated convergence therefore pass the
positive residual integral to its SAME limiting source carrier.
DCC's bound C/(U_n-Lambda) gives

    delta_w^2[ tau chi F_i-Phi_i ]>=0
                  for dt mu_i(t,dz)nu(dw)-almost every (t,z,w). (J9)

To cover all nonzero marks, first apply this argument on each
member of a countable annulus exhaustion. The actual controlled
annuli eventually contain it. No unproved density of the limit
measure is used. Continuity in w at a fixed source can extend
the conclusion in that variable; it does not extend the set of
source centres beyond the support that has actually been proved.

## J6. Precise remaining defects

J9 is a rigorous SOURCE-CENTRE midpoint contact limit. DMC's
counterdiagnostic still prevents identifying it with full receiving
or affine contact. A weighted near-null condition has not been
promoted to all velocity centres.

Also, J8 is strong relative to ordinary dt. It is not sufficient
to pass a nonlinear current paired against Gamma_i^n, whose time
mass can concentrate. In particular this note does not identify
the limit of int q_i^n mu_i^n delta^2 Phi_i^n with the naive
pairing of Gamma_i and Phi_i. A completed impulse curve, a finite
entropy secant, or another explicit concentration argument is
needed for that nonlinear passage. KVC's bounded-rate initiation
estimate is valid; an uncontrolled U-rate initiation is not.

The full height remains nonnegative, so its occupation and stopped
exit bounds pass by lower semicontinuity. Equality of its unbounded
full source pairing may have a positive tail defect unless uniform
integrability is separately proved. No such equality is claimed.

These are actual compactness and contact advances at a fixed native
stage. Uniform control as that classical stage, source box or fine
age changes is a different obligation, and the target remains open.
