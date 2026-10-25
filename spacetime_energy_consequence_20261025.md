# A spacetime energy consequence of the critical spatial pair bound

Date: 2026-10-25. Author: `/root/uniform_switching`. Status: complete
author-checked auxiliary consequence. It does not give spacetime absolute
continuity or solve the target.

Let rho_t be the projected surviving laws in MSE, 0<=t<=T, and let
nu(dt,dx)=dt rho_t(dx), extended by zero outside this interval. MSE at
`928b4617b9a1997b14ce6562fa6a8705e23d1843` gives, for some 0<alpha<1,

    int_0^T I_alpha(rho_t)dt<=C,
    I_alpha(rho)=int int |x-y|^(-alpha)drho(x)drho(y).

Its truncated kernel dominates the full Riesz kernel, so this formulation
follows directly. Then

    I_(1+alpha)(nu)<=C_alpha int_0^T I_alpha(rho_t)dt.  (SEC1)

Here the left side is the ordinary isotropic Riesz energy in the two
spacetime variables. To prove it, use the Riesz Fourier identity

    I_beta(eta)=c_(n,beta) int |zeta|^(beta-n)
                                      |hat eta(zeta)|^2 dzeta,
    0<beta<n.

This identity follows by writing |z|^(-beta) as a positive integral of
exp(-u|z|^2), applying the Gaussian Fourier formula and Tonelli, and then
approximating finite measures by Gaussians. Thus it applies even when the
measures are singular. For beta=1+alpha in dimension two,

    (tau^2+xi^2)^((alpha-1)/2)<=|xi|^(alpha-1).

Plancherel in time, applied to the bounded measurable function
t -> hat rho_t(xi) on [0,T], gives

    int |hat nu(tau,xi)|^2 dtau
        =C int_0^T |hat rho_t(xi)|^2 dt.

Integrating the preceding inequality in xi and using the one-dimensional
Riesz identity proves SEC1. All exchanges involve nonnegative integrands.

There is also a quantitative averaged projection consequence. For a real
slope a, let nu_a be the pushforward of nu by (t,x)->x-a t. For every
fixed A<infinity,

    int_(-A)^A ||nu_a||_(L2(R))^2 da<=C_A[C+T^2].    (SEC2)

The notation means that almost every projection has an L2 density and the
displayed squared norms are integrable. Indeed
hat nu_a(xi)=hat nu(-a xi,xi). The change tau=-a xi gives

    int_(-A)^A int |hat nu_a(xi)|^2 dxi da
      =int_(|tau|<=A|xi|) |hat nu(tau,xi)|^2/|xi| dtau dxi
      <=C_A I_1(nu).

The near-diagonal part of I_1 is bounded by I_(1+alpha), and its complement
by the squared total mass at most T^2. Fourier inversion in L2 gives SEC2.
These steps can first be performed after Gaussian smoothing, then passed
to the limit using weak L2 compactness or the nonnegative Fourier integral.

SEC1 is stronger than a bare dimension statement, but it still permits a
singular measure in the two spacetime variables. SEC2 averages slopes and
does not claim an L2 bound for every slope. AP1 separately gives a weaker
uniform integrability statement for each fixed moving spatial projection.
Neither result controls arbitrary spacetime receiving sets, so neither
supplies the missing projected occupation premise.
