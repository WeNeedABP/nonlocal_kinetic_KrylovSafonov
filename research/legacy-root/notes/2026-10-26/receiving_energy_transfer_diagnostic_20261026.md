# Receiving velocity energy: a sharp snapshot obstruction and truncated repair

Date: 2026-10-26. Author: `/root/clock_variance/receiving_energy`.
Status: complete auxiliary calculation, author checked. This is a statement
about one velocity slice, not a solution or counterexample to the kinetic
Holder target. No actual-time persistence or solution construction is asserted.

Write sigma=2s in (0,2). For a source-dependent stable kernel set

    Gamma_K f(v)=integral_R |f(z)-f(v)|^2 K(v,z) dz.

The research interface in SWG controls this quantity at actual source velocities.
The stable lower bound then pays receiving VALUE differences on a bounded
receiving interval. It does not pay the complete energy at those receiving
velocities. The following obstruction already has the constant kernel
K(v,z)=|z-v|^(-1-sigma), hence lambda=Lambda=1 and increment evenness.

## RET1. Vanishing source energy can coexist with divergent receiving energy

Fix a smooth cutoff 0<=chi<=1, supported in (1/8,5/8), equal to one on
[1/4,1/2]. Fix a smooth compactly supported probability density H in (-3/4,3/4)
such that H>=h_0>0 on [1/4,1/2]. For n large and 0<a_n<=1 define

    f_n(u)=(a_n/2) chi(u) [1+sin(nu)].                 (RET1.1)

These functions are smooth, satisfy 0<=f_n<=a_n, and vanish near the source
v=0. Consequently

    Gamma_K f_n(0)
       <=a_n^2 integral_(1/8)^(5/8) u^(-1-sigma)du
       =C_sigma a_n^2.                              (RET1.2)

For a direct receiving lower bound take I=[5/16,7/16], of length 1/8,
and W_n=[pi/(2n),pi/n]. If n>=16pi, then u and u+w both belong to
[1/4,1/2] whenever u in I and w in W_n. Thus

    |f_n(u+w)-f_n(u)|^2
       =a_n^2 sin^2(nw/2) cos^2(nu+nw/2)
       >=(a_n^2/2) cos^2(nu+nw/2).

For every real phase theta,

    integral_I cos^2(nu+theta)du
       >=|I|/2-1/(2n)>=1/32

when n>=16. Tonelli and restriction to positive increments W_n give

    integral H(u) Gamma_K f_n(u)du
       >=(h_0 a_n^2/64) integral_(pi/(2n))^(pi/n) w^(-1-sigma)dw
       =c_sigma,H a_n^2 n^sigma,                    (RET1.3)

where c_sigma,H=(h_0/64)(2^sigma-1)/(sigma pi^sigma)>0.

Choosing a_n=n^(-sigma/4) makes the source energy tend to zero, the receiving
energy tend to infinity, and even the uniform norm tend to zero. Hence neither
the source energy nor source energy together with a fixed L-infinity bound
controls the full receiving energy by any modulus vanishing with the source
energy. Every source and receiving velocity used lies strictly inside B_1.

The weighted receiving-value defect still satisfies the expected bound

    integral H(u)|f_n(u)-f_n(0)|^2du <=C a_n^2.

Thus the failure is specifically the upgrade from receiving values to receiving
fractional energy, not a failure of SWG's receiving-value replacement.

## RET2. A uniform energy transfer above an increment cutoff

Here K may depend measurably on its source. Suppose that the stable bounds
lambda |z-u|^(-1-sigma)<=K(u,z)<=Lambda |z-u|^(-1-sigma)
hold at a source v with |v|<=R and at every u in the support of H, where
H>=0 is bounded, supported in [-r,r], and has finite mass m_H. No symmetry
between K(u,z) and K(z,u), or regularity of K, is used. Let D=R+r and let
0<epsilon<=1. Define

    Gamma_K^epsilon f(u)
       =integral_(|z-u|>=epsilon) |f(z)-f(u)|^2 K(u,z)dz.

For every bounded measurable f,

    integral H(u) Gamma_K^epsilon f(u)du
       <=C epsilon^(-sigma) Gamma_K f(v),           (RET2.1)

where C depends only on sigma,lambda,Lambda,R,r,||H||_infinity,m_H.
If the right side is infinite, the assertion is interpreted in the extended
nonnegative sense. All steps below use Tonelli, so no unstated integrability
or coefficient differentiation is required.

Proof. Put g(z)=f(z)-f(v). The inequality
|g(z)-g(u)|^2<=2|g(z)|^2+2|g(u)|^2 reduces the left side to two terms.
The term containing g(u) is at most

    (4Lambda/sigma)epsilon^(-sigma) integral H(u)|g(u)|^2du
       <=C epsilon^(-sigma) Gamma_K f(v),           (RET2.2)

since, for u!=v in the receiving support,
H(u)<=||H||_infinity D^(1+sigma)lambda^(-1)K(v,u).
The case D=0 is trivial because a bounded density supported at one point has
zero mass; otherwise the displayed comparison is legitimate.

For the other term define

    W_epsilon(z)=Lambda integral H(u)
                     1_(|z-u|>=epsilon)|z-u|^(-1-sigma)du.

Let A=max(1,2D). If 0<|z-v|<=A, integration over all u gives

    W_epsilon(z)
       <=(2Lambda||H||_infinity/sigma)epsilon^(-sigma)
       <=C epsilon^(-sigma) K(v,z).

The second inequality follows from K(v,z)>=lambda A^(-1-sigma).
If |z-v|>A, then |u-v|<=D<|z-v|/2 on the receiving support, so

    W_epsilon(z)<=Lambda m_H 2^(1+sigma)|z-v|^(-1-sigma)
                <=C K(v,z)
                <=C epsilon^(-sigma)K(v,z).

The point z=v is irrelevant to Lebesgue integration (and g(v)=0).
Therefore 2 integral |g(z)|^2 W_epsilon(z)dz is also bounded by the
right side of RET2.1, completing the proof.

## RET3. The cutoff loss has the sharp power

Use RET1 with any fixed positive amplitude a_n=a. Its source energy has
both upper and lower bounds c a^2<=Gamma_K f_n(0)<=C a^2 for large n.
For the lower bound, restrict to I and use

    integral_I [1+sin(nu)]^2du
       =3|I|/2+O(1/n)>=|I|

for n sufficiently large; u^(-1-sigma) is bounded below on I.
Set epsilon_n=pi/(2n). The increments used in RET1.3 all lie above this
cutoff. Hence

    integral H Gamma_K^(epsilon_n) f_n
        >=c a^2 epsilon_n^(-sigma).

The ratio of truncated receiving energy to source energy is therefore at
least c epsilon_n^(-sigma). No uniformly smaller power of epsilon can
replace the loss in RET2.1 under only its assumptions.

## RET4. Precise effect on the physical-clock route

Applied separately at each actual (S,X,V), RET2.1 can be integrated against
the nonnegative actual occupation/survival measure. Thus a source-energy
budget E yields the receiving estimate

    E_actual integral xi_r integral H(u)
        Gamma_K^epsilon f(S_r,X_r,u)du dr
           <=C epsilon^(-sigma) E.                 (RET4.1)

It genuinely preserves the physical clock and the actual spatial source.
For example epsilon=E^theta with 0<theta<1/sigma makes the right side
tend to zero. However the omitted increments |z-u|<epsilon have no bound
from these data, by RET1 and the sharpness calculation. Passing to the full
receiving generator or to COR2 would require an additional argument that
controls these omitted increments, their signed contribution, or the action
of the actual solution on the relevant clock current.

Taking f_n independent of time and position would force h_n=-L f_n in the
kinetic equation; no uniform bound on that source is established here.
Accordingly RET1 is not an admissible counterexample to the target Holder
estimate, nor to a stronger estimate that uses further PDE information.

## RET5. Even a smooth receiving average of the full generator can diverge

The same obstruction can persist after signed averaging of the receiving
generator when its source dependence is allowed to be rough on the oscillation
scale. This directly tests the proposed passage from outgoing energy to the
physical-clock derivative along a receiving characteristic.

Keep chi from RET1 but now take H to be a smooth probability density supported
in a compact interval J strictly inside (1/4,1/2). Fix 0<eta<1 and put

    b_n(u)=1+eta sin(nu),
    K_n(u,z)=b_n(u)|z-u|^(-1-sigma),
    f_n(u)=(a_n/2)chi(u)[1+sin(nu)].                  (RET5.1)

These are smooth increment-even kernels with the FIXED ellipticity tuple
lambda=1-eta and Lambda=1+eta. At v=0, b_n(0)=1, so RET1.2 still gives
Gamma_(K_n)f_n(0)<=C a_n^2. Write L_0 for the unit-coefficient stable operator.
The elementary symmetric second-difference calculation gives

    L_0 sin(nu)=-c_sigma n^sigma sin(nu),
    c_sigma=2 integral_0^infinity (1-cos r)r^(-1-sigma)dr in (0,infinity).

For u in J, both chi(u)=1 and the distance to the set where chi differs from
one have fixed positive margins. The tail integral outside that margin then
shows, uniformly in n and u in J,

    L_0 f_n(u)=(a_n/2)[-c_sigma n^sigma sin(nu)+R_n(u)],
    |R_n(u)|<=C.                                    (RET5.2)

Indeed R_n is the sum of L_0 chi and the correction
integral (chi(z)-1)sin(nz)|z-u|^(-1-sigma)dz; neither has a diagonal
singularity on J and both are bounded by fixed tail integrals.
Repeated integration by parts against compactly supported smooth H gives,
for every integer N,

    integral H(u)sin(nu)du=O_N(n^(-N)),
    integral H(u)sin^2(nu)du=1/2+O_N(n^(-N)).

Multiplying RET5.2 by H(u)b_n(u) and integrating therefore yields

    integral H(u)L_(K_n)f_n(u)du
       =-(eta c_sigma/4)a_n n^sigma+O(a_n)
           +O_N(a_n n^(sigma-N)).                  (RET5.3)

For example a_n=n^(-sigma/4) gives a signed average tending to minus
infinity, despite source energy and the uniform norm both tending to zero.
Thus replacing the full receiving energy by a smoothly averaged receiving
generator does not automatically remove the interface failure. RET5 uses
fixed small contrast if eta is chosen small; it does not refute the existing
small-contrast Holder theorem, since the snapshot family is not supplied
with a uniformly bounded kinetic source or an actual-time persistence proof.

## Verification

Self-check reconstructed the trigonometric lower bound, all support margins,
the two-region kernel comparison in RET2, and the cutoff scaling in RET3.
No numerical experiment or external theorem is used. A separate reviewer
may inspect these elementary arguments before upgrading the status.
