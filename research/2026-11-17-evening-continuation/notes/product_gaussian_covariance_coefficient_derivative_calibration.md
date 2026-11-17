# A rare internal component defeats a uniform covariance derivative bound

Date: 2026-11-17 UTC. Author: `/root/product_current`.
Identifier: **GJD28**, version 1.
Status: exact frozen-Gaussian calibration for an observed coefficient potential. It excludes a proposed pointwise derivative estimate, not an actual time-integrated covariance-flow Jacobian bound, and not the Holder target.

## 1. A compact balanced original prior and one common coefficient field

Work in one observed velocity dimension and use Gaussian covariance C (so `g_C(v)=(2 pi C)^(-1/2)exp(-v^2/(2C))`). Fix any `0<lambda<Lambda` and a smooth bounded function a(v) in [lambda,Lambda] with

    a(0)=a(1)=lambda,       a(3)=Lambda.

The original full even row may be `q(v,w)=a(v)`, independent of w. Thus the three coefficient values are restrictions of one common field, not independently refitted posterior labels.

For a small number C0>0 choose

    pi_1/pi_2=exp(-2/C0),       pi_1+pi_2=1,
    mu_0=(1/2)delta_0,
    mu_1=(1/2)[pi_1 delta_1+pi_2 delta_3].              (GJD1)

The ORIGINAL color masses are both exactly 1/2. All latent support lies in [0,3]. Color 1 has a fixed positive core at 3; only an internal component at 1 is rare. There is no rare-color normalization.

Let P_i=g_C*mu_i and let A_i be the same-prior observed coefficient. Then A_0=lambda, while

    A_1(y,C)=[lambda pi_1 g_C(y-1)+Lambda pi_2 g_C(y-3)]
                    /[pi_1 g_C(y-1)+pi_2 g_C(y-3)].     (GJD2)

The scalar MHD coefficient ratio is

    H(C)=int sqrt(P_0 P_1),
    A_eff(C)=M(C)/H(C)
       =lambda/2+(1/2)int sqrt(P_0P_1)A_1/H(C).        (GJD3)

This is an actual Gaussian prior and a bounded same-prior coefficient label at every C>0.

## 2. Two separated overlap peaks

Set

    H_1(C)=(1/2)sqrt(pi_1) exp[-1/(8C)],
    H_2(C)=(1/2)sqrt(pi_2) exp[-9/(8C)].                (GJD4)

The corresponding overlap densities are exactly

    h_1(y,C)=H_1(C)g_C(y-1/2),
    h_2(y,C)=H_2(C)g_C(y-3/2).

Writing `u_j=pi_j g_C(y-D_j)`, the elementary bounds

    0<=sqrt(u_1)+sqrt(u_2)-sqrt(u_1+u_2)
                                      <=min(sqrt(u_1),sqrt(u_2))

show that H differs from H_1+H_2 by at most the integral of min(h_1,h_2). Likewise the coefficient numerator differs from `lambda H_1+Lambda H_2` by at most Lambda times the same overlap error. Cauchy--Schwarz between the two explicit Gaussian peak densities gives

    int min(h_1,h_2)
       <=sqrt(H_1 H_2) exp[-1/(8C)].                    (GJD5)

The exact constant is not important; the two peak centers are one unit apart.

The same comparison holds after one C derivative, with an additional fixed power of C^(-1), uniformly for `|C-C0|<=c C0^2` with any fixed c. One direct justification is to split at the midpoint of the two peak centers. On each side expand the square root and the coefficient ratio in the subordinate positive component. Their derivatives are bounded by Gaussian scores, hence by fixed polynomials in y and C^(-1), times the same subordinate-component overlap. The Gaussian integrals of those polynomial factors have only a fixed polynomial C^(-1) loss. The central region has the exponentially small Gaussian overlap in GJD5. Thus all differentiated remainders below are `O(C0^(-m)exp[-c1/C0])` relative to H_1+H_2 for fixed positive c1 and finite m. This is dominated by C0^(-2).

Consequently, in that neighborhood,

    A_eff(C)=lambda/2
       +(lambda H_1(C)+Lambda H_2(C))/(2[H_1(C)+H_2(C)])
       +an exponentially small C^1 remainder.          (GJD6)

## 3. The exact logistic transition and its derivative

The prior calibration in GJD1 gives `H_1(C0)=H_2(C0)`. With

    r(C)=H_2(C)/H_1(C)=exp[1/C0-1/C],

we have `r(C0)=1` and `r'(C0)=C0^(-2)`. Differentiating GJD6 yields

    A_eff'(C0)=(Lambda-lambda)/(8 C0^2)
                                   +o(C0^(-2)).        (GJD7)

Therefore

    C0 |A_eff'(C0)| -> infinity.                       (GJD8)

No constant depending only on the fixed coefficient interval, dimension and compact support radius can bound `|partial_C A_eff|` by `constant/C` for all such observed priors. Balanced total color masses and positive compact cores do not prevent the failure: the small internal weight in GJD1 supplies the calibration.

The same example is compatible with flattening at a very large coarse covariance. For any fixed covariance-amplitude band whose scale tends to infinity, the observations forget the compact latent positions and A_eff approaches its fixed-prior coefficient average. GJD7 concerns a small covariance transition and does not contradict that coarse statement.

## 4. What this does and does not say about a covariance flow

A large POINTWISE derivative does not by itself imply a large flow Jacobian. For the autonomous scalar equation `c'(t)=-a(c(t))`, with positive a in [lambda,Lambda], differentiation of the flow gives exactly

    partial c(t)/partial c(0)=a(c(t))/a(c(0)).          (GJD9)

Thus the Jacobian is bounded by the coefficient contrast even when a' has a very sharp transition. This telescoping is lost for general time-dependent or matrix covariance fields, but no such field is constructed in this note.

In particular GJD1 is a frozen instantaneous prior, not the distribution at a prescribed positive time under an independently verified CPB native law. It neither proves nor refutes a time-integrated Jacobian estimate that uses that actual evolution, the same classical field, its future buffer, or a covariance-preimage geometry. It identifies precisely why a bare Gaussian smoothing estimate with a structural C^(-1) derivative cannot supply that estimate.

A next legitimate test is to combine the actual forward evolution of the coefficient-weighted law with the covariance characteristic, retaining the time dependence of the same posterior potential. Simply integrating the false pointwise derivative bound is unavailable.

Source convention: the scalar positive coefficient ratio in GJD3 is the MHD/CAS ratio from `research/2026-11-17-morning-continuation/notes/joint_current_matrix_hellinger_covariance_divergence.md`. All Gaussian mixture and asymptotic calculations above are explicit in this note.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
