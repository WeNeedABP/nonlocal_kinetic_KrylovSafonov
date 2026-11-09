# Conditional-marginal tensor potentials have a uniform native fine face

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.
Abbreviation: CMN.
Status: **exact fixed-prior potential identities and fine-face bounds;
same-current estimate not yet proved**.

The spatial density factor in BPF's fine-face gate can be removed by
normalizing with the observed spatial marginal. The resulting tensor
potential has an exact convex three-variable de Bruijn identity. For
the bounded Student tensor, a nonnegative binary polarization is
bounded by the observed binary risk uniformly down to zero copy age.
This is a changed interface, not a proof that its derivative controls
the full kinetic current. The weight and transport issues are stated
explicitly below.

## 1. Fixed physical prior and a genuinely independent vertical factor

Fix one physical time. Let `mu_i` be the two finite tagged phase
measures and let `M_i` be FST's SAME fixed finite-cutoff tensor
measures. First convolve in physical velocity with a fixed Student
density `r_H`, and then with one independent full-phase Gaussian
whose covariance is `2K`, with `K` strictly positive. Write

    P_i=mu_i*_v r_H*g_K,
    N_i=M_i*_v r_H*g_K,
    P=P_0+P_1,   N=N_0+N_1,
    A_i=N_i/P_i, A=N/P,
    m_i(x)=int P_i(x,v)dv,   m=m_0+m_1.             (CMN1)

The physical prior, tensor, Student scale, and all their labels stay
fixed while `K` varies. The common extra Gaussian can be correlated
between position and velocity. The Student velocity noise is sampled
independently and does not enter the observed position. Conditioning
on the latter therefore gives a mixture of translates of `r_H`:

    0<=P(x,v)/m(x)<=||r_H||_infinity=:K_H.           (CMN2)

This remains true after the correlated extra copy. It does not require
a bound on a conditional physical velocity moment. At zero copy age
the spatial marginal might be singular; CMN2 and all fine limits below
are asserted at positive age and then passed one-sidedly to that face.

FST supplies structural bounds, for fixed source radius and `H`,

    c_*Id<=A_i,A<=C_*Id.                            (CMN3)

The upper Frobenius bound will be denoted by `M_*`:
`||A_i||_F,||A||_F<=M_*`. The bounds survive a further common positive
convolution. No derivative or regularity of the actual row is used
in CMN2--3.

## 2. Convex three-variable Hessian

Let `1<p<2`, `epsilon=p-1`, and define

    V_p(P,N;m)=int ||N||_F^2 P^(p-2)m^(1-p),
    w=P^p m^(1-p),   d=grad log(P/m).               (CMN4)

The integrand is jointly convex in `(N,P,m)` for positive `P,m`.
Indeed its denominator is the homogeneous concave geometric mean
`P^(2-p)m^(p-1)`, and a squared norm divided by a positive concave
denominator is convex. The following direct Hessian also checks the
claim without appealing to that composition rule.

For a positive covariance direction `S`, all of `P,N` solve
`partial_theta Z=S:D^2 Z`. The lift of `m(x)` constant in `v` solves
the SAME equation: its velocity derivatives vanish and its spatial
equation is exactly the marginal Gaussian heat equation. Consequently

    -partial_theta V_p
      =int w[2||grad A||_S^2
          +4epsilon A:grad A dot_S d
          +p epsilon ||A||_F^2 |d|_S^2]             (CMN5)

and, equivalently,

    -partial_theta V_p
      =int w[2||grad A+epsilon A tensor d||_S^2
          +epsilon(2-p)||A||_F^2|d|_S^2].           (CMN6)

In particular,

    -partial_theta V_p
       >=[2(2-p)/p]int w||grad A||_S^2.            (CMN7)

To reconstruct CMN5 in one direction, write `a=P'/P`, `b=m'/m`,
and `C=A'`. Differentiating
`N^2 P^{-(2-p)}m^{-(p-1)}` twice along
`(N',P',m')=(P(C+A a),P a,m b)` gives

    w[2C^2+4epsilon A C(a-b)
                              +p epsilon A^2(a-b)^2].

Sum over tensor components and covariance directions. The identity
is initially justified with smooth cutoffs. At a fixed positive
Gaussian covariance, Gaussian conditional-score bounds, CMN2--3,
and the corresponding finite Fisher integrals justify removing the
cutoffs. The infinite mass of the constant-in-v lift of `m` is not
an extra integrated term: every displayed integrand contains the
decaying joint density factor `w<=K_H^epsilon P`.

The physical velocity component of `d` is precisely
`grad_v log P`, because `m` is independent of `v`. Its spatial
component is `grad_x log P-grad_x log m`; the omitted marginal score
must not be discarded in a spatial-current estimate.

## 3. A bounded nonnegative binary potential

Use the SAME common marginal `m` for both colors. Set

    Phi_p=int m^(1-p)
          [sum_i P_i^p||A_i||_F^2-P^p||A||_F^2],

    R_p=int m^(1-p)[P^p-P_0^p-P_1^p],

    Q_p=Phi_p+M_*^2 R_p.                           (CMN8)

Let `u=P_1/P`, `U=u(1-u)`, and `Delta=A_1-A_0`. Pointwise,

    Q_p density
      =w[U||Delta||_F^2
          +(u-u^p)(M_*^2-||A_1||_F^2)
          +(1-u-(1-u)^p)(M_*^2-||A_0||_F^2)].      (CMN9)

All three terms are nonnegative. Since
`1-u^p-(1-u)^p<=2p U`, this also proves

    0<=Q_p<=8M_*^2 int wU
       <=8M_*^2 max(1,K_H) Risk(P).                (CMN10)

The bound is uniform for `1<p<2` and in the positive extra-copy
covariance. No factor of the form `tau^(-m(p-1))` appears.

Thus every averaged native fixed-velocity fine-face estimate for
`Risk(P)` gives the SAME fine-face estimate for `Q_p`. In particular,
if that risk has limsup `O(D)` after the copy floor is removed at a
fixed native law, so does this potential. A fixed structural
`p-1>0` may precede the native limit; the earlier BPF optimization
against the spatial density blow-up does not apply to CMN10.

This is a statement about the positive size and fine face. The
derivative of the polarization in CMN8 is a DIFFERENCE of the
nonnegative de Bruijn terms in CMN5. It is not automatically
nonnegative or coercive. Adding `M_*^2R_p` does not make the entire
binary functional jointly convex.

## 4. The exact weight issue

The dissipation in CMN5 is weighted by

    w=P(P/m)^epsilon.                              (CMN11)

CMN2 bounds this weight ABOVE by a constant times `P`. It does not
give a lower bound. A conditional velocity density can be arbitrarily
small. Therefore CMN5 does not, by itself, dominate an unweighted
Brier or Shannon current with weight `P`.

One option is to derive a base ledger for a density-weighted binary
entropy. Its physical spatial-marginal transport terms then remain.
Another is a high/low conditional-density split with a proved moment
bound and a tracked critical-clock remainder. Neither operation is
included in CMN10. No unweighted current estimate is claimed here.

## 5. A scalar polarized gradient calculation

Here is a second nonnegative potential whose derivative exposes the
matching issue concretely. In one physical velocity direction, where
the common `m` is constant, define

    Q_alt=int w U(A_0^2+A_1^2),
    s=partial_v log(P/m),
    B_i=partial_v A_i+epsilon A_i s.                (CMN12)

Under a common unit velocity heat flow, direct differentiation gives

    -partial_theta Q_alt
      =int w[2U(B_0^2+B_1^2)
          +epsilon(1-epsilon)U(A_0^2+A_1^2)s^2
          +4((1-u)A_0B_0-u A_1B_1)partial_vu
          +2epsilon(A_1^2-A_0^2)s partial_vu
          -2(A_0^2+A_1^2)(partial_vu)^2].          (CMN13)

For verification, before completing the `B_i` squares the terms are

    2U[(A_0')^2+(A_1')^2]
      +4[(1-u)A_0A_0'-u A_1A_1']u'
      -2(A_0^2+A_1^2)(u')^2
      +2epsilon(1-2u)(A_0^2+A_1^2)s u'
      +4epsilon U s(A_0A_0'+A_1A_1')
      +p epsilon U(A_0^2+A_1^2)s^2.

This potential supplies positive coefficient-gradient and density-score
terms, unlike simply retaining the `p=1` between-color variance. Young
completion also produces an adverse term of size
`C M_*^2 (u')^2/U`. A multiplier of order `1/epsilon` used to pay a
Shannon coefficient-score term magnifies this debit. It cannot be
declared absorbed by a fixed ellipticity square without an actual
constant calculation. CMN13 is a concrete matching test, not a claim
that every possible binary potential fails at large contrast.

## 6. Comparable Student reference variant

The same Hessian calculation works with any positive reference
`P_tilde` that solves the SAME copy heat equation at this fixed
physical time. In particular, take a second fixed Student kernel of
the SAME exponent and a different fixed scale, followed by the SAME
extra copy and same untagged prior. Its two kernels are pointwise
comparable, hence

    cP<=P_tilde<=CP.                               (CMN14)

With `m` replaced by `P_tilde`, the Hessian weight is now comparable
to `P` in BOTH directions, and the bounded binary potential still
has a uniform `O(Risk(P))` fine face. The relative score is
`grad log(P/P_tilde)`.

The reference pure-velocity score is bounded at its fixed Student
scale: its derivative passes to that independent vertical Student
factor even after a correlated common convolution. Its spatial score
has no analogous fixed-scale bound. Thus a pure-velocity current can
retain and bound the missing reference score, while a mixed or spatial
current still contains a distinct reference spatial-score term.

This reference is not the fatter-exponent Student density that occurs
in the transport flux. Same-exponent scale comparability does not
identify those two objects. The fixed Student collision action was
already paid in FSS; the complete mixed transport remains an essential
part of any application of CMN14.

## 7. Next exact obligation

CMN removes the previous spatial fine-face inflation and supplies a
nonnegative bounded native binary potential. A complete argument still
needs a signed derivative inequality for the SAME full kinetic current,
with the polarization's adverse terms, the weight issue or reference
score, and all mixed transport terms retained. The fixed-time nature
of the potential avoids a derivative of `m` in physical time; it does
not erase spatial derivatives of `m` from the current.

The concurrent transport calculation is recorded in
`marginal_normalized_entropy_full_transport_interface.md`, blob
`846e7fbb8352994709658b15d6c10bb46e2e766e`. It is complementary to
the fixed-time identities proved here.

## Frozen inputs

- FST v2, `fixed_segment_tensor_native_coarse_refit.md`, blob
  `59d39643e1bcfea79a06556ecbedca48b80b5d34`.
- GFT, `gaussian_fixed_tensor_entropy_and_shear_geometry.md`, blob
  `b23ab2b0d716549e79b4621a2edfae7258285b9a`.
- BPF, `binary_polarization_matrix_potential_fine_face_gate.md`, blob
  `36bbd00ea2d52419a69c013eb4575ab9efbee323`.
- FPRC, `fixed_physical_time_potential_rectangle_closing_criterion.md`,
  blob `69127e75d8c458e52af236d9be511b51efe55ca8`.

The marginal normalization and the comparable-reference proposal were
discussed with the parent and native-regularization branches. The
displayed Hessian and binary formulas were derived directly for this
note; no complete current estimate was assumed from that discussion.
