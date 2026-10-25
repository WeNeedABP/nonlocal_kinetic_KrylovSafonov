# A cutoff singular core entropy and its exact trace limitation

Date: 2026-10-25. Author: `/root/signed_flux`.
Status: **complete auxiliary candidate, author checked; separate review
pending.** The fixed-radius physical/auxiliary entropy estimate below is
uniform in the core-deficit regularization. It does not provide its missing
zero-smoothing trace estimate.

Dependency: `gaussian_core_entropy_20261025.md`, frozen
`26c53c81431ba9b09a13c18b4e917b8da093953d`, independently checked in
`gaussian_core_entropy_audit_20261025.md`. Use its definitions of Gaussian
variance a, bump radius r, canonical maximum Z, m, q=Z/m, D=-F_bb,
K=-integral(v-b)psi'_r G_a dmu and H=-E_a. Work in d=1.

## CDE1 — A bounded singular entropy which never leaves the canonical branch

Fix 0<epsilon<1 and a sufficiently high fixed threshold q_core<1 so that
the unique nondegenerate high-core branch and negative profile collision
estimate hold whenever q>q_core. Write d=1-q and d_core=1-q_core.
For 0<kappa<=1 define

    eta'_kappa(q)=[(1-q+kappa)^(-epsilon)
                         -(d_core+kappa)^(-epsilon)]_+,
    eta_kappa(q)=integral_0^q eta'_kappa(z)dz.
                                                        (CDE1.1)

Then eta is convex, increasing, zero with zero first derivative below
q_core, and bounded uniformly in kappa by

    0<=eta_kappa(q)<=d_core^(1-epsilon)/(1-epsilon).

For q>q_core,

    eta''_kappa(q)=epsilon(d+kappa)^(-1-epsilon).
                                                        (CDE1.2)

For fixed kappa the function is C1,1 across the threshold. The weak chain
rule is justified by smooth convex approximation; the entropy and spatial
flux both vanish continuously at q=q_core. There is no multimodal-branch
trace to define below this cutoff. All estimates below are unchanged by a
smooth transition in a fixed smaller canonical-core interval.

Define E_kappa(t,a,r)=integral m eta_kappa(q)dx and

    F_kappa(t,a,r)=integral_(q>q_core) m(d+kappa)^(-epsilon)dx.
                                                        (CDE1.3)

The Gaussian identity from GCE1 remains exact, with

    -partial_a E_kappa
      =integral[eta'_kappa D b_x^2/2
                         +m eta''_kappa q_x^2/2]dx=:H_kappa>=0.
                                                        (CDE1.4)

Uniform boundedness of E_kappa does not imply boundedness of F_kappa.

## CDE2 — Tail covariance is uniformly bounded by a genuine high moment

Assume the actual unnormalized law has finite P-th velocity moment, with

    P>2/(1-epsilon),
    B_P(t)=integral(1+|v|^P)dmu_t(y,v)<infinity.           (CDE2.1)

Let S be the variance under the spatial Gaussian posterior. The profile
obeys 1-psi(z)>=c min(|z|^2,1). Therefore, at a canonical core,

    E_delta|V-b|^2
       <=C r^2 d+C [E_delta|V-b|^P]^(2/P)d^(1-2/P).
                                                        (CDE2.2)

The first term controls |V-b|<=r; the second is Holder on its complement,
whose posterior mass is at most Cd. Since S<=E|V-b|^2, this also bounds S.
The core has a fixed majority of its mass within gamma r of b. Consequently

    |b|^P<=C(E_delta|V|^P+r^P),
    E_delta|V-b|^P<=C(E_delta|V|^P+r^P).                   (CDE2.3)

For |b|>=2gamma r this follows by lower bounding |V| on that core, and
otherwise the r^P term covers it.

Since 1-2/P-epsilon>0, CDE1.2–CDE2.2 give, uniformly in kappa,

    eta''_kappa(q)dS
       <=C[r^2+(E_delta|V|^P+r^P)^(2/P)].                (CDE2.4)

The same bound holds at d=0 by the zero conditional dispersion there.
Integrating against m dx and using Jensen with the finite measure m dx,
whose mass is at most one, yields

    integral m eta''_kappa(q)dS dx
                          <=C[r^2+B_P(t)^(2/P)].         (CDE2.5)

This is an actual global moment assumption, not a claimed moment of the
un-killed full stable law. A first-large-jump killed law with bounded
initial velocity has moments of every finite order uniformly in the lower
jump cutoff: for P>=2 the bounded-jump Lyapunov test has generator at most
C(1+|v|^P), and killing is nonpositive. Stopped Dynkin and Gronwall provide
the required bound. The killing overshoot is not included in its surviving
law. Hard spatial/velocity exit source measures are not silently replaced
by bounded killing in the identities below.

The root-gradient Young remainder is also uniform in kappa:

    eta'_kappa K^2/D<=C r^2 m d^2(d+kappa)^(-epsilon)
                                      <=C r^2 m.        (CDE2.6)

Thus GCE3 and Young's inequality give, for every theta>0,

    integral[eta'_kappa K b_x
                    +eta''_kappa(M-qJ)q_x]dx
       <=theta H_kappa
                    +(C/theta)[r^2+B_P(t)^(2/P)].        (CDE2.7)

Here M,J are exactly the finite-moment physical fluxes of GCE3. No
pointwise bound for the Gaussian logarithmic derivative has been used.

## CDE3 — Full generator plus bounded killing

First suppose the actual process has the full kernel and an additional
nonnegative killing rate k<=Q. All collision operators inside the posterior
use the actual base (t,y,v), without coefficient freezing. The high-core
collision comparison gives

    integral G_a L_full psi_r(v-b)dmu_t
                              <=-c lambda r^(-sigma)m

where eta'_kappa is active. Put a_0=integral kG_a dmu and
 a_psi=integral k psi_r G_a dmu. The exact killing contribution to the
integrated entropy is

    -eta'_kappa a_psi+A_kappa(q)a_0
      =-eta_kappa a_0
             -eta'_kappa m Cov_delta(k,psi_r),
    A_kappa=q eta'_kappa-eta_kappa.                     (CDE3.1)

Because E|psi_r-q|<=2q(1-q), its upper bound is

    2Q eta'_kappa m qd<=C Qm,                          (CDE3.2)

uniformly in kappa. This retains the exact normalization covariance and
is stronger here than assigning the whole killing source the size QF.

Since integral m eta'_kappa=F_kappa
 -(d_core+kappa)^(-epsilon)integral_active m, combining the physical identity
with CDE2.7 and H_kappa=-E_(kappa,a) gives

    partial_t E_kappa+theta partial_a E_kappa
          +c lambda r^(-sigma)F_kappa
       <=C r^(-sigma)+C Q
                    +(C/theta)[r^2+B_P(t)^(2/P)].        (CDE3.3)

Constants include the fixed core threshold, profile and epsilon. The
ordinary or common-time-set AC weak regularity and spatial-flux cutoff
justification are exactly those in GCE3. This is a fixed-r inequality.

## CDE4 — First-large-jump killing is different and its cost is retained

For killing at the first discarded jump, the actual retained operator and
hazard satisfy

    (L_retained-k)psi_r
       =L_full psi_r
          -integral_discarded psi_r(v+w-b)K(dw).

The last incoming term is nonnegative before its minus sign. After using
this comparison, the remaining relative-normalization source is
A_kappa a_0, bounded by Q m eta'_kappa, since 0<=A_kappa<=eta'_kappa.
It is not the bounded covariance from CDE3 unless the retained collision
term is also kept separately. Consequently the always-valid version is

    partial_t E_kappa+theta partial_a E_kappa
       +(c lambda r^(-sigma)-Q)F_kappa
       <=C(r^(-sigma)+Q)
                    +(C/theta)[r^2+B_P(t)^(2/P)].        (CDE4.1)

For fixed cutoff radius and hence fixed Q, choose r sufficiently small
that Q<=c lambda r^(-sigma)/2. The damping coefficient then remains
positive and comparable to r^(-sigma). Every bounded-killing and tail
constant is explicit in its allowed dependence. No discarded-jump loss
has been counted twice.

## CDE5 — What integration does and does not establish

At fixed r and theta, CDE3.3 or the absorbed CDE4.1 can be integrated along
an auxiliary characteristic a(t)=a_start+theta(t-t_start). Since E_kappa
is bounded uniformly in kappa, this gives a finite bound for the time
integral of F_kappa along that increasing-variance path. Monotone
convergence as kappa decreases yields the same statement for

    F(t,a,r)=integral_(q>q_core) m(1-q)^(-epsilon)dx.

Likewise integration over a finite variance interval gives an auxiliary
variance average. Neither statement is a bound for F(t,0,r). Taking theta
to zero produces the genuine theta^(-1) moment cost. Taking a to zero at
fixed theta is not a passage along the above characteristic.

There is a concrete scalar warning which keeps the entropy/deficit relation,
not merely an arbitrary source curve. In the unregularized limit, set
q(a)=1-a for small positive a and let E(a)=eta(q(a)) for a unit mass. Then

    F(a)=a^(-epsilon),
    E_a= -[a^(-epsilon)-d_core^(-epsilon)].

Thus, if theta is at least the coefficient c lambda r^(-sigma), the
stationary scalar curve satisfies

    theta E_a+c lambda r^(-sigma)F<=C,

with bounded E, while F(a) diverges at zero. This is not an actual-law or
target counterexample. It shows exactly why the bounded entropy and the
sign of its heat derivative alone do not give the missing trace estimate.
Additional coupling to the physical kinetic dynamics is essential.

The positive result is therefore the regularization-uniform fixed-radius
inverse-core-deficit inequality with a compatible canonical cutoff and
fully retained killing terms. A signed physical/radius/variance mechanism
which controls the zero-variance trace remains unproved.
