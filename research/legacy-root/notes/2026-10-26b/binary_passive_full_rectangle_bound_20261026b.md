# Full copied-clock rectangle bound for a binary spatial prior

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: auxiliary theorem proved below; independent audit requested.

This extends BPF's scale-diagonal estimate to the ENTIRE positive
current-clock/copy-duration quadrant, in absolute value. It also replaces
linear scalar-amplitude jumps by arbitrary odd uniformly Lipschitz current
jump maps, allowed to differ between the two states and to depend on q.
The result concerns the unconditional passive FIRST VARIATION after the
coefficient-one mixture-defect cancellation in UCE. It is not a bound on
the uncompensated finite posterior-variance increment.

Inputs: `binary_passive_first_variation_scale_bound_20261026b.md`
(8130b0639d7afc1a9838bac80698399ad571e8d9),
`unconditional_clock_entropy_balance_20261026b.md`
(a356f8f9c32197264d407f4c106c30b1e9e71d20), and
`stable_clock_fixed_prior_variance_20261026.md`
(4b7e49783f393cd424866991dc65bc04b9e83907).
The full-rectangle extension was suggested by `/root`; the Schur-complement
split in BFR4 and its absolute bound were derived by this author.
`/root` observed that the same proof applies to arbitrary odd Lipschitz
maps; BFR3 gives that extension without invoking an external concentration
theorem.

## BFR1. Precise theorem

Let alpha in (0,1), sigma=2alpha, and nu(dq)=c_alpha q^(-1-alpha)dq.
Work in one spatial and one velocity dimension. The pre-prior has atoms
Z_0=(-d,0), Z_1=(d,0), probabilities 1-pi,pi with fixed 0<pi<1, and
attached labels L=0,1. Assume d>0. For each q>0 and i=0,1 let
T_(q,i):R->R be an odd measurable map satisfying

    |T_(q,i)(b)-T_(q,i)(b')| <= L_* |b-b'|.

Assume joint measurability needed for the displayed integrals. No lower
Lipschitz bound is needed for this auxiliary estimate. Let the passive
endpoint be Z_i+T_(q,i)(B_q)e_v, where B_q is centered normal of variance q.
The copied stable clock C_h is independent of this endpoint and prior.
At observation covariance Sigma=2a C_h let p,q_col be the pre-observation
state/color densities, m=q_col/p, and p_1,q_1 the endpoint densities. Put

    T_pass(d;q,h,a)
       = integral [2m(q_1-q_col)-m^2(p_1-p)].                 (BFR1.1)

For every fixed 0<a_0<a_1<infinity,

    E_copy integral_0^infinity dh integral_0^infinity nu(dq)
        integral_(a_0)^(a_1) |T_pass(d;q,h,a)| da/a <= C.     (BFR1.2)

The constant depends only on alpha, clock normalization, pi,L_*,a_0,a_1.
It is independent of d, the maps, and any current-clock/copy cutoffs.
By nonnegativity the same bound holds on every subrectangle. A common
spatial or velocity translation of the two atoms does not affect it.
For arbitrary fixed attached real labels, multiply the bound by the square
of their difference (a common additive label shift cancels).

## BFR2. Normalize copy duration, not current-clock length

Write gamma=1+1/(2alpha). The stable kinetic covariance satisfies the
marginal scaling

    C_h law= h^(1/alpha) D_h C_1 D_h,  D_h=diag(h,1).

At each h separately, invertibly rescale observations by
h^(-1/(2alpha)) D_h^(-1). The two atoms become (+/-r,0), where
r=d h^(-gamma). The current displacement becomes J_i with the law of an
odd L_*-Lipschitz function of a normal variable of variance
k=q h^(-1/alpha). The rescaled map may depend on h and k; every estimate
below is uniform over such dependence. The covariance becomes 2a C_1.

The q/h measure transforms exactly as

    dh nu(dq)=c_alpha (dh/h) k^(-1-alpha)dk.                 (BFR2.1)

Thus it suffices to prove, uniformly over all rescaled maps,

    E_copy integral_0^infinity k^(-1-alpha)
          |T_pass(r;k,1,a)| dk
       <=C min(r^(2alpha),r^(-2alpha)),                    (BFR2.2)

with a uniform constant for a in [a_0,a_1]. Importantly, only the marginal
law of C_h is used; no simultaneous scaling of a whole copied-clock path
is assumed.

## BFR3. Conditional Gaussian geometry and two bounds

Fix a positive definite copy covariance

    C=C_1=[[M_2,-M_1],[-M_1,M_0]],
    M_j=integral_0^1 u^j dS_u.

Define the SPATIAL Schur complement and regression ratio

    B=M_2-M_1^2/M_0>0,   mu=M_1/M_0 in [0,1].              (BFR3.1)

This B differs from the vertical Schur complement denoted A elsewhere.
Set delta=(2r,0), beta=(2a C)^(-1)delta, and
D=delta^T(2a C)^(-1)delta. Direct inversion gives

    beta_v=r mu/(a B),   D=2r^2/(a B).                     (BFR3.2)

The pre-posterior is m(o)=logistic(ell+beta^T o), with
ell=log(pi/(1-pi)). Set psi_i(o)=2i m(o)-m(o)^2. Then

    T_pass=E[psi_L(Z_L+G+J_L e_v)-psi_L(Z_L+G)],             (BFR3.3)

where G is normal of covariance 2a C, independent of label and jump.
Logistic derivatives imply sup_o |partial_vv psi_i(o)|<=C beta_v^2.
Oddness centers J_i, and E J_i^2<=L_*^2 k. Taylor's integral remainder
therefore gives

    |T_pass|<=C k beta_v^2<=C k r^2/B^2.                   (BFR3.4)

Also psi_i=i^2-(i-m)^2, so

    |T_pass|<=E_pre(L-m)^2+E_post(L-m)^2<=2.               (BFR3.5)

We need a sharper classification bound in the latter inequality. For an
odd L_*-Lipschitz map J_i=T(B_k), symmetry and |T(b)|<=L_*|b| give

    E exp(t J_i)=E cosh(t T(B_k))
         <=E cosh(t L_* B_k)=exp(t^2 L_*^2 k/2).           (BFR3.6)

Thus the post-observation logit has mean
ell+(2i-1)D/2 and a centered sub-Gaussian fluctuation with variance proxy
D+L_*^2 k beta_v^2. The same holds before the jump with k=0.
For D sufficiently large compared with |ell|, split the classification
loss at correct-sign logit D/8. On the correct side it is at most
exp(-D/4); the other side has probability at most
exp[-c D^2/(D+L_*^2 k beta_v^2)]. For bounded D enlarge the constant,
since D^2/(D+L_*^2 k beta_v^2)<=D. Consequently

    |T_pass|<=C_pi exp[-c_pi D^2/(D+L_*^2 k beta_v^2)]
       <=C exp[-c r^2/(B+k)].                             (BFR3.7)

The last step uses the EXACT identity

    D^2/(D+L_*^2 k beta_v^2)
       =4r^2/(2a B+L_*^2 k mu^2)
       >=c r^2/(B+k),                                    (BFR3.8)

uniformly on the stipulated a interval. This spatial Schur geometry is
what avoids losing powers to the heavy tail of the total copied clock.

## BFR4. Integrate every current-clock scale

For X,Y>0 the elementary split at k=Y/X gives

    integral_0^infinity k^(-1-alpha) min(k X,Y)dk
       = [1/(1-alpha)+1/alpha] X^alpha Y^(1-alpha).         (BFR4.1)

From (BFR3.4--5), without restricting k,

    integral_0^infinity k^(-1-alpha)|T_pass|dk
       <=C r^(2alpha) B^(-2alpha).                        (BFR4.2)

For a complementary bound split the same integral at k=B. If 0<k<=B,
(BFR3.7) is at most C exp[-c r^2/(2B)]. Combining with (BFR3.4), extending
the nonnegative k integral to infinity, and applying (BFR4.1), gives

    integral_0^B k^(-1-alpha)|T_pass|dk
       <=C r^(2alpha) B^(-2alpha)
                       exp[-c(1-alpha)r^2/(2B)]
       <=C r^(-2alpha).                                   (BFR4.3)

Indeed u=r^2/B transforms the last coefficient into
r^(-2alpha) u^(2alpha) exp[-c(1-alpha)u/2], whose supremum over u>0
is finite. If k>=B, then B+k<=2k, so (BFR3.7) instead gives

    integral_B^infinity k^(-1-alpha)|T_pass|dk
       <=C integral_0^infinity k^(-1-alpha)exp[-c r^2/(2k)]dk
       =C r^(-2alpha) integral_0^infinity u^(alpha-1)e^(-c u/2)du
       <=C r^(-2alpha).                                   (BFR4.4)

In particular, this second bound is pointwise in C: NO positive moments
of the copied clock, eigenvalue ratio, or Schur complement are used.
For the first bound, B>=lambda_min(C) because
B=(1,M_1/M_0)C(1,M_1/M_0)^T and that vector has norm at least one.
FPV5 gives E lambda_min(C_1)^(-p)<infinity for every p>0. Averaging
(BFR4.2--4) therefore proves (BFR2.2).

## BFR5. Complete the full-rectangle integral

Tonelli's theorem applies to the absolute integrands. Combining (BFR2.1)
and (BFR2.2), then substituting r=d h^(-gamma), yields

    E integral dh nu(dq) |T_pass(d;q,h,a)|
       <=C integral_0^infinity min((d h^(-gamma))^(2alpha),
                                  (d h^(-gamma))^(-2alpha)) dh/h
       =(C/gamma) integral_0^infinity min(r^(2alpha),r^(-2alpha))dr/r
       =C/(alpha gamma)<infinity.                         (BFR5.1)

Integrating da/a on its fixed finite interval proves (BFR1.2).
The case d=0 is separately trivial if it is interpreted as two hidden
labels at the same state: the pre-posterior is the constant pi, so the
first variation is exactly zero for every q,h. This auxiliary latent-label
interpretation need not correspond to a single-valued spatial coefficient.

## BFR6. Consequence and limitation

The coefficient-one unconditional mixture defect in UCE neutralizes ACS's
binary coding obstruction over the FULL (q,h) quadrant, not merely over
scale-diagonal bands. AVI pays the remaining unchanged-prior Gaussian
insertion. Together the compensated passive current has a finite absolute
budget for this entire binary spatial family, with arbitrary scalar odd
uniformly Lipschitz current maps.

Uniform finiteness is not uniform microscopic cutoff vanishing: as d tends
to zero, its active h/q scales can move toward zero. This theorem has not
proved any estimate for arbitrary continuous or many-atom pre-priors, for
a pair with distinct initial velocities, or for higher-dimensional tail
maps. Mixture posteriors are nonlinear; simply averaging binary estimates
over pairs does not establish the general-prior estimate. Physical-time
occupation, local exit/cutoff bounds and the exact Holder target remain
unresolved.
