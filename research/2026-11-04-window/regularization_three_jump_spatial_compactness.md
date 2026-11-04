# Strong spatial compactness for the multidimensional three-jump class

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Abbreviation: TSCM. Status: complete auxiliary candidate.

Input TJK: `regularization_three_jump_phase_krylov.md`, frozen blob
`bfce06ef4905bb8bc576904d68816798a19d95c0`, independently audited in
`challenge_audit_three_jump_phase_krylov.md`, blob
`c45fd495cb6c1738452cfe7cb2ebb920344a061d`.
Input ASC: `regularization_annular_clock_spatial_compactness.md`, frozen
`956ff12f5791bd8fce32f31b34d015bc9738cc38`, independently audited in
`challenge_audit_annular_spatial_compactness.md`, blob
`67650ede61ca099d39543d742d3ffae1ce9e7f15`.

The primary averaging theorem is Perthame--Souganidis (1998), Theorem 2
and the time-derivative Remark 4 following Theorem 1:
<https://www.numdam.org/item/10.1016/s0012-9593(98)80108-0.pdf>.
ASC checked its exact scope. This note repeats the dimension-dependent
measure-source reduction explicitly and applies it only to the adapted
monotone population N>=3 from TJK.

## TSCM1. All-dimensional compact-measure source reduction

Let `y=(t,x)` in R^(d+1), `v` in R^d, and
`T=partial_t+v dot grad_x`. Suppose f_n are supported in one fixed
compact set and bounded in L^q, q>1, and satisfy

    T f_n=sum_(|beta|<=m) partial_v^beta nu_(beta,n),   (TSCM1)

where the nu are compactly supported signed measures with uniformly
bounded total variation. For every smooth compactly supported velocity
test phi, the averages `int f_n(y,v)phi(v)dv` are relatively compact
in L^r_loc(R^(d+1)) whenever

    1<r<min(q,1+1/d).                                (TSCM2)

To verify this from the primary theorem, choose a smooth low-frequency
cutoff chi(xi), equal to one near zero in R^(d+1), and write P_hi for
the y-multiplier with symbol 1-chi. The complementary low-frequency
averages are compact locally by convolution with a Schwartz kernel
and the uniform compactly supported L^r bound.

For ell=0,...,d use the high-frequency inverse-divergence kernel

    Fourier(K_ell)(xi)=-i xi_ell |xi|^(-2)[1-chi(xi)]. (TSCM3)

It has an order-one potential singularity `C|y|^(-d)` at the origin
and rapid decay at infinity. Hence it belongs to L^r exactly in the
needed range `1<r<(d+1)/d`. Moreover
`sum_ell partial_(y_ell)K_ell=P_hi`.

Let

    J(v)=2^(-d) exp(-sum_i |v_i|),
    P_v=product_(i=1)^d(1-partial_(v_i)^2).

Then P_v J=delta_0 and J belongs to every finite L^r. The tensor kernels
K_ell tensor J therefore belong to L^r in all variables. Set

    H_(beta,ell,n)=(K_ell tensor J)*nu_(beta,n).

The families H are strongly compact in L^r: fixed-kernel translation
continuity is uniform under convolution with bounded measures, and
their tails are uniform because the measures have common compact
support. This is the Frechet--Kolmogorov criterion.

The high-frequency equation becomes exactly

    T(P_hi f_n)
       =sum_(beta,ell) partial_(y_ell) partial_v^beta
                                              P_v H_(beta,ell,n). (TSCM4)

Expanding P_v adds finitely many velocity derivative orders and no
additional y derivative. The right side is thus precisely a finite
sum of full spatial or time derivatives of velocity derivatives of
compact L^r data. The cited Theorem 2 and its time-source remark give
compact velocity averages of P_hi f_n. The same proof covers a finite
sum of orders, by using its small-parameter estimate at their largest
order and summing finitely many terms. Adding the low-frequency part
proves TSCM1--2. In particular no averaging theorem with an unexamined
measure-data hypothesis has been invoked.

## TSCM2. Apply only to the monotone TJK population

For a TJK process, define

    r_epsilon(t,x,v)dt dx dv
       =E[1_{N_t>=3} delta_(t,X_t,V_t)]dt.

It has the uniform L^q bound from TJK2. Its exact equation TJK20 is

    T r_epsilon=sum_(i,j) partial_(v_i v_j)G_epsilon^(ij)
                                            +J_(3,epsilon),       (TSCM5)

where the positive semidefinite matrix measure G has bounded trace
mass and the third-jump birth measure has mass at most one. Every
entry of G has total variation bounded by its trace mass.

Multiply by a smooth compact cutoff in `(t,x,v)`, with time support
inside (0,1). The product rule expresses its transport equation as a
finite sum of velocity derivatives, of order at most two, of compactly
supported bounded measures. The additional transport-cutoff term is
an integrable density with bounded mass because the velocity support
is compact. Consequently all hypotheses of TSCM1 hold.

For every fixed smooth compact velocity test, the corresponding
spatial-time average of r_epsilon is therefore strongly compact in
L^r_loc for r as in TSCM2. This argument does not use, or differentiate,
FCP's retrospective first-success indicator.

## TSCM3. Total-variation compactness of the actual spatial occupation

Let epsilon_n tend to zero. Consider any sequence of actual TJK
processes with fixed structural constants and initial phases in one
compact set. The projected spacetime occupation measures

    mu_n(E)=E int_0^1 1_E(t,X_t^n)dt

have a subsequence converging in total variation to an absolutely
continuous measure:

    ||mu_n-m(t,x)dt dx||_(TV)->0.                      (TSCM6)

First, TSCM2 gives strong local L^1 compactness after any fixed compact
velocity cutoff. Uniform covariance bounds and compact initial phases
give `sup_n sup_(t<=1)E|V_t^n|^2<infinity`. Hence removing that cutoff
costs at most C/R^2 in total occupation. The complementary occupation
with N_t<=2 has mass at most `3epsilon_n^2/lambda_0`, by TJK3, and
therefore disappears in total variation.

Uniform second moments of X follow from the exact identity X'=V.
They make spatial tails uniformly small. Time strips near 0 and 1
have occupation no larger than their length. A diagonal extraction
therefore turns local strong compactness into global convergence on
`(0,1)xR^d`. The limiting density m is nonnegative and has integral one.

The same proof gives strong compactness of every compactly supported
velocity average, not just the total spatial marginal. It does not
assert strong compactness of the entire phase density in all variables.

## TSCM4. Exact decoder transfer and its further interface

Suppose two such families have projected measures mu_(0,n),mu_(1,n)
converging in total variation to densities m_0,m_1, and common Borel
decoders b_n(t,x) in [0,1] satisfy

    int b_n dmu_(0,n)+int(1-b_n)dmu_(1,n)->0.

Then

    int min(m_0,m_1)dt dx=0.                          (TSCM7)

Indeed the risk against the limiting densities differs by at most the
two total-variation errors, and any common decoder has risk at least
the integral of their pointwise minimum. This step uses strong
convergence; weak convergence alone does not imply it.

To turn TSCM7 into a positive universal decoder-risk bound one must
still identify the continuous martingale limits and apply an appropriate
local kinetic positive-overlap theorem in its precise actual-law and
spacetime scope. This note does not replace that check by a terminal-time
density assertion. It also does not pass from the finite bounded mark
density in TJK1 to the target's infinite stable-comparable small-mark
kernel. The latter remains a separate, unresolved mathematical step.

