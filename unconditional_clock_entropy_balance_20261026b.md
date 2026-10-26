# Unconditional clock entropy: retain the mixture defect and full diffusion

Date: 2026-10-26. Authors: `/root/clock_hessian` and `/root`.
The child derived the unconditional Bregman correction and its full-
coefficient color freezing. The parent independently supplied the
one-sided defect estimate and, concurrently with the child, the absolute
martingale-current payment. The child gives the Minkowski proof below.
Status: complete auxiliary finite-clock balance and uniform error estimates,
self-checked; separate review requested. No full-target closure is claimed.

Read complete sources: FCE `finite_clock_colored_entropy_balance_20261026.md`
(87305722832578d82b6424218b79195bf85bb924), HCF
`full_clock_hessian_color_freezing_20261026b.md`
(c46df761cc32250de463f1af658eb5b6fb5b251c), FCR
`full_clock_color_replacement_20261026b.md`
(ee5580d7671a020f3b6d2cdf5066f05970c1f1c1), FJE
`frozen_jump_source_entropy_20261025b.md`
(3d3c19fd30db2350e166962c7145f1cb0fd156a6), AVI
`amplitude_averaged_vertical_injection_20261026.md`
(700c1ccc00840737c4e2656852ab6e8de2bd6772), and SIC
`solution_color_interpolation_current_20261026.md`
(957a5aada3964f428f389fce9cee75af0ec5a645).

## UCE1. The exact mixture Bregman defect

For positive probability densities p,p_1 and colored densities
0<=q<=p, 0<=q_1<=p_1, put m=q/p, m_1=q_1/p_1 and R(p,q)=integral q^2/p.
The integrated perspective has the exact identity

    R(p_1,q_1)-R(p,q)
      -integral[2m(q_1-q)-m^2(p_1-p)]
                   =integral p_1(m_1-m)^2.                    (UCE1.1)

This follows by expanding the square pointwise. Thus an infinitesimal
Poisson MIXTURE jump has derivative equal to its finite endpoint entropy
change MINUS the nonnegative right side. Conditioning on the actual clock
and then averaging finite entropy changes does not include this defect.
The distinction matters because R is nonlinear.

All densities used below are Gaussian convolutions of finite measures,
so p,p_1 are strictly positive and the identity requires no unsmoothed
phase-space density. Its finite-activity chain rule is justified by
bounded first derivatives of the perspective on 0<=q<=p, exactly as in
RV2/FCE's Gaussian-regularized setting.

## UCE2. Complete finite-clock balance with an unconditional prior

Use FCE1's existing finite actual clock A=[epsilon,Q], the same tail maps,
whole-space classical observable 0<=F<=1, physical equation
partial_r F+v partial_y F+L_A F=-h, and independent FULL copied covariance
C_h. The physical prior P_r in this note is the UNCONDITIONAL law of Z_r;
actual clock times and sizes are not disclosed to the Gaussian observer.
The copied covariance is independent and may still be revealed.

At each fixed physical r and current q, let P^q be the endpoint state law
after the frozen q-jump, starting from P=P_r. For covariance a C_h set

    p=G_(aC_h)*P,             q_col=G_(aC_h)*(F P),
    p_q=G_(aC_h)*P^q,         q_col,q=G_(aC_h)*(F P^q),
    m=q_col/p,                m_q=q_col,q/p_q,
    B_q^true=integral p_q(m_q-m)^2.                            (UCE2.1)

The post-jump color in q_col,q is the actual F at the endpoint, not the
attached old color. Define Ubar(r,h)=E_copy integral_(a0)^(a1) R(P_r,F;aC_h) da/a.
Then the exact balance on positive-h rectangles is

    (partial_r-partial_h) Ubar
      = Ibar + Ebar_disc + Qbar_disc + Cbar_cut - Sbar_h
                                                    - Bbar_true, (UCE2.2)

where all FCE5 terms are evaluated at the SAME unconditional P_r, and

    Bbar_true=E_copy integral da/a integral_A B_q^true nu(dq).

To reconstruct every term: physical transport cancels copied covariance
drift as in FCE3. The continuous physical color drift is still
-2<K_(aC_h)F,L_A F+h>. The actual infinitesimal jump derivative is,
by (UCE1.1), its finite endpoint entropy change minus B_q^true. Decompose
that endpoint change into FCE4's covariance insertion, disclosure, and
true heat-martingale interpolation. The insertion cancels the matched
part of the copied-clock generator; common-covariance disclosure cancels
L_A F; all remaining terms are precisely FCE5's displayed terms and
-Bbar_true. No actual clock-conditioning expectation remains.

This is a direct derivation for the unconditional law, not a claim that
one may remove conditioning from a nonlinear conditional identity.
Finite current activity, positive h, and the stated FCE moment/source
hypotheses justify the operations first with compact cutoffs. The actual
local exit terms and a passage to a full actual clock remain separate
unless supplied by an appropriate construction. The error estimates
below are uniform in the current annulus.

## UCE3. The attached-color defect has a centered small-q bound

Keep P, its fixed prestate label F_0=F(z), and the endpoint state law P^q.
Transport F_0 as a label through the SAME actual endpoint channel, and
write

    m_q^0(o)=E[F_0 | endpoint+N_(2aC_h)=o],
    B_q^0=integral p_q(m_q^0-m)^2.                             (UCE3.1)

Then, uniformly over the pre-prior and its bounded label,

    B_q^0<=C min(1,(q/A_h)^2).                                (UCE3.2)

Here a stays in its fixed positive compact interval and the constants
include the upper derivative bound of the actual odd tail maps.

Proof. Given the hidden prestate, the endpoint displacement J=T_q(B_q)
is centered and subGaussian with variance proxy L^2 q. Compare the joint
hidden-prestate/observation law after this displacement with the joint
law before it, using the SAME covariance Sigma=2aC_h. Whitening reduces
the directional calculation to scalar Gaussian noise of variance
A=(e_v^T Sigma^-1 e_v)^-1=2a A_h. If r=L^2q/A<=1/2, the centered mixture
identity in FJE2 gives

    1+chi^2(Law(J+N_A)||N_A)=E exp(J J'/A)
                                      <=(1-r^2)^-1/2,

with J' an independent conditional copy. Hence joint relative entropy
is at most C r^2 after averaging over the SAME hidden prior. Conditional
relative-entropy chain rule and Pinsker bound the squared difference of
posterior means of a [0,1]-valued label by that joint entropy, averaged
under the post-observation law. This squared difference is B_q^0.
For r>1/2 use B_q^0<=1. This proves (UCE3.2). No derivative of a kernel
coefficient or comparison of different initial priors is used.

## UCE4. Freeze the FULL defect with coefficient one

Let

    e_q(P)=E_(P,B_q)|F(endpoint)-F(prestate)|^2.

Conditional Jensen at the SAME endpoint observation yields
integral p_q|m_q-m_q^0|^2<=e_q(P). Expanding the two defect squares gives

    |B_q^true-B_q^0|<=2 sqrt(e_q(P) B_q^0)+e_q(P).             (UCE4.1)

It is useful to retain this exact coefficient rather than discard half
of the favorable defect. By (UCE3.2), the first term is bounded by
C sqrt(e_q(P)) min(1,Cq/A_h).

Define W_H(q)=E_copy integral_0^H min(1,Cq/A_h)dh. Stable Schur scaling
and E A_1^-alpha<infinity give

    W_H(q)<=C min(H,q^alpha),
    integral_0^infinity W_H(q)^2 nu(dq)<=C H.                 (UCE4.2)

For the first nontrivial bound extend h to infinity, use
A_h =_law h^(1/alpha)A_1, and rescale h=q^alpha A_1^-alpha u.
The resulting integral of min(1,C u^-1/alpha) is finite because alpha<1.
The second bound follows by splitting at q=H^(1/alpha).

Cauchy--Schwarz in q, the exact identity integral e_q(P)nu(dq)=Gamma_P,
and then the trivial integration of e_q prove

    E_copy integral_0^H dh integral_0^infinity nu(dq)
                  |B_q^true-B_q^0|
                   <=C sqrt(H Gamma_P)+H Gamma_P.             (UCE4.3)

A fixed log-amplitude average changes only constants. Current annulus
restriction preserves the bound with its actual Gamma. On physical
occupation of length T and original energy E,

    total full-defect replacement error
                         <=C sqrt(H T E)+C H E.               (UCE4.4)

No eta loss in front of B_q^0 remains. This is a stronger quantitative
version of the elementary one-sided inequality
B_true>=(1-eta)B_0-(eta^-1-1)e_q, whose coefficient loss is unnecessary
once the centered observed-jump estimate is retained.

## UCE5. Pay the martingale-color current absolutely, preserving diffusion

In SIC notation J_s=p E[a_s b_s|O], with |a_s|<=L and
E integral_0^q b_s^2 ds<=e_q(P). Gaussian score differentiation gives

    ||partial_v m_s||_(L2(p))<=C/(rho+A_h)^(1/2),
    ||J_s/p||_(L2(p))<=L (E b_s^2)^(1/2).

Thus the ABSOLUTE current obeys

    2 integral |J_s partial_v m_s|
                  <=C (E b_s^2)^(1/2)/(rho+A_h)^(1/2).        (UCE5.1)

Define M_H(rho)=E_copy integral_0^H (rho+A_h)^(-1/2)dh.
The exact integrability needed for all q and all h is

    integral_0^infinity M_H(rho)^2 rho^-alpha d rho<=C H.       (UCE5.2)

A short proof uses Minkowski in L2(rho^-alpha d rho), then Jensen:

    ||M_H||_2
       <=integral_0^H [E integral_0^infinity
                         rho^-alpha/(rho+A_h)d rho]^(1/2)dh
       =C integral_0^H (E A_h^-alpha)^(1/2)dh
       <=C integral_0^H h^-1/2 dh <=C sqrt(H).

The scalar integral is finite because 0<alpha<1, and the last negative
moment is TCG3. Every interchange is nonnegative. Cauchy--Schwarz in
(q,s), followed by integration of q>=rho, now gives

    E_copy integral_0^H dh integral_0^infinity nu(dq)
                       integral_0^q 2 integral|J_s m_s'| ds
       <=C [integral nu(dq) integral_0^q E b_s^2 ds]^(1/2)
             [integral nu(dq) integral_0^q M_H(q-s)^2ds]^(1/2)
       <=C sqrt(H Gamma_P).                                 (UCE5.3)

The second square is a constant times (UCE5.2); the first is paid by
SIC1.2 and the original Gamma. The physical integral is at most
C sqrt(H T E). No part of the favorable diffusion term was absorbed
or spent in this estimate. The parent and child independently derived
the same conclusion; this proof avoids a separate three-order case split.

## UCE6. The fully retained passive current and the actual remaining term

HCF replaces the true colors in the Hessian and negative diffusion
quadratic forms by F_0 on the SAME current state law, with total error
C sqrt(H T E). UCE5 pays the entire remaining martingale-color current
absolutely. UCE4 freezes the negative mixture defect with coefficient
one, at cost C sqrt(H T E)+C H E.

Consequently (UCE2.2), integrated on a finite physical/copy-h rectangle,
reduces with precisely these paid errors to the PASSIVE expression

    integral_A [I_q^0-B_q^0]nu(dq),                           (UCE6.1)

plus the already listed disclosure, source, and copied-cutoff terms.
Here I_q^0 is the complete frozen attached-color interpolation current,
including its entire negative diffusion. It has the exact endpoint form

    I_q^0=R(P^q,attached F_0;aC_h)
                          -R(P,F_0;a(C_h+qE_v)).              (UCE6.2)

Let T_q^0 denote the first variation of R at the pre-observation pair
under the actual passive endpoint channel. Applying (UCE1.1) once more,

    I_q^0-B_q^0
       =T_q^0 + [R(P,F_0;aC_h)-R(P,F_0;a(C_h+qE_v))].         (UCE6.3)

Thus the unconditioned equation retains a genuine first variation at
one fixed pre-prior rather than the full finite entropy increase from
revealing a clock event. The bracket is AVI's fixed-prior insertion
loss. Formula (UCE6.3) identifies the exact residual to estimate.
It does not prove that the first variation has a favorable sign for
an arbitrary state-dependent kernel.

## UCE7. Relation to the attached-color scale example and scope

For ACS's limiting normalized binary mixture with coincident spatial
means, the pre-observation posterior is the constant pi. Its passive
first variation is exactly zero because the passive jump preserves
both total mass and mean label. Therefore B_q^0 equals the entire
finite endpoint variance gain, and the favorable defect cancels the
positive encoding current exactly after the insertion is accounted for.
This explains why the clock-conditioned ACS frozen-band logarithm is
not by itself an obstruction to the unconditional balance.

For nonzero separation, a quantitative signed first-variation estimate
still needs proof. More generally no full-class microscopic prior
comparison, actual exit estimate, or projected occupation/Hölder bridge
is supplied here. The finite-clock whole-space balance and its error
estimates are exact; extension of the whole balance to a raw full
measurable process is not asserted merely from uniform error bounds.
The copied-clock small-q charge and the signed passive first variation
must be handled together with the actual physical evolution.

The constructive result is that neither a true-color Hessian error,
a true-color defect error, nor the martingale-color current requires
losing the compensating defect or any of the favorable diffusion.
All these payments use original solution energy, with all relevant
clock sizes retained. This leaves a sharper, unconditional signed
residual than FCE's isolated clock-conditioned covariance term.
