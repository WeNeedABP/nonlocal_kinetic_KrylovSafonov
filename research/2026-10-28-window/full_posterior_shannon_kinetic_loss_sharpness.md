# The kinetic power loss is real for instantaneous full-posterior Shannon entropy

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: explicit actual-law sharpness diagnostic; independent audit pending.
It concerns an exact spatial label at the initial time only. It is not an
all-time LSP example and does not refute the target theorem.

## FKS1. Fixed coefficients and compact tagged initial data

Fix any sigma in (0,2), a jump cutoff R_0>0 and k_0>0. Use the actual
one-dimensional kinetic Levy law

    dX_t=V_t dt,
    K(dw)=k_0 |w|^(-1-sigma) 1_(|w|<=R_0) dw.

This is an even bounded-jump law with the full stable lower bound on the
retained ball, precisely the class obtained by the legitimate truncation
used elsewhere in this window. The coefficient is constant and independent
of the tag. No coefficient-revelation error is involved in this example.

Let S take the values -1 and 1 with equal probabilities, and let I=(1+S)/2.
Choose a nondegenerate symmetric probability density q on [-1,1]. Given S,
let U have density q(u)(1+S a u), where 0<a<1/2 will be fixed below. Fix b>0
and, for each observation scale r, put

    eta=r^[1/(1+sigma)],
    X_0=S b r,              V_0=eta U.                  (FKS1.1)

Every such initial law has compact phase support uniformly for small r.
The label is exactly the initial spatial label sign(X_0). It need not remain
spatially observable after the actual process starts.

Observe Y=X+rG_x and Z=V+eta G_v, as in FPS. In normalized coordinates y=Y/r,
z=Z/eta, define

    Q(z)=int q(u) gamma(z-u)du,
    F(z)=[int u q(u) gamma(z-u)du]/Q(z).

Then |F|<=1 and Gaussian differentiation gives

    F'(z)=Var(U|U+G_v=z),        0<F'(z)<=1.            (FKS1.2)

The initial tagged observed densities are

    p_+(y,z)=(1/2) gamma(y-b) Q(z)(1+aF(z)),
    p_-(y,z)=(1/2) gamma(y+b) Q(z)(1-aF(z)).

Thus their posterior h=P(S=1|y,z) has logit

    ell(y,z)=2by+2 artanh(aF(z)).                       (FKS1.3)

All expectations below use this normalized observed law, so they are
independent of r. In particular its risk R_a=E[h(1-h)] is positive.

## FKS2. Negative transport is linear in the small velocity bias

Using (FKS1.3) in the exact mixed-Fisher term of FPS gives

    -eta^2 F_yz= -4ab (eta/r) C_a,
    C_a=E[h(1-h) F'(Z)/(1-a^2 F(Z)^2)].                (FKS2.1)

At a=0, Y and Z are independent and h depends only on Y. Consequently

    C_0=R_b int Q(z)F'(z)dz >0,

where R_b is the binary risk for the two Gaussian spatial translates
with means +/-b. Bounded convergence gives C_a->C_0. For all sufficiently
small fixed a>0, therefore,

    -eta^2 F_yz <= -2ab C_0 eta/r.                     (FKS2.2)

The sign is explicit: the small conditional velocity bias moves the two
spatial populations apart and decreases the observed label entropy.

## FKS3. The true stable jump contribution is only quadratic in that bias

The two actual tagged rates are both k_0, so FPS2 has tilde m=m. The jump
term is nonnegative and is exactly the ordinary receiving-posterior KL.
For a normalized velocity shift s=w/eta, the logit increment satisfies

    |ell(y,z+s)-ell(y,z)|
       <=C a min(|s|,1).                               (FKS3.1)

Indeed F is bounded and has derivative bounded by 1, and the derivative
of artanh(aF) with respect to F is at most C a. For Bernoulli posteriors
with logit difference delta, the KL divergence is the Bregman remainder
of log(1+exp(ell)); its second derivative is at most 1/4. Hence

    D(m(y,z)||m(y,z+s))<=delta^2/8
                         <=C a^2 min(s^2,1).

It follows for every sigma in (0,2) that

    0<=J<=C_sigma k_0 a^2 eta^(-sigma).                (FKS3.2)

The integral of min(s^2,1)|s|^(-1-sigma) is finite at both ends. The
bound is uniform in the fixed physical cutoff R_0 and all sufficiently
small eta. In particular the estimate does not require sigma>1 and
does not use a Gaussian-tail first moment of a receiving velocity.

## FKS4. A rigorous actual entropy decrease at the kinetic rate

The balanced scales in (FKS1.1) satisfy eta/r=eta^(-sigma). Choose a>0
small enough, depending only on q,b,sigma,k_0, that C_a>=C_0/2 and

    C_sigma k_0 a^2 <= ab C_0.

Combining (FKS2.1) and (FKS3.2), the initial entropy production is bounded
above by

    -ab C_0 r^[-sigma/(1+sigma)].                      (FKS4.1)

For precision this conclusion does not require an unproved two-sided
entropy derivative at the initial time. Conditional Shannon entropy is a
concave functional of the two tagged densities, whose tangent at the
strictly positive initial observed densities is (-log m_0,-log m_1).
Thus

    S(t)-S(0)
       <=-sum_i int log m_i(0,o)[p_i(t,o)-p_i(0,o)]do. (FKS4.2)

The test on the underlying phase space is the Gaussian expectation of
`-log m_i(0,Y,Z)`. Formula (FKS1.3) shows that it has at most linear growth
in x and is bounded in its velocity-dependent part. Its first spatial
derivative and first two velocity derivatives are bounded at each fixed
r,eta. The bounded-jump Levy law has all moments; its generator formula
therefore differentiates the right side of (FKS4.2) at zero. That generator
value is exactly the transport plus jump expressions just estimated.
Consequently the ACTUAL entropy has upper right derivative

    limsup_(t downarrow 0) [S(t)-S(0)]/t
       <=-c r^[-sigma/(1+sigma)],      c=abC_0>0.      (FKS4.3)

## FKS5. What this rules out and what it leaves open

The initial posterior risk R_a and every fixed logarithmic function of it
are independent of r. Therefore no generic instantaneous Shannon inequality
can replace the negative power of r in FPS/FPL by a constant times a fixed
function of this risk. This is already false with a common constant jump
coefficient and zero mark-reveal term. The full conditional posterior,
rather than only a finite-degree velocity regression, still has a genuine
kinetic transport loss.

The initial data vary with r, and the label is asserted to be exactly
spatial only initially. This is a uniform local sharpness diagnostic, not
a single-law lower bound for every observation scale, and not an example
with I=chi(t,X_t) for almost every later time. A cancellation exploiting
that all-time condition remains logically possible and would need a new
temporal argument. The example makes that additional obligation explicit.
