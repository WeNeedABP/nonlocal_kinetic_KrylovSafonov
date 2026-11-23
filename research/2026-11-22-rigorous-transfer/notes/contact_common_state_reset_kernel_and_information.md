# One common state reset kernel and its information identities

Date: 22 November 2026. Author: `/root/contact_envelope`.
The colored-flux and information interpretation was suggested by `/root`.
Identifier: **CSK35-contact**.
Status: **written exact finite-law reduction; independent audit requested**.

This replaces two color-dependent finite contact-reset algorithms by one
phase-state Markov algorithm with a small full-path coupling error. It
also records what a common barycentric velocity kernel does to spatial
mass, flux, stress and Bayes risk. It does not prove communication.

## 1. Declared finite inputs and classifier

Fix one finite classical stage, a common deterministic reset mesh, source
region O, time horizon T, growing quadratic schedule q, and the same
constant stable reference row c>0 between resets. For i=0,1 let kappa_i
be the attained Borel velocity contact kernel of G_i, as constructed in
VCR35, `contact_velocity_only_reference_resets.md`, exact
`dad8a999edbd182351d28f9c40f3757328e8672c`. Each reset fixes x and has
conditional mean velocity v. It satisfies, at every legal reset source,

    E_kappa_i[G_i(u)-G_i(v)]=W_i+(q/2)E_kappa_i|u-v|^2,
    W_i>=0,    E_kappa_i|u-v|^2<=2/q.                 (K1)

Let P_i be the resulting own-kernel finite hybrid law, with actual true
exit values and the common physical source/time stop. Suppose a single
Borel field g on the source, constants gamma_0 != gamma_1, and
0<d_tag<|gamma_0-gamma_1|/2 satisfy

    P_i(exists live pre-reset state with
                  |g-gamma_i|>=d_tag)<=epsilon_i.   (K2)

It suffices to have the stronger maximal live-path estimate. RSC35,
`contact_reference_split_full_curvature.md`, exact
`5b30322cc0c29f2ae901409793bec59a200ff585`, supplies such an estimate
for the native CMF field on fixed source compacts: its maximal own G_i
loss is small, and the actual native product G_0 G_1 converges uniformly
there to exp(-1/2). No assertion about g at an unbounded exit receiver
is needed for K2.

Define disjoint phase-state sets C_i={|g-gamma_i|<d_tag}, and define ONE
kernel, with no initial-label or history argument,

    K(t,x,v;du)=kappa_0(t,x,v;du) on C_0,
               kappa_1(t,x,v;du) on C_1,
               delta_v(du) elsewhere.              (K3)

K is Borel, fixes x, preserves the velocity mean, and has conditional
variance at most 2/q_0 on the live source. Its definition outside the
source can be the identity. A sampled exit receiver is never deleted
from the reset distribution when evaluating these identities.

## 2. Exact path coupling, and its precise resource scope

Let Q_i use the same initial distribution as P_i, the same c-stable
segments, and K at every reset. Couple P_i and Q_i with the same initial
state, stable noise, and a measurable common-uniform realization of the
Borel contact kernels. Up to the first live pre-reset state outside C_i,
the kernels coincide. Induction over the finite reset times therefore
gives full path equality up to that time, including any earlier true
source exit. Consequently there is a coupling such that

    P(paths differ before/at the true stop)<=epsilon_i,
    ||Q_i-P_i||_TV<=2 epsilon_i.                    (K4)

Here total variation means the norm sup_{|Phi|<=1} of the difference of
the full stopped-path laws. The actual exit receiver is part of the
path. A common absorbing status can be included in the state if paths
are continued after stopping.

All original RSC source, curvature and reset budgets transfer EXACTLY
up to the first classifier failure under this coupling, stopping
immediately BEFORE sampling the first misclassified reset. For example,
if S is the total squared reset increment before the physical stop and
the own law satisfies E_{P_i}S<=2 E_i, then

    Q_i(S>b)<=epsilon_i+2 E_i/b.                   (K5)

Likewise the shared-noise reference coupling yields

    Q_i(sup_{r<=tau} phase-distance-to-reference>eta)
                  <=epsilon_i+C_T E_i/eta^2.      (K6)

The norms and integrated-velocity factor in K6 are those in RSC R14.
Neither K4 nor K5 transfers an UNBOUNDED expected source action or a
uniform expected total quadratic variation on the rare classifier-error
branch. That branch has finitely many resets at a fixed stage, but its
crude bound grows with their number. No such expectation is asserted.
An additional history-dependent variance cap is not introduced: it
would change the phase-only Markov information statement below.

## 3. Exact spatial mass, colored flux and positive stress

The following identities hold for ANY two finite nonnegative phase
measures mu_i and any common Borel kernel K fixing x and preserving v.
Write nu_i=mu_i K, with all actual receivers retained. Assume the moments
appearing below are finite. They are finite for a bounded live pre-reset
source measure and its receivers at the declared finite contact stage,
because of K1 and contact localization. A full absorbed law may retain
heavy-tailed stable exit velocities and need not have a second moment;
no such moment is required for the information identities in Section 4.

For each color separately, as measures of x,

    int nu_i(dx,dv)=int mu_i(dx,dv),
    int v nu_i(dx,dv)=int v mu_i(dx,dv).             (K7)

Thus an instantaneous reset changes neither the spatial mass nor its
colored first velocity flux. If

    C_K(x,v)=int (u-v)(u-v)^T K(x,v;du)>=0,

then the colored second velocity moment changes by the positive tensor

    int vv^T nu_i(dx,dv)-int vv^T mu_i(dx,dv)
                         =int C_K(x,v)mu_i(dx,dv). (K8)

More precisely, for smooth compactly supported phase tests define the
positive tensor-valued measure

    S_i= int mu_i(dx,dv)K(x,v;du)
          int_0^1 (1-a)(u-v)(u-v)^T
                       delta_(x,v+a(u-v)) da.

Taylor's theorem and the conditional zero first increment give

    nu_i-mu_i=partial_va partial_vb (S_i)_{ab},
    trace S_i(total)=(1/2)int tr C_K dmu_i.          (K9)

K8 is the second-moment version of K9. These are identities for the
full conservative reset. Restricting nu_i to receivers still in O
introduces the actual exit mass, flux and stress defects; it is not
permissible to silently apply K7--9 to the killed live part alone.

## 4. Full-phase Bayes risk improves under the common channel

Let rho=mu_0+mu_1 and p_i=dmu_i/drho, so p_0+p_1=1 rho-almost everywhere.
Define the (unnormalized) quadratic overlap/Brier risk

    B(mu_0,mu_1)=int p_0 p_1 drho.                 (K10)

Let rho'=rho K and p_i'=dnu_i/drho'. Under the joint finite measure
rho(dz)K(z,dz'), the exact posterior identity is

    p_i'(z')=E[p_i(z) | z'].                        (K11)

Conditional expectation is understood after normalization when rho has
nonunit mass; the identity and ensuing formulas are unchanged. Since
p_0 p_1=p_0-p_0^2, K11 gives the exact production formula

    B(nu_0,nu_1)-B(mu_0,mu_1)
          =int Var(p_0(z)|z') rho'(dz')>=0.         (K12)

Likewise the binary conditional entropy
-int sum_i p_i log(p_i) drho is nondecreasing, the label mutual
information is nonincreasing, and ||nu_0-nu_1||_TV is nonincreasing.
These are ordinary conditional Jensen/data-processing statements for
the SAME channel, not regularity assertions about either density.

The spatial Brier risk is exactly unchanged at an instantaneous reset,
because each spatial marginal is unchanged by K7. The full-phase risk
can increase because velocity information has been discarded. The
colored velocity flux is nevertheless retained, which is extra kinetic
structure not expressed by data processing alone.

Each intervening constant-c kinetic stable transition is also a common
Markov channel. Thus full-phase Brier risk is nondecreasing through all
segments and common resets of the conservative finite algorithm. For
a common stopped algorithm, apply this statement on the common state
space carrying the alive/absorbed status and true exit state. Deleting
absorbed mass again needs its explicit loss term.

## 5. What this reduction does and does not resolve

The literal FLR/FLV examples use different offset-lattice reset kernels
for the two colors. Their small quadratic variation and ordinary-time
spatial separation therefore do not contradict K12. FMT35 independently
shows that those laws cannot retain two distinct labels maximally in
ONE common field; K2 is a substantive input.

K3--12 put the native problem into a sharper common-channel form. They
do not yet provide a quantitative lower bound for Brier-risk production
from the constant stable floor plus kinetic transport, uniformly over
arbitrarily many such state-dependent barycentric resets. Nor does K4
remove the rare-branch expectation issue. A possible stronger route is
to construct a common native deficit that directly pays the common
kernel's quadratic variation before a common gray-region stop; that
requires a separate full receiving/source calculation.
