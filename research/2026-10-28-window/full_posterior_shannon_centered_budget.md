# Full binary-posterior Shannon production with the actual jump coefficient

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: new exact identities and a finite centered entropy budget; independent
audit requested. No sign is assigned to the transport term. The remaining
power loss does not close the logarithmic LSP observation estimate.

## FPS1. Actual observed equation

Let (X,V,I) be an existing conservative kinetic law in d dimensions, with
`dX=V dt`, immutable initial I in {0,1}, and predictable increment-even
jump measure

    K_t(dw)=k_t(w) nu_sigma(dw),
    lambda<=k_t(w)<=Lambda,       |w|<=R_0.

The retained jumps are bounded by R_0, as in the genuine change of law in
NVC; compact initial phase support supplies the moments needed below.
Both tag probabilities are positive. No Markovian conditioning or common
coefficient after observing the tag is assumed. The same argument works
with unbounded marks when the additional large-jump entropy integrals and
transport moments are separately justified; that extension is not needed.

Observe, independently at each fixed physical time,

    Y=X+r G_x,          Z=V+eta G_v,

where the G's are independent standard d-dimensional Gaussians. Let p_i(y,z)
be the subprobability densities for I=i, p=p_0+p_1, m_i=p_i/p. All are smooth
and p_i>0. Write

    A_i(y,z,w)=E[1_(I=i) phi_r(y-X) psi_eta(z-V) k_t(w)],
    a_i=A_i/p_i,          a=sum_i m_i a_i.

Then lambda<=a_i<=Lambda, and a_i(y,z,w) is even in w. Importantly, it is
the actual coefficient averaged under the actual tagged posterior.
The true transport flux has the exact Gaussian identity

    J_i=E[1_(I=i) V phi_r psi_eta]
       =z p_i+eta^2 grad_z p_i.                         (FPS1.1)

Consequently the observed equations, in distributional time and smoothly
in observed phase, are

    partial_t p_i+z dot grad_y p_i+eta^2 div_y grad_z p_i
       =int [A_i(y,z-w,w)-A_i(y,z,w)] nu_sigma(dw).     (FPS1.2)

The small-mark integral is interpreted in its even paired form. Derivatives
in the observed coordinates act only on the Gaussian kernels, so this
formula does not differentiate the original measurable coefficient.

Define Shannon label entropy and binary posterior risk by

    S= -int sum_i p_i log m_i,
    R= int p m_0 m_1.                                  (FPS1.3)

The Fisher quantities are

    F_y=int p sum_i |grad_y m_i|^2/m_i,
    F_z=int p sum_i |grad_z m_i|^2/m_i,
    F_yz=int p sum_i grad_y m_i dot grad_z m_i/m_i.

The exact entropy balance is

    S'=-eta^2 F_yz+J,                                  (FPS1.4)

where J is the centered full jump contribution defined below. The sign
of F_yz is indefinite. Thus even a positive jump term would not by itself
give entropy monotonicity.

## FPS2. Exact mark-tilted posterior identity on each finite annulus

For E_epsilon={epsilon<|w|<=R_0}, put m_i'=m_i(y,z+w) and

    tilde m_i=m_i a_i/a.

The finite-annulus contribution is exactly

    J_epsilon=int_phase int_Eepsilon
                    p sum_i m_i a_i log(m_i/m_i') nu(dw)

       =int_phase int_Eepsilon p a
          [D(tilde m || m')-D(tilde m || m)] nu(dw).    (FPS2.1)

This is just the log-sum identity. The positive term compares the
mark-tilted departing posterior with the receiving posterior. The
subtractive term is information about the tag revealed by the actual
mark rate. Replacing tilde m by m silently freezes the original
coefficient and is not legitimate.

For binary tags, Taylor's theorem for x log x on [lambda,Lambda] gives

    a D(tilde m || m)
       <=(a_1-a_0)^2 m_0m_1/(2lambda)
       <=C_(lambda,Lambda) m_0m_1.                    (FPS2.2)

Evenness gives the equivalent paired expression

    J_epsilon=(1/2)int_phase int_Eepsilon
       sum_i A_i(y,z,w)
           log[m_i(y,z)^2/(m_i(y,z+w)m_i(y,z-w))] nu(dw).
                                                             (FPS2.3)

Neither of the two nonnegative terms in (FPS2.1) is asserted to have a
finite full small-mark integral. Section FPS4 supplies the correct finite
centered limit instead.

## FPS3. Gaussian score estimates retain the small binary risk

For every beta in (0,1),

    F_y<=C_beta r^(-2) R^beta,
    F_z<=C_beta eta^(-2) R^beta,
    eta^2 |F_yz|<=C_beta (eta/r) R^beta.              (FPS3.1)

Here and below constants can depend on d, sigma, lambda, Lambda and beta,
but not on r, eta or the regularity of the coefficient. To verify the first
inequality, let h=m_1 and g_i=E[G_x |Y,Z,I=i]. Gaussian differentiation gives

    grad_y h= -r^(-1) h(1-h)(g_1-g_0).

For q>2 put B=E[|G_x|^q|Y,Z]. Conditional Jensen yields

    h(1-h)|g_1-g_0|^2
       <=C [h(1-h)]^(1-2/q) B^(2/q).

Holder in (Y,Z) bounds its integral by
`C R^(1-2/q) (E|G_x|^q)^(2/q)`. Take q=2/(1-beta).
The velocity estimate is identical and Cauchy pays the mixed Fisher term.
This proof uses the actual observation noise; no regularity of a conditional
velocity density is assumed before observation.

A second elementary estimate will pay the small-mark centering. For every
q>1 and alpha in (0,1),

    E[|log m_I(Y,Z)|^q] <= C_(q,alpha) R^alpha.        (FPS3.2)

Indeed, pointwise in h,

    h |log h|^q+(1-h)|log(1-h)|^q
       <=C_(q,alpha) [h(1-h)]^alpha,

and concavity of x^alpha completes the integration.

## FPS4. Finite centered small-mark budget

Assume 0<eta<=min(1,R_0). For every beta in (0,1), the full contribution of
|w|<=eta exists and satisfies

    |J_(<=eta)|<=C_beta eta^(-sigma) R^beta.          (FPS4.1)

More precisely, for 0<epsilon<=eta its tail obeys

    |J_(<=epsilon)|
       <=C_beta eta^(-2) epsilon^(2-sigma) R^beta.    (FPS4.2)

Here the centered contribution is defined through the observed equation:

    -(1/2) sum_i int log m_i(y,z)
       int_[marks] [A_i(y,z+w,w)+A_i(y,z-w,w)
                                      -2A_i(y,z,w)] nu(dw) dy dz.

This equals (FPS2.3) on finite annuli. Taylor's formula reduces its absolute
value to integrals of `|w|^2 |log m_i| |D^2_z A_i(y,z+s w,w)|` for |s|<=1.
Differentiating a Gaussian twice gives eta^(-2) times a degree-two Hermite
polynomial in the velocity observation noise. Moving the shift s w from
the posterior argument to that noise gives a weight of the form

    exp(-b dot G_v-|b|^2/2) H_2(G_v+b),  |b|<=|w|/eta<=1.

Its L^q norm is bounded uniformly for every finite q. The factor k_t(w)
is bounded by Lambda and may remain fully dependent on the actual past.
Holder, followed by (FPS3.2), therefore gives

    sum_i int |log m_i| |D^2_z A_i(y,z+s w,w)| dy dz
                   <=C_beta eta^(-2) R^beta.         (FPS4.3)

For any desired beta<1 choose the Holder exponent q' sufficiently close
to 1 and alpha<1 with alpha/q'=beta. This explains why beta=1 is not
claimed. Integrating |w|^2 against nu_sigma on |w|<=epsilon proves
(FPS4.2), hence the existence of the small-mark limit and (FPS4.1).

These bounds also justify the entropy chain calculation in FPS1. One may
first use finite phase cutoffs, replace each posterior by a fixed positive
mixture with the prior to regularize logarithms, and use finite mark
annuli. Gaussian score bounds justify the transport limits; (FPS3.2) and
the Hermite estimate justify the jump limits. Finite velocity moments pay
the spatial flux at infinity. Alternatively, compact initial support and
bounded jumps give a quadratic lower bound for log p_i and weighted L1
time derivatives of the observed densities, directly justifying the
entropy chain rule. The resulting identities hold distributionally in
time, and in integrated form between their absolutely continuous entropy
representatives.

## FPS5. A nonlocal positive term with an explicit kinetic-scale loss

Keep the nonnegative macroscopic term

    P_eta=int_phase int_(eta<|w|<=R_0)
                       p a D(tilde m || m') nu(dw).

By (FPS2.2) the remaining macroscopic term is bounded below by
`-C eta^(-sigma) R`. Combining with (FPS3.1) and (FPS4.1) proves

    S' >= P_eta
       -C_beta [eta^(-sigma)+eta/r] R^beta.           (FPS5.1)

In particular, with eta=r^[1/(1+sigma)] for sufficiently small r,

    S' >= P_eta
       -C_beta r^[-sigma/(1+sigma)] R^beta.           (FPS5.2)

This is a full, non-polynomial posterior estimate using the actual kernel.
It improves the inverse-r absolute transport coefficient in TBR/FPT, but
still contains a strictly negative power of the observation scale.

If I=chi(t,X_t) for the whole actual occupation, then

    S_(r,eta)(t)<=H(I|X_t+rG_x)
                 <=h_binary(2 R_x(r,t)),              (FPS5.3)

where R_x is the spatial-only posterior risk. The second inequality uses
MAP error <=2R_x and concavity of binary entropy. Hence S tends to zero in
time integral as r tends to zero, for any choice of eta(r). The available
LSP bound on the time-integrated R_x is only a negative power of log(1/r).
Even Jensen in time and any beta<1 leave the power loss in (FPS5.2)
unpaid. Exact all-time spatial visibility gives no sign for F_yz and does
not identify the two actual tagged rates a_i after positive spatial blur.

No spatial overlap lower bound for P_eta is asserted. In particular the
velocity mark shift in this observation leaves the observed spatial
coordinate unchanged. A ballistic future observation would shift both
coordinates, but then its label-risk bound is a further temporal
conditioning obligation, not a consequence of (FPS5.3).

## FPS6. The infinite reveal split really can diverge

Take an actual bounded-jump stable law starting at V_0=0, with two distinct
initial positions and I equal to their initial spatial label. Let its
predictable rate be k_t(w)=k_I, with two distinct constants in
[lambda,Lambda]. At time zero the observed density factors as

    p_i(y,z)=p_i^x(y) psi_eta(z),
    m_i(y,z)=h_i(y),             a_i=k_i.

At every finite observed y, both h_i are positive. The receiving posterior
equals the departing posterior for every velocity shift, so the full
centered jump entropy is exactly zero. But tilde m differs from m, and

    int p a D(tilde m||m) dy dz >0

is independent of w. Thus BOTH nonnegative terms in (FPS2.1) have infinite
integral over 0<|w|<eta, while their paired difference is zero. The label
is exactly spatial at this initial time and its original jump energy is
zero. This example prevents an unqualified separate reveal-entropy budget.
It does not have an exact spatial classifier at all later times and is
not an LSP counterexample or a counterexample to the original target.

For comparison the Hellinger affinity A=int sqrt(p_0 p_1) has the exact
finite-annulus jump term, with f=sqrt(p_0), g=sqrt(p_1) and primes denoting
receiving values,

    A'_jump=(1/2)int [U-V]^2
             -(1/2)int f g [sqrt(a_0)-sqrt(a_1)]^2,
    U=f sqrt(a_0) sqrt(g'/f'),
    V=g sqrt(a_1) sqrt(f'/g').                          (FPS6.1)

Both integrals include phase and mark measure. The same example makes
the two full small-mark terms separately infinite. Changing from Shannon
to this Renyi-type affinity does not remove the centering requirement.
