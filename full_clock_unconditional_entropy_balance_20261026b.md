# Full-clock unconditional entropy with the complete mixture defect

Date: 2026-10-26. Author: `/root/alternative_analysis`.
Status: complete auxiliary candidate; author checked, separate review
requested. This supplies a direct all-dimensional full-current-clock
version of UCE on the existing original law. No phase moment is assumed.
The full favorable defect and full negative diffusion are retained.

Whole-space global classical color assumptions remain explicit, copied
horizons in the identity stay positive, and actual local exit terms are
not omitted into an error. The target Holder estimate is not proved.

Complete inputs read: `unconditional_clock_entropy_balance_20261026b.md`
(UCE), its focused audit; `square_root_leverage_current_20261026b.md`
(SLC); `full_directional_clock_entropy_balance_20261026b.md` (DFB) and
its repaired L1-BV argument; `all_dimensional_hessian_color_freezing_20261026b.md`
(DCF); `gaussian_perspective_jump_remainder_20261026b.md` (GPJ); AVI,
FPV, HCF and the exact directional law DAC. All new estimates below use
the same independent covariance and original directional normalization.

## UCF1. Actual full law, unconditional prior, and hypotheses

Use exactly DFB1's existing whole-space original kinetic law, Y'=V,
kernel K increment-even and between the original stable bounds, and its
full directional tail representation. Write sigma=2alpha in (0,2),
m(dtheta)=dtheta/2 and nu(dq)=c_sigma q^(-1-alpha)dq. An original SCI
physical-increment cutoff, if part of that already constructed law,
remains fixed and is part of the actual K; there is NO current q cutoff.

Let 0<=F<=1 be globally classical and satisfy

    partial_r F+v dot grad_y F+L_K F=-g,
    sup(|grad_v F|+|D_vv^2 F|+|g|)<infinity.              (UCF1.1)

These individual bounds justify the whole-space identity, including
absolute seam integrability; the quantitative paid-error bounds below
depend instead on the original energy. Initial phase law is any probability
measure without moment conditions. Let P_r be its UNCONDITIONAL actual
law. The Gaussian observer is not informed of actual clock events, sizes,
directions or histories. This differs from DFB's clock-conditioned prior.

Use the independent full copied covariance Markov process C_h of DFB2,
and 0<a_0<a_1<l^2/2, W=log(a_1/a_0). Thus at each h its law is SCM's
full directional kinetic covariance. Set

    Ubar(r,h)=E_copy int_(a_0)^(a_1)
                             R(P_r,F(r,.);a C_h)da/a,
    R(P,b;D)=int [G_(2D)*(bP)]^2/[G_(2D)*P].

The copied covariance is revealed inside this expectation and remains
independent of all actual variables. Its own generator acts by ordinary
finite covariance differences, not by an undisclosed physical mixture.

## UCF2. Full-clock unconditional chain rule without phase moments

For clarity this is a direct proof for the unconditional law, not removal
of conditioning from a nonlinear conditional identity. Use B=[[0,I],[0,0]],
F_t=exp(tB), the comoving prior Ptilde_r=F_(-r)#P_r, and the pure-jump
covariance D_h=F_h C_h F_h^T. DFB2's exact identity is

    R(P_r,F;a C_h)
      =R(Ptilde_r,F(r,F_r .);
                     a F_(-(r+h))D_h F_(-(r+h))^T).      (UCF2.1)

Hold u=r+h fixed. Actual direction F_(-r)e_theta equals copied direction
F_(-u)F_h e_theta. There is therefore no transport derivative to estimate:
the cancellation occurs by this finite coordinate identity for arbitrary
priors and bounded labels.

Fix a positive Gaussian covariance Sigma in these coordinates. For one
actual frozen update let p,q_col and p_1,q_col,1 be its pre/post Gaussian
state and TRUE endpoint-colored densities. The repaired DFB3 argument
proves

    ||p_1-p||_1<=C q ell,
    ||q_col,1-q_col||_1<=C_F q(1+sqrt(ell)+ell),
    ell=xi^T Sigma^(-1)xi, xi=F_(-r)e_theta.             (UCF2.2)

Both norms are also at most two. To reconstruct the essential bound,
expand twice the product F(r,z+e_theta w)phi_Sigma(o-ztilde-xi w),
average with centered W=T(sqrt(q)G), and use E W^2<=L^2q together with
the L1 Gaussian score norms sqrt(ell) and sqrt(2)ell. No derivative of
the state-dependent tail map is taken in its prestate variable.

Integrating (UCF2.2) against the ENTIRE directional clock gives finite
L1 generator norms. Along the comoving flow, the continuous color drift
has L1 norm at most sup|L_K F+g|, which is finite by (UCF1.1), evenness
and bounded F. Consequently the Gaussian-smoothed UNCONDITIONAL state
and colored densities are L1 absolutely continuous in physical time,
with derivatives given by their full generator and color drift. This
follows directly by the original weak Ito identity and Bochner Fubini;
unlike the clock-conditioned densities they have no individual clock jumps.

On |q_col|<=p the perspective has bounded partial derivatives -m^2,2m,
m=q_col/p, and obeys the pointwise Lipschitz estimate

    |q_1^2/p_1-q_0^2/p_0|<=|p_1-p_0|+2|q_1-q_0|.

Therefore its L1 absolutely continuous chain rule is legitimate without
a uniform positive lower bound on p. Equivalently, at a mixture channel
direction (delta p,delta q), its first derivative is
int[2m delta q-m^2 delta p]; the perspective remainder divided by mixture
time tends to zero, dominated by the post density. The exact finite-channel
identity is

    R(p_1,q_1)-R(p,q)
      -int[2m(q_1-q)-m^2(p_1-p)]
                         =int p_1(m_1-m)^2=:B_true>=0.  (UCF2.3)

It follows that the physical full generator contributes its finite endpoint
entropy difference MINUS B_true. The sum of these defects is finite on
positive-h rectangles; GPJ gives the useful direct bound

    B_true<=C[e_(theta,q)+min(q ell,1)],
    e_(theta,q)=E|F_post-F_pre|^2.                       (UCF2.4)

Thus its copied expectation after full theta,q integration is
<=C Gamma_P+C/h at aligned directions. This supplies another justification
of the finite defect term, using original energy and no phase moments.

The pure copied covariance generator has the integrable insertion losses
of RCI. On h in [h_0,H], D_h>=D_(h_0) gives a single random inverse-norm
dominator with all moments. DFB3's partition along r+h=u therefore passes
the two separate integral evolutions to the diagonal: Gaussian covariance
continuity, stochastic continuity of the copied clock, and weak bounded-label
continuity of the actual prior suffice. No temporal continuity of the
measurable kernel is assumed. This proves the combined distributional
chain rule without separately integrating either transport commutator.

## UCF3. Exact direct full-clock balance

At the unconditional physical pre-prior P=P_r and current theta,q use
the actual tail map T and let

    J_(theta,q)(z)=E F(r,z+e_theta T(B_q))-F(r,z).

At covariance a C_h let p,m be the pre-observation state density and
posterior color, and p_(theta,q),m_(theta,q) the actual post-channel
density and posterior TRUE endpoint color. Set

    B_(theta,q)^true=int p_(theta,q)(m_(theta,q)-m)^2.

Let I_(theta,q) be DFB4.1's complete actual heat-interpolation current,
including negative diffusion, coefficient/color Hessian covariance, and
martingale-color current; evaluate every term now at unconditional P_r.
Define Ebar_disc,Qbar_disc,Sbar_g exactly as DFB4, also at unconditional
P_r. Then on h>0,

    (partial_r-partial_h)Ubar
      =Ibar+Ebar_disc+Qbar_disc-Sbar_g-Bbar_true,          (UCF3.1)

where Ibar integrates I_(theta,q), and Bbar_true integrates B_(theta,q)^true,
over E_copy, da/a, m(dtheta)nu(dq), with ALL current sizes included.

The full endpoint change is decomposed into initial Gaussian insertion,
initial color seam, and actual heat interpolation, exactly as in DFB4.
The insertion cancels the ENTIRE copied generator because intensities
and directions match. The common-covariance linear seam cancels L_K F.
The undisclosed physical mixture has the additional negative term
-B_true from (UCF2.3). These are all terms; there is no omitted-copy
charge and no expectation over disclosed actual clock histories.

This uses the SAME original full law at every step. It is not a limit
of solutions of newly re-solved q-cutoff dynamics. The rectangle boundary
terms are exactly

    int_(h_0)^H [Ubar(T,h)-Ubar(0,h)]dh
       -int_0^T [Ubar(r,H)-Ubar(r,h_0)]dr.              (UCF3.2)

They are retained in every integrated use of (UCF3.1).

## UCF4. All-dimensional centered bound for the attached-color defect

Keep the SAME endpoint state law and transport the attached pre-jump
label F_0=F(r,z) through it. Let m_(theta,q)^0 be that posterior color
at covariance 2a C_h, and define

    B_(theta,q)^0=int p_(theta,q)(m_(theta,q)^0-m)^2.

Uniformly over the pre-prior and bounded attached label,

    B_(theta,q)^0<=C min(1,(q/A_h(theta))^2),
    A_h(theta)=[e_theta^T C_h^(-1)e_theta]^(-1).          (UCF4.1)

Here is the all-dimensional proof. Conditional on a hidden prestate,
J=T(sqrt(q)G) is centered and subGaussian of variance proxy L^2q: oddness
gives E exp(tJ)=E cosh(tJ)<=exp(t^2 L^2q/2). For Sigma=2a C_h put
ell=e_theta^T Sigma^(-1)e_theta and r_q=L^2q ell. Completing the Gaussian
square in phase dimension 2d gives, for two independent conditional
copies J,J',

    1+chi^2(Law(e_theta J+N_Sigma)||Law(N_Sigma))
                                             =E exp(ell J J').

SubGaussianity and then the Gaussian-square moment bound give
E exp(ell JJ')<=(1-r_q^2)^(-1/2) when r_q<1. Thus for r_q<=1/2 the
conditional chi-square divergence is <=C r_q^2. This bound is uniform
in prestate; average it in the SAME hidden prior to bound the joint
prestate/observation relative entropy by C r_q^2. The relative-entropy
chain rule bounds the post-observation average posterior relative entropy
by that joint entropy. Pinsker and 0<=F_0<=1 then bound the squared
difference of its posterior means, integrated under p_(theta,q), by the
same quantity. This is exactly B_(theta,q)^0. For r_q>1/2 use B^0<=1.
Since ell=(2a A_h(theta))^(-1), (UCF4.1) follows. Singular priors are
allowed and no derivative in theta or prestate is taken.

## UCF5. Freeze the entire favorable defect with coefficient one

At the SAME endpoint observation, Jensen gives

    int p_(theta,q)|m_(theta,q)-m_(theta,q)^0|^2
                                                 <=e_(theta,q)(P).

Expanding the two squares yields the exact coefficient-one estimate

    |B_(theta,q)^true-B_(theta,q)^0|
       <=2 sqrt(e_(theta,q)(P) B_(theta,q)^0)+e_(theta,q)(P). (UCF5.1)

Put W_(H,theta)(q)=E_copy int_0^H min(1,Cq/A_h(theta))dh. SCM scaling
and the uniform alpha-th inverse moment imply

    W_(H,theta)(q)<=C min(H,q^alpha),
    int_S m(dtheta)int_0^infinity W_(H,theta)(q)^2nu(dq)<=C H. (UCF5.2)

For the nontrivial first bound extend h to infinity and substitute
h=q^alpha A_1(theta)^(-alpha)u. The integral of
min(1,C u^(-1/alpha)) is finite because alpha<1. For the second split
q at H^(1/alpha); the angular measure is finite. All constants are uniform
in theta by SCM's inverse covariance bounds.

Apply Cauchy--Schwarz in the JOINT theta,q measure to the first term of
(UCF5.1), and use exact int e_(theta,q)m nu=Gamma_P for both terms:

    E_copy int_0^H dh int_S m(dtheta)int nu(dq)
                       |B_(theta,q)^true-B_(theta,q)^0|
                          <=C sqrt(H Gamma_P)+H Gamma_P. (UCF5.3)

The finite da/a average changes constants only. If
E=E_actual int_0^T Gamma_K(F)(r,Z_r)dr, physical-time Cauchy--Schwarz gives

    total defect replacement error<=C sqrt(H T E)+C H E. (UCF5.4)

No eta loss occurs before B^0. The complete favorable coefficient one is
preserved, for every d and every alpha in (0,1), with full current and
copied horizons down to zero in this ERROR estimate.

## UCF6. All-dimensional SLC: pay the source current absolutely

Inside the same actual directional heat interpolation write
dM_s=A_s dB_s, |A_s|<=L, and d zeta_s=beta_s dB_s. For residual rho=q-s
the Gaussian directional precision is [2a(rho+A_h(theta))]^(-1). If
J_s=p_s E[A_s beta_s|O], Gaussian scores and conditional Jensen give

    int |2J_s partial_(e_theta)m_s|
       <=C (E beta_s^2)^(1/2)(rho+A_h(theta))^(-1/2).    (UCF6.1)

Define M_(H,theta)(rho)=E_copy int_0^H (rho+A_h(theta))^(-1/2)dh.
Minkowski in L2(rho^(-alpha)d rho), followed by Jensen, gives

    ||M_(H,theta)||_2
       <=int_0^H [E_copy int_0^infinity
                       rho^(-alpha)/(rho+A_h(theta))d rho]^(1/2)dh
       <=C int_0^H (E A_h(theta)^(-alpha))^(1/2)dh
       <=C sqrt(H).                                     (UCF6.2)

The scalar rho integral equals a finite constant times A_h(theta)^(-alpha).
The last bound is uniform in theta by SCM. Hence Tonelli yields

    int_S m(dtheta)int nu(dq)int_0^q M_(H,theta)(q-s)^2ds
       =(c_sigma/alpha)int_S m(dtheta)int_0^infinity
                            M_(H,theta)(rho)^2rho^(-alpha)d rho
       <=C H.                                            (UCF6.3)

The Brownian color isometry gives int_0^q E beta_s^2 ds<=e_(theta,q)(P).
Integrating (UCF6.1) first in the independent copy and h, then applying
Cauchy--Schwarz over theta,q,s, proves

    E_copy int_0^H dh int_S m(dtheta)int nu(dq)int_0^q ds
                   int |2J_s partial_(e_theta)m_s|
                             <=C sqrt(H Gamma_P).        (UCF6.4)

On physical occupation this is C sqrt(H T E). NO part of the negative
diffusion is absorbed or spent. No current-size cap or lower copied-h
cutoff is used; there is no exceptional sigma=1 case.

## UCF7. The exact remaining full-clock passive first variation

DCF freezes true colors to their attached pre-jump F_0 in BOTH Hessian
and diffusion currents at cost C sqrt(H T E). UCF6 pays the complete
martingale-color current absolutely, and UCF5 freezes the complete
mixture defect with coefficient one. The disclosure/source bounds are
the all-dimensional DFB5 estimates, valid at the unconditional prior:

    int |Ebar_disc|<=C sqrt(H T E),
    int Qbar_disc<=W H E,
    int |Sbar_g|<=2 W H E_actual int_0^T |g(r,Z_r)|dr.

Thus on each positive-h rectangle the only interior passive expression
left, apart from these explicitly paid terms, is the FULL-clock integral

    int_S m(dtheta)int_0^infinity [I_(theta,q)^0-B_(theta,q)^0]nu(dq).

The entire negative diffusion remains in I^0. Its exact endpoint form is

    I_(theta,q)^0=R(P^(theta,q),attached F_0;a C_h)
                        -R(P,F_0;a(C_h+q e_theta e_theta^T)).

Let T_(theta,q)^0 denote the first variation of the perspective at the
pre-observation pair under this passive state channel. The exact identity
(UCF2.3) gives

    I_(theta,q)^0-B_(theta,q)^0
       =T_(theta,q)^0
          +R(P,F_0;a C_h)-R(P,F_0;a(C_h+q e_theta e_theta^T)). (UCF7.1)

This is UCE's signed residual on the ACTUAL FULL unconditional law, with
no current-cutoff obligation remaining. Its insertion part has the
fixed-prior amplitude telescope bound; its passive first variation has
no sign asserted here for a general state-dependent kernel. General
evolving priors remain materially different from a two-point fixed prior.

The identity itself stays on h>=h_0>0. Its paid errors admit h_0=0 by
the bounds above; no absolute h=0 integrability or coercive sign is claimed
for the separate passive terms. All four entropy boundary edges remain
as in (UCF3.2). Actual local stopping/exit contributions are not part of
this whole-space statement and require their own retained records.
Likewise global classical assumption (UCF1.1) is used as stated; it is not
derived from an energy bound. The original full target remains unresolved.
