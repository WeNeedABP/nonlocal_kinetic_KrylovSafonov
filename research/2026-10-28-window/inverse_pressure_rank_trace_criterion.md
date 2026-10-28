# An exact inverse-pressure budget would give the conditional rank trace

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: proved conditional criterion and exact identities; the required
uniform inverse-pressure/flux budget is not established for the general
actual stable law. This is a concrete next estimate, not a resolution.

Use the one-dimensional bounded-jump actual law with compact initial
data and its finite moments. Its velocity is an L2 martingale with
quadratic jump-production rate a_2 between positive structural constants.
Use Gaussian spatial convolution at scale s and write p_s,j_s,P_s,Q_s
for its first four unweighted spatial moments (degrees zero through three).
Let a_s be the convolution of E[a_2(t) delta_(X_t)]. Thus

    p_t+j_x=0,  j_t+P_x=0,  P_t+Q_x=a,
    c p<=a<=C p.                                       (IPR1)

Subscripts s are suppressed temporarily in differential identities. Put

    u=j/p,  theta=P/p-u^2,
    C3=Q-3uP+2u^3p.

We work where theta>0; positive-time full velocity support and the
strictly positive Gaussian ensure this for the actual laws in question.
Alternatively the identities are first localized to positive theta.

## IPR1. A pressure identity with no mean-compression term

The moment equations give

    (partial_t+u partial_x)p=-p u_x,
    (partial_t+u partial_x)theta
                           =a/p-2theta u_x-(C3)_x/p.

For the inverse-pressure density H=p^3/theta, the mean-compression
terms cancel EXACTLY:

    partial_t H+partial_x(uH)
                   =-p^2 theta^(-2)a+p^2 theta^(-2)(C3)_x. (IPR2)

Consequently, whenever the integrals and boundary passage are legitimate,

    d/dt int p^3/theta
       + int p^2 theta^(-2)a
         = -int partial_x(p^2/theta^2) C3.              (IPR3)

The actual stable source therefore controls

    D_s=int_J int p_s^3/theta_s^2,

provided the initial inverse pressure and the positive part of the
integrated right side of IPR3 are uniformly bounded. More explicitly,
a sufficient budget on J=[t0,t1] is

    sup_(0<s<s0) {
       int p_s(t0)^3/theta_s(t0)
       + int_J [-int partial_x(p_s^2/theta_s^2) C3_s]_+ dt
    } < infinity,                                     (IPR4)

together with the indicated finite-integral or cutoff justification of
IPR3. Since the terminal inverse pressure is nonnegative, IPR3 and
a_s>=c p_s then give sup_s D_s<infinity. A sufficient stronger version
replaces the positive part of the spatially integrated flux by its
absolute integrand. None of these flux bounds is asserted here.

## IPR2. The other factor is already paid by the actual pair curvature

Define

    A_s=int_J int p_s^2 theta_s.

Gaussian convolution and symmetrization give the exact identity

    int p_s^2 theta_s
       =int(p_s P_s-j_s^2)
       =(1/2) E_pair[phi_(sqrt(2)s)(X-X')(V-V')^2].     (IPR5)

The previously proved convex pair-potential estimate therefore bounds
A_s uniformly as s decreases to zero on a compact interior interval.
This uses the true unweighted velocity martingale and finite endpoint
velocity moments; it is not a conditional-density assertion.

## IPR3. A Gaussian Jensen step converts pressure into the ACTUAL rank derivative

This step is important because the desired conditional derivative is
evaluated at the actual X, not at an independent blurred observation.
Let r=sqrt(2)s and add an independent Gaussian G_s of variance s^2.
With Y=X+G_s, the convolution identity gives exactly

    q_r(t,X,V)=p_r(t,X)V-j_r(t,X)
             =E_G[p_s(t,Y)V-j_s(t,Y) | X,V].            (IPR6)

The law of Y has density p_s, and the conditional mean and variance of
V given Y are u_s and theta_s. For 1<=ell<=2, Jensen twice implies

    E|q_r(t,X,V)|^ell
       <=int p_s(y)^(ell+1)
                     E[|V-u_s(y)|^ell | Y=y]dy
       <=int p_s^(ell+1) theta_s^(ell/2).               (IPR7)

Thus no unjustified replacement of the actual first-path measure by a
smoothed density has occurred.

Choose ell=8/7. Pointwise,

    p_s^(15/7) theta_s^(4/7)
      =(p_s^2 theta_s)^(6/7)
                              (p_s^3/theta_s^2)^(1/7).

Holder on time and space, IPR5, and the hypothetical bound IPR4 give

    E int_J |q_r(t)|^(8/7)dt <= A_s^(6/7) D_s^(1/7) <=C. (IPR8)

This is a product-space L^(8/7) bound, so the conditional rank derivatives
q_r are uniformly integrable on P(domega)dt. The independently audited
CPT1 passage then gives an absolutely continuous actual rank path with
locally finite expected variation. Together with the stated RTB inputs,
this excludes the immutable spatial tag. Hence IPR4 would be a sufficient
concrete full-target trace estimate in the one-dimensional bounded-jump
reduction.

## IPR4. The critical inverse pressure falls just short of uniform integrability

For comparison, the lower inverse power Hcrit=p^2/sqrt(theta) also
cancels mean compression and has production at least
c p^2 theta^(-3/2). Combining that production with IPR5 yields

    int_J int p^2 sqrt(theta)
       <= (int_J int p^2 theta)^(4/5)
                    (int_J int p^2 theta^(-3/2))^(1/5).

By IPR7 with ell=1 this controls only the L1 norms of the actual q_r.
Uniform L1 norms do not imply the product-space uniform integrability
needed by CPT, as its complementary-digit example shows. Thus the
stronger inverse pressure in IPR4 is meaningful, rather than an
arbitrary exponent choice.

More generally the compression-free family p^(1-2aExp) theta^aExp,
aExp<-1/2, has production p^(1-2aExp)theta^(aExp-1). Combining it with
IPR5 pays the moment

    ell=(2-6aExp)/(3-4aExp)>1,

up to ell<3/2 as aExp decreases to minus infinity. The choice aExp=-1
used above gives the simple exponent 8/7.

## IPR5. Precise unpaid obligations

The source and all identities are actual-law statements. What is missing
is a bound uniform in the spatial smoothing scale for the initial
inverse pressure and the C3 flux in IPR4, with a justified global boundary
passage or suitable localized replacement. Neither the pair Frostman
estimate nor the natural-scale lower covariance supplies those bounds.
Small conditional variance makes the inverse pressure large, while the
third centered moment can carry a concentration flux. The previous
initial compression diagnostic does not estimate this new flux.

No symmetry of the conditional velocity distribution is assumed. Setting
C3 to zero would remove one term, but is not justified for the general
stable law. The criterion records the exact source-sensitive quantity
whose control would yield the needed conditional trace; it does not
silently infer that control from positive quadratic production alone.
