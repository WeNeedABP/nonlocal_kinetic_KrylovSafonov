# A positive clock-moment tensor for actual Galilean records

Date: 2026-10-25. Author: /root/solution_overlap.
Status: auxiliary derivation, author checked; independent review requested.
Dependencies: audited FGR joint phase BV and the integrated-receiving
parameter calculation in audited SGC. This is one-dimensional.

The conclusion is a uniform integral of phase-density squared times
conditional CLOCK VARIANCE. It is not a lower bound on clock affinity.

## GCT1. A bounded positive convex-primitive flux

Choose FGR's beta with p_0<beta<min(1,sigma), and set p=1+beta.
In the stated VS/SVB choice one has p>sigma: this is automatic for
sigma<=1, and for sigma>1 follows from p_0>sigma-1.

Keep the bounded source |V|<R, receiving support |u|<=r_*, D=R+r_*,
and choose a small-jump calculation cutoff L>2D. Choose an odd bounded
nondecreasing function h_beta which equals sign(z)|z|^beta on
|z|<=D+L, and is smoothly flattened outside a larger interval. Its
primitive Phi_beta(z)=integral_0^z h_beta(a)da is convex and equals
|z|^p/p on |z|<=D+L.

For the actual original even kernel at a fixed source v, define

    A_beta,v(z)=integral_0^L
       [Phi_beta(z+w)+Phi_beta(z-w)-2Phi_beta(z)]K_v(w)dw.
                                                               (GCT1.1)

For |z|<=D this flux has uniform bounds

    0<c_A<=A_beta,v(z)<=C_A<infinity.                (GCT1.2)

The upper bound follows from the uniform p-Hölder second difference of
|z|^p and integral_0^L w^(p-1-sigma)dw<infinity. For the lower bound,
strict convexity gives a positive uniform minimum of the second difference
on |z|<=D and w in [L/2,L]; use the original lower kernel on that annulus.
All constants may depend on the fixed D,L,beta and ellipticity parameters.

As a distribution in the receiving u, holding the source v and its kernel
fixed, one has

    L_(|w|<L) h_beta(v-u)=-partial_u A_beta,v(v-u).

Thus integration against a smooth receiving test Phi(u) gives the exact
positive-flux formula

    integral Phi(u)L h_beta(v-u)du
                     =integral A_beta,v(v-u)Phi'(u)du. (GCT1.3)

The original large jumps are retained as a bounded tail source because
h_beta is bounded. The integrated observable is smooth in v by convolution
against H(u)F(x-us,u); no pointwise nonsmooth generator is asserted at v=u.

## GCT2. Fractional pressure gives a finite-divergence PSD clock tensor

Use backward physical time S>=0 and the same bounded-hazard survival xi
and fixed BV gate a in all following measures. The proof of FGR's shifted
BV estimate uses only 0<=h<=q for this survival factor, so it applies with
an ordinary observation hazard as well as the pressure-reset hazard.

Let M, M_S be the phase measures with weights
xi a H(u)|V-u|^p and S times that weight, placed at (X-uS,u).
FGR gives uniformly bounded BV(R^2) densities for both. Define Q,Q_S,Q_S2
by replacing |V-u|^p with A_beta,V(V-u), and multiplying respectively by
1,S,S^2.

The integrated h_beta observable, using GCT1.3, gives exactly the same
phase current structure as SGC:

    partial_y(M+Q_S)-partial_u Q=R_0,
    partial_y(M_S+Q_S2)-partial_u Q_S=R_1,          (GCT2.1)

where R_0,R_1 are finite signed measures with structural total variations.
The second equation is the first with clock weight S; its time derivative
and bounded hazard terms are retained in R_1. Bounded endpoints, the H'
flux and the original large-jump tail are retained in both sources.

The symmetric matrix of phase measures

    T=[[Q_S2,-Q_S],[-Q_S,Q]]                        (GCT2.2)

is positive semidefinite, since it is the integral of
(S,-1) tensor (S,-1) against the positive Q clock measure. Its row
divergence is

    Div T=(R_1-partial_y M_S, -R_0+partial_y M).     (GCT2.3)

This is a uniformly bounded finite measure because M and M_S are jointly
BV. This step avoids the unknown sign of the mixed M/Q determinant in
SGC5: the fractional pressure has been moved into a controlled divergence
source, leaving a genuinely positive clock-moment tensor.

Let P denote the raw receiving record with weight xi a H(u)drdu; the
actual ordinary rate-q reset record is qP. By GCT1.2, Q is comparable to
P with the same gate and survival. In particular its phase marginal is
absolutely continuous, and

    sup_u integral Q(y,u)dy<=C_A T||H||_infinity.    (GCT2.4)

Its clock moments satisfy |Q_S|<=S_max Q and Q_S2<=S_max^2 Q. All phase
supports are contained in one fixed compact set.

## GCT3. An elementary interaction bounds conditional clock variance

For completeness, no general compensated-integrability theorem is needed.
Convolve all entries of T in both phase variables by one positive smooth
kernel. Write the resulting matrix as [[S,m],[m,q]]. Positivity and the
bounded clock range give q>=0, |m|<=S_max q, S<=S_max^2 q, while
sup_u integral q(y,u)dy<=C_mass uniformly in the smoothing scale.

The two row-divergence equations are

    partial_u q+partial_y m=F_0,
    partial_u m+partial_y S=F_1,

with uniformly bounded total L1 norms of the smoothed sources. Set
P(u,y)=integral_(-infinity)^y q(u,z)dz, so 0<=P<=C_mass, and
I(u)=integral P(u,y)m(u,y)dy. Direct integration by parts gives

    I'(u)=integral(qS-m^2)dy
          +integral F_0^cum(u,y)m(u,y)dy
          +integral P(u,y)F_1(u,y)dy.               (GCT3.1)

All quantities have compact phase support after an arbitrarily small
smoothing, so I vanishes at the two ends of the u integration. The error
terms have total absolute value at most

    C_mass[S_max||F_0||_L1+||F_1||_L1].

For the first term use |F_0^cum(u,y)|<=integral|F_0(u,z)|dz and the
uniform y-mass bound of |m|. Consequently

    integral det(T_smoothed)dydu<=C.               (GCT3.2)

The entries of T have phase densities by GCT1.2 and the ordinary-record
absolute continuity. At their common Lebesgue points, smoothing converges
entrywise. Positivity and Fatou yield the actual-density estimate

    integral [Q Q_S2-Q_S^2]dydu<=C.                (GCT3.3)

Disintegrating Q over its physical clock identifies the integrand as

    Q(y,u)^2 Var_Q(S | y,u).                       (GCT3.4)

The same bound holds for P, and up to the fixed q^2 factor for the actual
ordinary reset record qP. Indeed the JOINT
clock-phase measures satisfy c_A P<=Q<=C_A P, and

    det T_Q=(1/2) integral integral (s-t)^2 Q_z(ds)Q_z(dt)
                 >=c_A^2 det T_P,    z=(y,u).

This directly avoids any unjustified comparison of normalized conditional
clock densities.

## GCT4. Scope and next question

This is a full-original-noise, finite-divergence clock tensor. A likelihood
cap represented by a legitimate pre-reset stop is permitted in the same
actual moment proofs. No source density or coefficient derivative is used.

The estimate is an UPPER bound on clock spread weighted by phase density.
Disjoint singular clock laws may both have positive finite variance, and
large phase density may coexist with a narrow clock law. Thus GCT3 does
not prove conditional clock entropy, affinity, or physical-clock overlap.

The next source-specific question is whether the audited SWG receiving-label
identity, together with this positive clock tensor and the common-bin
Galilean record lower bounds, controls the label's conditional clock
variance. Any such argument must retain the actual joint clock measures
and the gradient-error norm in SWG; phase UI alone does not supply it.
