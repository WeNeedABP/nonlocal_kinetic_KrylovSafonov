# Primary-source reconstruction of the Hao–Zhang heat rectangle

Date: 2026-10-30. Author: /root/age_entropy.
Status: the displayed local-Brownian argument is reconstructed directly
from the primary source. Its extension to the repository's nonlocal
relative-power problem is not asserted.

Primary source: Zimo Hao and Xicheng Zhang, *Harnack estimates for
nondivergence kinetic equations*, arXiv:2609.15534v1, dated 2026-09-14,
<https://arxiv.org/html/2609.15534v1>. Public HTML retrieved on
2026-10-30; UTF-8 content SHA256
`b47bbc0b67b145b6716d81941ac62c96a09d137d681c68f4a458f42d3a015dd0`.
The retrieval is 1,277,011 bytes. The raw article and extraction remain
outside the repository. This file contains our mathematical
reconstruction, with equation numbers supplied only as a source map.

The paper uses sigma for Gaussian amplitude and digamma for power. Here
we write theta and gamma, to avoid confusion with the stable order sigma
used elsewhere in this repository.

## HPR1. The exact local stochastic setting and covariance geometry

The source first treats a kinetic continuous martingale with

    dX_s=V_s ds,       dV_s=sqrt(2 A_s) dW_s,
    lambda I<=A_s<=Lambda I,

where A_s is progressive and may depend on the whole past. It therefore
does not assume a deterministic Markov coefficient before disintegration.
Set Y_s=X_s-sV_s, Z_s=(Y_s,V_s), and

    mu_s=Law(Z_s),      q_s=E[A_s delta_(Z_s)],
    D_s=grad_v-s grad_y, L_s=(-s I,I)^T.

The distributional forward equation is

    partial_s mu_s=D_s^2:q_s.                          (HPR1)

For s<t define the future covariance parameter

    Sigma_(s,t)=integral_s^t L_r L_r^T dr
      =[[ (t^3-s^3)/3 I, -(t^2-s^2)/2 I ],
        [ -(t^2-s^2)/2 I, (t-s) I ]].                 (HPR2)

The Gaussian g_S has Fourier transform exp(-xi^T S xi), hence actual
covariance 2S. Writing r=t-s, the relevant estimates are

    L_s^T Sigma_(s,t)^(-1)L_s=(4/r)I,
    L_s L_s^T <= (4/r) Sigma_(s,t),
    kappa Sigma_(s,s+r)<=Sigma_(s,s+4 kappa r), kappa>=1. (HPR3)

These follow by the shear (y,v)->(y+sv,v), which reduces to s=0.
At s=0 the inverse covariance has blocks 12r^(-3), 6r^(-2), 4r^(-1).
The last inequality is checked by the two-by-two block determinant and
positive diagonal entries. No regularity of A_s enters these identities.

## HPR2. Physical differentiation, source equations (2.14)–(2.15)

Fix the terminal time t and theta in (0,lambda), and let

    f_(s,t)^theta=mu_s*g_(theta Sigma_(s,t)),
    Q_(s,t)^theta=q_s*g_(theta Sigma_(s,t)),
    B_(s,t)^theta=Q_(s,t)^theta/f_(s,t)^theta.

Conditional averaging preserves lambda I<=B<=Lambda I. Since
partial_s Sigma_(s,t)=-L_s L_s^T, direct differentiation gives

    partial_s f=D_s^2:((B-theta I)f).                  (HPR4)

This is the content of source (2.14). The backward movement of the
Gaussian covariance has subtracted exactly theta I from the physical
diffusion, with no unlisted transport commutator.

For 1<gamma<2, put w=D_s log f and b_i=D_(s,j)B_ij. Integration by
parts gives the identity corresponding to source (2.15):

    partial_s integral f^gamma
      =-gamma(gamma-1) integral f^gamma
                [w^T(B-theta I)w+b.w].              (HPR5)

The ellipticity gap lambda-theta and Young's inequality then yield

    partial_s integral f^gamma
      <=d gamma(gamma-1)/(4(lambda-theta))
                            sum_ij integral f^gamma |D_(s,j)B_ij|^2.
                                                        (HPR6)

Thus the physical coefficient-gradient error has a factor gamma-1.

## HPR3. Auxiliary heat potential, source (2.16)–(2.18)

At a FIXED physical time s, define

    V_s(S)=sum_ij integral |q_s,ij*g_S|^2
                                  /(mu_s*g_S)^(2-gamma).

The function (f,q)->|q|^2 f^(gamma-2) is convex for 1<gamma<2.
Common convolution and Jensen therefore prove that V_s is decreasing
in Loewner covariance order. Conditional averaging also gives

    0<=V_s(S)<=d Lambda^2 integral (mu_s*g_S)^gamma.  (HPR7)

This proof uses the original measure mu_s as the conditioning measure;
it avoids relying on any shorthand density notation in the source's
printed proof of Lemma 2.4.

For a fixed positive matrix Sigma, both numerator and denominator solve
partial_theta u=Sigma:D^2 u. For one coefficient entry the exact
dissipation is

    -partial_theta integral f^gamma B_ij^2
      =integral f^gamma [
          2|grad B_ij|_Sigma^2
        +4(gamma-1) B_ij <grad B_ij,grad log f>_Sigma
        +gamma(gamma-1)B_ij^2|grad log f|_Sigma^2].   (HPR8)

Completing the square bounds the bracket from below by
2(2-gamma)/gamma times |grad B_ij|_Sigma^2. Consequently

    -partial_theta V_s(theta Sigma_(s,t))
      >=[2(2-gamma)/gamma]
              sum_ij integral f^gamma |grad B_ij|_(Sigma_(s,t))^2.
                                                        (HPR9)

Combining HPR3, HPR6 and HPR9 gives

    partial_s integral f^gamma
      <=-[d gamma^2(gamma-1)
          /(2(2-gamma)(lambda-theta)(t-s))]
                    partial_theta V_s(theta Sigma_(s,t)). (HPR10)

The factor 1/(t-s) is accompanied by an actual auxiliary-potential
derivative. Replacing that derivative by its absolute pointwise size
would destroy the closing mechanism below.

## HPR4. The three integrations and the logarithmic telescope

Set theta0=lambda/4 and theta1=lambda/2. Integrate HPR10 first over
theta in [theta0,theta1], then physical s from 0 to t-epsilon, then
terminal t from epsilon to T. The resulting fine-edge quantity is

    E_epsilon=integral_(epsilon)^T integral_(theta0)^(theta1)
                    integral (f_(t-epsilon,t)^theta)^gamma dz dtheta dt.

The physical initial edge is

    I_epsilon=integral_(epsilon)^T integral_(theta0)^(theta1)
                    integral (f_(0,t)^theta)^gamma dz dtheta dt.

The change of variables r=t-s gives exactly

    E_epsilon-I_epsilon
      <=[d gamma^2(gamma-1)/((2-gamma)lambda)]
        integral_0^(T-epsilon) integral_epsilon^(T-s)
          [V_s(theta0 Sigma_(s,s+r))
           -V_s(theta1 Sigma_(s,s+r))] dr/r ds.      (HPR11)

This is the source's (2.20). It includes both physical-time traces.
There is no omitted terminal r-face or independent dyadic summation.

For fixed s write F_s(r)=V_s(theta0 Sigma_(s,s+r)). Since theta1=2theta0,
HPR3 and Loewner monotonicity show

    0<=V_s(theta0 Sigma_r)-V_s(theta1 Sigma_r)
                                        <=F_s(r)-F_s(8r).

The decisive exact identity is

    integral_epsilon^R [F_s(r)-F_s(8r)] dr/r
       =integral_epsilon^(8epsilon) F_s(r) dr/r
                         -integral_R^(8R) F_s(r) dr/r
       <=log(8) F_s(epsilon).                     (HPR12)

This reconstructs source (2.21)–(2.22). The coarse edge is nonpositive
and is discarded only after it has been displayed. The fine edge is a
SINGLE potential value. A generic positive remainder c(gamma-1)H(r)/r
does not have this telescoping form, even if gamma-1 is very small.

## HPR5. Matching the fine potential to the same fine entropy edge

For theta in [theta0,theta1], pointwise Gaussian comparison in phase
dimension 2d gives

    g_(theta0 Sigma)<=2^d g_(theta Sigma).

Together with HPR7 this yields

    integral_0^(T-epsilon) F_s(epsilon) ds
       <=[4d Lambda^2 2^(d gamma)/lambda] E_epsilon. (HPR13)

This is source (2.23). It is an ABSOLUTE-power comparison. It does not
contain a second population in a negative power. The relative-power
analogue requires an additional argument and is false in general for
Gaussian observations; see
`age_gaussian_relative_amplitude_edge_obstruction.md`.

For a probability initial measure, the Gaussian supremum is at most
C t^(-2d), independently of the initial atom or initial distribution.
Thus source (2.24) becomes

    integral (f_(0,t)^theta)^gamma<=C t^(-2d(gamma-1)). (HPR14)

When 2d(gamma-1)<1 the initial edge is integrable. If gamma-1 is also
small enough that

    [4d^2 Lambda^2 gamma^2(gamma-1)2^(d gamma)log8]
                         /[(2-gamma)lambda^2] <=1/2, (HPR15)

then HPR11–HPR14 absorb half of E_epsilon and give a bound independent
of epsilon. Weak convergence as epsilon decreases, followed by the
usual convex lower-semicontinuity argument, supplies an absolute
L^gamma spacetime density. This final limiting step concerns the local
Brownian process just specified.

## HPR6. Exact interfaces with the present nonlocal research

The reusable structure consists of four separate facts: positive
physical diffusion after backward Gaussian regularization; a convex
coefficient potential paying its gradient; a scale-difference telescope;
and a fine-edge comparison with the same entropy quantity being bounded.
All four are needed. The first three alone do not imply the fourth.

In the nonlocal setting a small-mark Taylor matrix supplies only one
part of the physical equation. Its Taylor remainder, the remaining
marks, the change of its normalized coefficient with age or scale, and
the current from any heavy-tailed velocity observation must all be
retained. A remainder proportional to H/r is not automatically absorbed
by HPR12. A relative-power argument must additionally pay both old and
recent coefficient terms and justify its denominator-dependent fine
edge. Finally, a fixed-age zero-base-blur source estimate cannot be
inserted into a simultaneous age/blur limit without a separate proof.

These are limitations of the present transfer, not objections to the
local Brownian theorem reconstructed above.
