# A bounded absolute-power potential for the exact rational current

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: proved same-prior coefficient potential and its heat dissipation.
The physical-current inequality required by RDG/TSO is not closed here.

## RACP1. The two fixed kernels retain their distinct roles

In velocity dimension d, use RDG's rational and Cauchy probabilities

    p_R(u)=(d+1)c_d R^3/(R^2+|u|^2)^((d+3)/2),
    C_R(u)=c_d R/(R^2+|u|^2)^((d+1)/2).

The scale `R>0` stays fixed. Their Fourier transforms and ratio are

    hat p_R(eta)=(1+R|eta|)exp(-R|eta|),
    hat C_R(eta)=exp(-R|eta|),
    C_R(u)/p_R(u)=(R^2+|u|^2)/[(d+1)R^2].          (RACP1)

Let `J_R` be the probability mixture of Cauchy kernels with random scale
`R E`, where E is an independent exponential variable of mean one.
Then

    hat J_R(eta)=integral_0^infinity exp(-t)exp(-Rt|eta|)dt
                =1/(1+R|eta|),
    C_R=p_R*J_R.                                   (RACP2)

Thus the Cauchy observation is a further common probability convolution
of the rational observation. No finite variance is attributed to C_R.

## RACP2. Same-prior absolute-power bound for the noise numerator

Let `mu` be any finite positive velocity prior, and define

    f=mu*p_R,       Z=mu*(u p_R(u)),       g=mu*C_R.

Here Z is a vector numerator and `B=Z/f` is the conditional mean of the
added rational observation noise. The mean B need not be bounded.
For `1<=gamma<2`, RACP1 gives the pointwise kernel inequality

    |u|p_R(u)
       <=R(d+1)^(gamma/2)
              p_R(u)^(1-gamma/2) C_R(u)^(gamma/2).  (RACP3)

Indeed, after dividing by p_R and writing `z=|u|/R`, this reduces to
`z<=(1+z^2)^(gamma/2)`, valid for gamma at least one.
The triangle inequality and Holder under the SAME prior mu yield

    |Z|<=R(d+1)^(gamma/2) f^(1-gamma/2) g^(gamma/2).

Consequently

    integral |Z|^2/f^(2-gamma)
       <=R^2(d+1)^gamma integral g^gamma
       <=R^2(d+1)^gamma integral f^gamma.           (RACP4)

The last step is the probability convolution RACP2 and L^gamma
contraction. The constant is uniform for gamma in `[1,2]`. At gamma
one the usual conditional-noise second-moment bound gives a slightly
better dimensional constant, but no such sharpening is needed here.

No moment, density, smoothness, or bounded-support assumption on the
latent prior is required. Finite mass suffices. The argument also works
fiberwise in x after a common positive base observation, and hence after
integration in phase space. It does not replace the rational kernel by
the Cauchy kernel in the actual physical current: C_R is used only as a
larger observation in the proof of the bound.

## RACP3. Common heat pays gradients of the current coefficient

Apply any common auxiliary Gaussian heat observation to the same
numerator Z and denominator f, in arbitrary phase coordinates, and
denote the resulting fields by `Z_theta,f_theta`. The previous argument
still applies because the auxiliary convolution commutes with all fixed
velocity convolutions. Set

    B_theta=Z_theta/f_theta,
    V_R(theta)=integral |Z_theta|^2 f_theta^(gamma-2).

For `1<gamma<2`, the density `(f,Z)->|Z|^2 f^(gamma-2)` is jointly
convex. Therefore V_R decreases under common heat and, for generator
`Sigma:D^2`, has exactly the HPR/PCH dissipation

    -partial_theta V_R
      =integral f_theta^gamma [
          2|grad B_theta|_Sigma^2
        +4(gamma-1)sum_j B_theta.partial_j B_theta
                                     (Sigma grad log f_theta)_j
        +gamma(gamma-1)|B_theta|^2|grad log f_theta|_Sigma^2]
      >=[2(2-gamma)/gamma]
                   integral f_theta^gamma |grad B_theta|_Sigma^2. (RACP5)

At every auxiliary parameter, RACP4 supplies the matching absolute-power
edge

    0<=V_R(theta)<=R^2(d+1)^gamma integral f_theta^gamma. (RACP6)

The signed vector numerator causes no problem: its total variation is
finite because the rational noise has a finite first moment, and the
convex density is defined on all vector values. Smooth approximation
and positive regularization justify the displayed formula. In contrast
to a relative-power coefficient potential, no old-population negative
power or cap appears in RACP4--6.

## RACP4. The physical current is still a distinct term

For the actual population observed at fixed CURRENT velocity scale R,
the exact flux is `J=v f-Z`. Ignoring only separately displayed sources
and collision terms, its continuity equation is

    partial_t f+v.grad_x f=div_x Z+collision.

Hence the contribution of the current to the absolute power is

    P_abs=-gamma(gamma-1) integral f^gamma B.grad_x log f
          =(gamma-1) integral f^gamma div_x B.     (RACP7)

The equality holds after the appropriate spatial exhaustion; GMS pays
that interface in its stated reduced-law scope. RACP5 controls a
QUADRATIC spatial derivative of B under an auxiliary heat metric, while
RACP7 is a LINEAR derivative with the actual physical time sign.
No identity turns RACP7 directly into `-partial_theta V_R`.

For example, Cauchy--Schwarz gives only

    |P_abs|<=C(gamma-1) H^(1/2)
                    [integral f^gamma |grad_x B|^2]^(1/2),
    H=integral f^gamma.                             (RACP8)

In a stable kinetic future covariance of lag h, the spatial inverse
metric has size `h^(-2-2/sigma)`. Combining RACP8 with RACP5 therefore
has the scale

    C(gamma-1) h^(-1-1/sigma)
                            H^(1/2)(-partial_theta V_R)^(1/2).

Since the potential edge has size `R^2 H` with R fixed, this estimate
alone carries an extra `R h^(-1/sigma)` compared with a logarithmic
`H/h` scale. It is not the desired strict-current bound. A valid proof
must use further actual-law kinetic structure or a signed cancellation,
rather than infer closure solely from the convex potential.

The positive result here is the exact bounded absolute-power coefficient
potential for the rational transport noise. It complements NSP's
small-channel potential and isolates a concrete input available for a
future HPR-type spatial argument. It does not assert phase absolute
continuity, spatial L^{1+epsilon} occupation, or an improvement of TSO's
critical physical entropy coefficient one.
