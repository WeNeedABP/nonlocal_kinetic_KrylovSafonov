# A signed intrinsic matrix identity leaves the scalar native variance as the principal part

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **SIM34**.
Status: exact fixed-fraction identities on the actual PMG carrier,
including the actual feature current. A small-current-ratio completion
is proved. The intrinsic derivative current and the frozen incoming
Gaussian score remain explicit; no new strict rectangle is claimed.

Inputs read completely: IGS34 v2,
**f75baf32db7ed17a75e6ca5dc36a85a74a5062d6**; the full BIE source,
**cdf8977e749d6fc6e3d6098fb72d64650c9360f6**; and V1--V7 of
`duality_hellinger_centered_score_no_log.md`. The underlying actual
PMG construction is **28ecbbb53a0fecdf012b5ba90d9ef59907bf3587**.
These identities apply equally to the smooth interior features in
EBI34/ICT34, with their own current/source and their own observed tests.

## S1. One frozen physical row and its genuine observation

Fix the original exogenous mark Q and a fraction 0<s<1. Retain the
incoming physical parent j, its row and its transported variance
theta_j. Its normalized actual tilted Brownian coordinate is B, with

    b=grad_B log h_s(B),
    F_s(B)=B+(1-s)b,
    J=D_B F_s=I+(1-s)D_B^2 log h_s,
    v=v_j+sqrt(theta_j)F_s(B),
    a_j=theta_j/Q.                                 (S1)

All derivatives below keep the incoming row j fixed. No derivative
of its arbitrary physical source-base dependence is taken. The law
of B has density `gamma_s(B)h_s(B)/h_0(0)`, and the actual v density is

    p_j(v)=theta_j^(-d/2)
       gamma_s(B)h_s(B)/[h_0(0)det J].              (S2)

Let the positive feature g_i(s,B,j) be smooth at the current fraction,
and write its genuine scalar differential as

    dg_i=g_i m_i.dW+g_i beta_i ds,
    m_i=grad_B log g_i.                            (S3)

For arithmetic powers and the bounded intrinsic modifications, this
is the actual interior differential, not an auxiliary gradient
representation of a merely measurable full-past martingale.

Observe physical phase through ONE independent Gaussian K with fixed
positive covariance at this fraction, embedded current direction D,
and define

    n_i(y)=E_parent int p_j(v)g_i(v,j)K(y-z_j-D(v-v_j))dv,
    e=sqrt(n_0 n_1), T_i=e/(2n_i),
    s_i=D^T grad_y log n_i,
    d=s_1-s_0, ell=(s_0+s_1)/2.                    (S4)

Denote by E_i[.|y] the ACTUAL feature posterior in S4. In particular

    A_i=E_i[a_j J^2|y],
    abar_i=E_i[a_j|y],
    R_i=E_i[R_j|y],   R_j=a_j(J^2-I),
    A_i=abar_i I+R_i.                              (S5)

The source parent, transported variance and intrinsic Jacobian are
joint latent labels under that posterior. None is resampled.

## S2. Differentiate within a smooth row, then disintegrate

Put

    L_(R,i)=div_v R_j+R_j grad_v log(p_j g_i).      (S6)

Input integration by parts gives exactly

    div_D R_i=E_i[L_(R,i)|y]-R_i s_i.               (S7)

For example, `D_l K(y-z-Dv)=-partial_(v_l)K`.
Integrating that derivative against R_j p_j g_i differentiates only
the current v coordinate of the frozen row. The quotient derivative
of the posterior produces the final `-R_i s_i`.

Set

    R_intr=div_D(R_1-R_0)+(R_1-R_0)ell,
    R_scalar=D(abar_1-abar_0)+(abar_1-abar_0)ell,
    abar=(abar_0+abar_1)/2, Rbar=(R_0+R_1)/2.

Then S7 is equivalent to

    R_intr=E_1 L_(R,1)-E_0 L_(R,0)-Rbar d.         (S8)

The original Hellinger matrix action, BEFORE paying its feature
current, is

    (Q/8)int e[d^T((A_0+A_1)/2)d
                           +(R_scalar+R_intr).d].

Substituting S8 cancels the intrinsic quadratic part EXACTLY:

    matrix action=(Q/8)int e[abar|d|^2+R_scalar.d
                       +d.(E_1L_(R,1)-E_0L_(R,0))]. (S9)

Thus the positive scalar native variance is exposed without first
estimating an absolute matrix Hessian. Applying Young to the old
intrinsic Hessian term before this cancellation loses this identity.

## S3. The exact Piola calculation and the actual feature current

Because J is a Hessian Jacobian and is symmetric positive definite,
direct index differentiation gives

    div_v[a_j(J^2-I)]
       =(sqrt(theta_j)/Q)[div_B J+J grad_B logdet J].

Indeed `partial_m J_(nl)=partial_n J_(ml)` converts the second
derivative contraction into `partial_n logdet J`. Combining this with
S2 yields

    L_(R,i)=(sqrt(theta_j)/Q)
       [D_J+(J-J^(-1))m_i],
    D_J=div_B J+J^(-1)grad_B logdet J
                              +(J-J^(-1))(b-B/s).  (S10)

The term involving B/s is the score of the actual incoming Gaussian
gamma_s. It is not an independent Gaussian sample after conditioning
on the output. Its sign and its covariance with the incoming parent
must be retained.

The true feature-current density is

    mathsf J_i(y)=n_i(y)E_i[sqrt(theta_j)J m_i|y].

Its contribution to the entropy derivative is

    sum_i int DT_i.mathsf J_i
       =-(1/4)int e d.(E_1[sqrt(theta)Jm_1]
                               -E_0[sqrt(theta)Jm_0]).

Adding this to S9 and using S10 proves the exact combined identity

    matrix + actual feature current
      =(Q/8)int e[abar|d|^2+R_scalar.d]
        +(1/8)int e d.(E_1[sqrt(theta)D_J]
                                      -E_0[sqrt(theta)D_J])
        -(1/8)int e d.(E_1[sqrt(theta)(J+J^(-1))m_1]
                              -E_0[sqrt(theta)(J+J^(-1))m_0]). (S11)

No part of the feature current is then charged a second time using
the old full-matrix completion. S11 is a different exact decomposition
of that same matrix/current action.

## S4. Small native power pays the transformed feature current

Suppose the genuine scalar drift has an allocated positive part

    beta_i>=|m_i|^2/(2chi)+additional positive source-debit,
    0<chi<1.

This is exact for an unmodified inverse power with chi=p/(p+1), and
is the displayed source allocation in EBI/ICT for their stated chi.
Let

    S_m=sum_i int T_i E[g_i|m_i|^2/(2chi)K],
    I_a=int e abar|d|^2,
    C_J=sup||J+J^(-1)||_op.

Cauchy--Schwarz on the SAME colour posterior gives

    |last line of S11|
       <=C_J sqrt(chi Q I_a S_m/8).                (S12)

For every 0<=rho<1, complete the scalar square to obtain

    S_m+last line of S11
       >=rho S_m-[chi C_J^2/(32(1-rho))]Q I_a.     (S13)

Consequently the scalar principal term and this genuine feature
current retain

    (Q/8)[1-chi C_J^2/(4(1-rho))]I_a+rho S_m.      (S14)

This is positive whenever `chi C_J^2<4(1-rho)`. It can always be
arranged for a sufficiently small native p in the unmodified case,
or for sufficiently small p and intrinsic-potential amplitude in the
modified case. The current/source use actual first variations. No
unweighted source is substituted.

The independent mirror antiheat remains exactly
`-(bQ/4)int e|d|^2`, and can be allocated against S14 when its strict
coefficient is fixed. The other positive source reserves in EBI/ICT
remain exactly those already allocated there.

## S5. The remaining signed obligations are explicit

The first unabsorbed term is the frozen scalar-label residual

    (Q/8)int e R_scalar.d.

It still contains arbitrary incoming-row covariance. NWR's native
scale resolvent controls its scalar coefficient tag only after the
ACTUAL Q-dependent test/profile has been transferred.

The second is the signed intrinsic derivative/score current

    (1/8)int e d.(E_1[sqrt(theta)D_J]
                                      -E_0[sqrt(theta)D_J]).  (S15)

In D_J the derivative terms obey
`|div J+J^(-1)grad logdet J|<=C||grad J||`, and
`|(J-J^(-1))b|<=C||J-I|| |b|`. They have the intrinsic energies
present in EBI/ICT. An absorption claim must nevertheless compare
their exact constants with the retained epsilon-weighted reserve;
square-integrability alone does not establish that comparison.

The incoming-score term `-(J-J^(-1))B/s` has a genuine s=0 endpoint
issue if its absolute square is used. Its full signed conditional
mean in S15 is the quantity to analyze. IGS's tagged Gaussian score
identity concerns the independent OBSERVER score and is not, by
itself, a replacement for this incoming B/s score.

All formulas can first be proved with compact parent and v cutoffs on
a fixed closed fraction interval inside (0,1). The identities then
hold after removing a cutoff whenever the displayed pairings are
integrable, or with its exact boundary term retained. This note does
not assert an all-fraction absolute bound for S15. The derivative
energy and source estimates supply legitimate components of such a
passage, while its incoming score and scalar-row profile are the next
specific obligations.
