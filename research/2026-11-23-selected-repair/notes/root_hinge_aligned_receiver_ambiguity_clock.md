# Aligned receivers price the hinge ambiguity clock by its exact source

Date: 23 November 2026. Author: `/root`.
Identifier: **HAC37**.
Status: **proved native receiving and conditional clock estimate; complete
physical/copy comparison open**. The score-centered receiver was suggested by
`/root/proof_frontier`; this note combines it with HPE37's exact hinge pair.

## 1. Exact covariance coordinates and pair

Use HPE37's balanced hinge pair Pi_N, whose marginals are
`K_N(y-z)P_i(z,y)mu(dz)dy`. Its retained source is

    S_N=(2delta_src/L)int[J_0(z_0)+J_1(z_1)]dPi_N.       (A1)

The same argument works for 0<k_N<=K_N with the corresponding exact
hinge pair and source. Take the actual isotropic physical covariance
with scalar blocks A=Sigma_xx, B=Sigma_xv, C=Sigma_vv. Write

    lambda=-B/A, kappa=(C-B^2/A)^(-1/2),
    s_i=kappa[(y_v-v_i)+lambda(y_x-x_i)],
    u_i=y_v+lambda(y_x-x_i).                            (A2)

The directional Gaussian score s_i has a standard d-dimensional normal
one-slot marginal under the reference Gaussian. In particular its norm
is at most the full whitened noise norm. Also

    |u_i-v_i|=|s_i|/kappa,
    u_1-u_0=-lambda(x_1-x_0),
    lambda sqrt(A)<=sqrt(C).                           (A3)

The last inequality is covariance positivity. It avoids any separate
upper moment assumption on the regression coefficient lambda.

## 2. A common translated Student receiver

Fix R>=1 and r=R/kappa. Use the SAME centered Student random vector
Z with density `c r^(-d)(1+|Z|^2/r^2)^(-(d+sigma)/2)`, but receive at
velocity u_i+Z in source slot i. The two receiving velocities have a
deterministic difference -lambda(x_1-x_0), independent of Z.

NCF35, including its inactive-cap alternative, therefore gives at every Z

    f_0(x_0,u_0+Z)+f_1(x_1,u_1+Z)>=B_H(d_lambda),
    d_lambda=(|lambda(x_1-x_0)|^8
                     +|x_1-x_0|^(8/(1+sigma)))^(1/8),
    B_H(d)=min{H,[b_*log_+(1/d)-C_*]_+}.               (A4)

Here b_*=c_phi/(2log2), exactly as in the full NCF native pair lemma.
The value at d=0 is H. Both positions are at the same calendar time.
If either receiver is inactive, its cap equals H and pays the barrier;
otherwise the native active-pair estimate applies at those receivers.

The nonnegative reflected receiver estimate from NSC37 gives

    E_Z f_i(x_i,u_i+Z)
       <=2f_i(z_i)+C r^sigma
                       (1+|u_i-v_i|/r)^(d+sigma)J_i(z_i).

On the event |s_0|,|s_1|<=R, this implies

    B_H(d_lambda)
       <=2[f_0(z_0)+f_1(z_1)]
                         +C kappa^(-sigma)R^sigma(J_0+J_1). (A5)

The power of R is sigma, not d+sigma: the receiver WIDTH was enlarged
to R/kappa before bounding the normalized displacement. The original
full paired curvature and all true receivers remain in A5.

## 3. Exact absorption on a compressed central-noise packet

Every hinge pair has h_0(z_0)+h_1(z_1)<2L. Let B0>4L and B0<=H,
and restrict to the packet

    E={|s_0|,|s_1|<=R, B_H(d_lambda)>=B0}.

Equation A5 gives the pointwise bound

    kappa^sigma 1_E
       <=[C R^sigma/(B0-4L)](J_0+J_1)1_E.             (A6)

For any chi>=0, multiply by `(1+|s_0|+|s_1|)^chi`, integrate on
the ACTUAL hinge pair, and use its exact source marginals. This yields

    int_E kappa^sigma(1+|s_0|+|s_1|)^chi dPi_N
         <=[C L R^(sigma+chi)/(delta_src(B0-4L))] S_N.  (A7)

No covariance statistic has been pulled out of an observer-dependent
source weight. The inverse directional scale cancels pointwise in A6.
This is why the aligned receiver is useful here.

## 4. Actual observer averaging and the two discarded packets

Fix `0<beta<b_*/sigma`, put tau=T-t, and choose

    B0=beta log(1/tau),
    4L<B0<=H.                                          (A8)

The actual CFC covariance has `sqrt(C)<=tau^(1/sigma)sqrt(Q_N)`
and `sqrt(A)<=tau^(1+1/sigma)sqrt(Q_N)`. By A3 and the whitened
one-slot noises N_0,N_1,

    d_lambda<=C tau^(1/sigma)(1+Q_N+|N_0|^2+|N_1|^2). (A9)

Thus failure of the barrier condition in E requires the last parenthesis
to exceed `c tau^(-nu0)`, where
`nu0=1/sigma-beta/b_*>0`, after adjusting structural constants.
The two hinge marginals are bounded by 2 times the Gaussian reference
measure. CFC's positive exponential Q_N moments and fixed inverse
covariance moments consequently give

    E int_(barrier fails) kappa^sigma
             (1+|s_0|+|s_1|)^chi dPi_N
                      <=C tau^(-1)exp[-c tau^(-nu0)]. (A10)

For clarity, split the event into large Q_N and large whitened noise.
The conditional Gaussian noise bound is uniform in N. For the Q_N part,
Cauchy--Schwarz uses a fixed inverse-block moment and the exponential
Q_N tail. Polynomial score factors are absorbed into those exponential
bounds. This uses actual moments, not a conditional independence claim.

The score-tail packet similarly satisfies

    E int_(max|s_i|>R) kappa^sigma
             (1+|s_0|+|s_1|)^chi dPi_N
                            <=C tau^(-1)exp(-c R^2).   (A11)

Indeed its exact one-slot marginals and Gaussian score tails give the
bound conditionally on N, and `E kappa^sigma<=C/tau`. Cauchy--Schwarz
on the two-slot measure handles the other slot's polynomial score.

## 5. A precise source payment with an explicit tail exponent

Given any fixed clock multiplier C0 and any desired fraction epsilon>0
of the source, choose R with

    R^(sigma+chi)=c epsilon delta_src(B0-4L)/(C0 L),     (A12)

where the structural c is sufficiently small; restrict to ages where
R>=1. Equations A7--A11 prove

    C0 E int kappa^sigma(1+|s_0|+|s_1|)^chi dPi_N
       <=epsilon E S_N
         +(C/tau)exp[-c_(epsilon,C0,L)(log(1/tau))^(2/(sigma+chi))]
         +(C/tau)exp[-c tau^(-nu0)].                    (A13)

For chi=0 this prices a bounded-score ambiguity clock with exponent
2/sigma>1 in the first tail. For chi=sigma it prices the complete
physical amplitude/noise majorant being investigated in HCC's follow-up,
but the exponent is only 1/sigma. These are different conclusions.

The source fraction in A13 is retained on the actual law; there is no
unweighted J substitution, posterior-history assumption, or extra
covariance factor. At the logarithmic H ages in FOC37, the restriction
B0<=H is automatic for all sufficiently large native H.

## 6. Scope

A13 prices a specified ambiguity clock. It does not show that the
COMPLETE physical/copy current is bounded below by that clock. In
particular a changed-copy decision is not automatically the old decision
appearing in Pi_N. Nor is a superlogarithmic absolute tail automatically
smaller than an Osgood lower bound: their exponents and constants must be
compared explicitly. No propagation or new parameter sector is claimed.

The next task is to identify the exact negative current with an admissible
old-pair clock, retaining the physical incoming mass needed for the copy.
