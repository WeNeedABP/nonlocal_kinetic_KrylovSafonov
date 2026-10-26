# The unconditional defect removes the binary coding logarithm

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: auxiliary theorem with complete written proof, self-checked; separate audit requested.

For ACS's two spatial atoms and scalar-amplitude kernel, the full
unconditional mixture defect changes the logarithmically large frozen
endpoint current into a uniformly integrable passive FIRST VARIATION.
This is a quantitative positive test of UCE, not a general-prior estimate.
It uses the full signed cancellation and would fail if a fixed fraction
of the favorable defect were discarded.

Complete inputs read: ACS `attached_color_scale_telescope_obstruction_20261026b.md`
(4e08705ddb80d22d20ae719afa62360cbb2a96c1), UCE
`unconditional_clock_entropy_balance_20261026b.md`
(a356f8f9c32197264d407f4c106c30b1e9e71d20), AVI
`amplitude_averaged_vertical_injection_20261026.md`
(700c1ccc00840737c4e2656852ab6e8de2bd6772), and FPV
`stable_clock_fixed_prior_variance_20261026.md`
(4b7e49783f393cd424866991dc65bc04b9e83907).

## BPF1. Exact first variation and theorem

Use ACS's binary prior P_d on (-d,0),(d,0), fixed mixing weights
1-pi,pi with 0<pi<1, attached labels L=0,1, and endpoint displacement
c_L B_q with 0<c_0<c_1. Fix 0<a_0<a_1<c_0^2/2. Let P_d^q be this
passive endpoint joint law of state and attached label. At covariance
a C_h denote the pre-observation densities by p,q_col and the passive
post-observation densities by p_1,q_1. Set m=q_col/p and

    T(d;q,h,a)
      =integral [2m(q_1-q_col)-m^2(p_1-p)].                    (BPF1.1)

This is the genuine unconditional mixture first variation from UCE6.
It is not the finite endpoint posterior-variance increment.
For sigma=2alpha in (0,2), the full scale-diagonal bound is

    E_copy integral_0^infinity nu(dq)
      integral_(q^alpha)^(2q^alpha) dh
      integral_(a_0)^(a_1) |T(d;q,h,a)| da/a <= C,             (BPF1.2)

uniformly for every d>0. Constants may depend on sigma, clock normalization,
pi,c_0,c_1,a_0,a_1, but not on d or on current-clock cutoffs.

## BPF2. Normalize the kinetic scale

As in ACS3 put p_*=alpha+1/2=(1+sigma)/2. The invertible observation
rescaling at h=q^alpha u gives

    E_copy |T(d;q,q^alpha u,a)|
              =E_copy |T(d/q^p_*;1,u,a)|.                    (BPF2.1)

Define

    K(r)=E_copy integral_1^2 du integral_(a_0)^(a_1)
                                     |T(r;1,u,a)| da/a.

We prove

    K(r)<=C min(r^2,r^-sigma),     r>0.                        (BPF2.2)

Then nu(dq)dh becomes c_alpha dq/q du, and the substitution r=d/q^p_*
yields

    left side of (BPF1.2)
       =c_alpha integral_0^infinity K(d/q^p_*)dq/q
       <=(C/p_*) integral_0^infinity min(r^2,r^-sigma)dr/r
       =(C/p_*)(1/2+1/sigma)<infinity.

Thus it suffices to establish the two elementary binary-Gaussian bounds.

## BPF3. Small normalized separation: centering gives r^2

Fix u in [1,2], a in [a_0,a_1] and a positive realization C=C_u.
Set Sigma=2a C, delta=(2r,0), beta=Sigma^-1 delta and
D=delta^T Sigma^-1 delta. The common-covariance binary posterior is

    m(o)=logistic(k+beta^T o),   k=log(pi/(1-pi)).

For i=0,1 define psi_i(o)=2i m(o)-m(o)^2. The first variation is

    T=E[psi_L(Z_L+G+c_L B_1 e_v)-psi_L(Z_L+G)],                (BPF3.1)

where Z_i=((-1)^(1-i)r,0), G~N_Sigma, and B_1 is independent standard
normal. Differentiating the logistic function gives

    |partial_vv psi_i(o)|<=C beta_v^2

uniformly in o. Since the added displacement is centered and has
variance c_i^2, Taylor's integral remainder in (BPF3.1) yields

    |T|<=C beta_v^2<=C r^2 ||C^-1||^2.

FPV5's two separated clock intervals give all negative moments of the
least eigenvalue of C_u, uniformly for 1<=u<=2. Averaging therefore gives

    K(r)<=C r^2.                                              (BPF3.2)

No derivative of the spatial coefficient c_d is used.

## BPF4. Large normalized separation: posterior classification is stable

Rewrite psi_i=i^2-(i-m)^2. Since the mean of L^2 is unchanged by a
passive jump,

    |T|<=E_pre(L-m(O))^2+E_post(L-m(O))^2.                    (BPF4.1)

Both terms use the SAME pre-observation logistic m. Under label i the
logit W=k+beta^T O has mean k+(2i-1)D/2. Its variance is D before the
jump, and D+c_i^2 beta_v^2 after it.

For D large compared with the fixed |k|, the correct-sign logit mean
is at least D/4. Split the loss at correct-sign logit D/8. On that event
the squared logistic classification error is at most exp(-D/4); the
complement has Gaussian probability at most
exp[-c D^2/(D+c_i^2 beta_v^2)]. For bounded D the trivial bound one
is absorbed by a constant depending only on pi. Thus, for both pre-
and post-jump laws,

    E[(i-m(O))^2 | L=i]
       <=C_pi exp[-c_pi D^2/(D+c_i^2 beta_v^2)],               (BPF4.2)

where the pre-jump case has c_i=0.

Write C=[[M_2,-M_1],[-M_1,M_0]], with M_j=integral_0^u s^j dS_s
and S_u=M_0. Direct substitution gives

    D^2/(D+c_i^2 beta_v^2)
       =4r^2 M_0^2/[2a M_0 det C+c_i^2 M_1^2].              (BPF4.3)

Since det C<=M_2 M_0, M_1^2<=M_2 M_0, and M_2<=u^2 M_0<=4M_0,

    D^2/(D+c_i^2 beta_v^2)
       >= r^2/(2a M_0+c_i^2)
       >=c r^2/(1+S_u).                                     (BPF4.4)

The same lower bound covers the pre-jump variance. All constants are
uniform on the fixed u,a ranges.

The positive stable clock has P(S_u>R)<=C R^-alpha for R>=1,
uniformly on 1<=u<=2. This follows directly from its Laplace transform:
(1-e^-1)P(S_u>R)<=1-E exp(-S_u/R)<=C R^-alpha.
Consequently, for r>=1,

    E exp[-c r^2/(1+S_u)]<=C r^-2alpha.                       (BPF4.5)

For example split S_u into S_u>=r^2 and the dyadic intervals below
r^2. The tail contributes C r^-2alpha; the lower intervals give that
same factor times the convergent sum
sum_(j>=0) 2^(alpha j)exp(-c'2^j), with the final S_u<=1 part
exponentially small. Equations (BPF4.1--5) prove

    K(r)<=C r^-sigma,     r>=1.                               (BPF4.6)

Together with (BPF3.2) this is (BPF2.2) and proves the theorem.

## BPF5. What changed relative to ACS and what did not

ACS's finite endpoint current has a positive constant limit when the
normalized spatial separation r tends to zero. Its integral over q/h
scales therefore grows like log(1/d). Here the unconditional first
variation is O(r^2) at small r: the favorable mixture Bregman defect
removes precisely the instantaneous variance-encoding gain. At large r,
the pre-posterior already distinguishes the spatial labels, and its
classification loss after a bounded-variance jump decays polynomially
after stable-copy averaging. Both ends are now integrable.

The Gaussian insertion term in UCE6.3 also has a uniform all-q/all-h
bound by AVI. Hence the FULL compensated passive current I_q^0-B_q^0,
restricted to these diagonal bands, is uniformly integrable for this
binary scalar-amplitude family. A fixed fractional retention of B_q^0
would leave a positive fraction of ACS's logarithm and would miss this
cancellation; UCE4's coefficient-one freezing is substantive.

This theorem does not extend the estimate to arbitrary continuous
pre-priors, arbitrary tail maps, or every (q,h) rectangle. Its uniform
finite budget also does not imply uniform vanishing of the microscopic
cutoff: for d decreasing, the contributing band can move to
q comparable to d^(1/p_*). Thus actual physical-time evolution, general
prior mixing, local exits and the target Holder conclusion remain open.
The result does provide a complete positive calculation showing that the
new unconditional defect neutralizes the specific frozen-band obstruction
that survived HCF.
