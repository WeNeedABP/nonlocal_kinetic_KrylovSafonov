# Colored Duhamel identity and a uniform-Fourier posterior-loss obstruction

Date: 2026-10-26. Author: `/root/fresh_target_attack/parabolic_fiber/ehs_fresh_audit`.
Status: independently derived auxiliary identity and static interface
obstruction; not an actual kinetic counterexample or target conclusion.

Complete inputs read: `shell_response_20261026.md`, blob
`83949794a42407a05b5837b323d3658507410629`, and
`original_color_spatial_smoothing_20261026.md`, blob
`ca2f405f463a79a1a3baffe4ecb7025e8e4f5184`.
The original stopped-law assumptions and SR8 velocity-pair energy are
retained. No conditional velocity-density assertion is added.

## CDQ1. Exact product formula with the true solution color

Use SR8's convention X'=V and its actual stop zeta. Suppose 0<=F<=1 is
classical and, up to the triggering exit state,

    dF(s,X_s,V_s)=-h_s ds+dM_s,
    d<M>_s=Gamma_K(F)_s ds.

Write K_s(w)=[lambda+b_s(w)]|w|^(-d-sigma), where b_s is increment-even,
0<=b_s<=Lambda-lambda, and predictable. Set k=|xi|, e=xi/k,
r0=k^(-1/(1+sigma)), and

    D_k(tau)=exp[-kappa k^sigma tau^(1+sigma)/(1+sigma)],
    Phi_s^t=D_k(t-s)exp[-i xi dot(X_s+(t-s)V_s)].

The stable-floor backward equation cancels Phi's transport and floor
generator. Apply the semimartingale product formula to F Phi before the
stop. With eta=k(t-s) and
Delta_w F=F(s,X_s,V_s+w)-F(s,X_s,V_s), the surviving colored marginal

    m_xi^F(t)=E[1_{t<zeta}F_t exp(-i xi dot X_t)]

satisfies exactly

    m_xi^F(t)=A_xi^F(t)-E_xi^F(t)+R_xi^F(t)
                                     -S_xi^F(t)+C_xi^F(t),

where

    A_xi^F(t)=D_k(t) E[F_0 exp(-i xi dot(X_0+tV_0))],

    E_xi^F(t)=E[1_{zeta<=t}F_zeta D_k(t-zeta)
                       exp(-i xi dot(X_zeta+(t-zeta)V_zeta))],

    R_xi^F(t)=integral_0^t D_k(t-s) E[1_{s<zeta} F_s
       exp(-i xi dot(X_s+(t-s)V_s))
       integral [cos(eta e dot w)-1]b_s(w)|w|^(-d-sigma)dw]ds,

    S_xi^F(t)=integral_0^t D_k(t-s) E[1_{s<zeta} h_s
                    exp(-i xi dot(X_s+(t-s)V_s))]ds,

    C_xi^F(t)=integral_0^t D_k(t-s) E[1_{s<zeta}
       exp(-i xi dot(X_s+(t-s)V_s))
       integral Delta_w F [exp(-i eta e dot w)-1]K_s(w)dw]ds.

The sign of the source is negative. The cross term has coefficient one,
using Gamma(F,G)=integral Delta F Delta G K. It includes the ENTIRE
actual kernel, not only its nonconstant residual. The endpoint retains
F and velocity at the triggering exit jump.

The cross term is absolutely controlled by Cauchy--Schwarz in the jump
variable, since

    integral |exp(-i eta e dot w)-1|^2 K_s(w)dw
                  <=C |eta|^sigma.

Let E=E integral_0^zeta Gamma_K(F)_s ds and
S=E integral_0^zeta |h_s|ds. Tonelli in terminal time gives

    ||S_xi^F||_L1(0,T) <= C r0^sigma S,
    ||C_xi^F||_L1(0,T) <= C r0^(sigma/2) sqrt(T E).       (CDQ1.1)

Indeed, with tau=r0^sigma u,

    integral_0^infinity D_k(tau)dtau=C r0^sigma,
    integral_0^infinity D_k(tau)(k tau)^(sigma/2)dtau
                                          =C r0^(sigma/2).

The first identity also bounds both retained endpoints by C r0^sigma.
For the residual define the projected complex measure exactly as in
SR8c, with the additional multiplier F_s. Its total variation remains
bounded by (Lambda-lambda)mu_s^e. SR8d therefore yields only

    ||R_xi^F||_L1(0,T) <= C r0^(beta/2),                  (CDQ1.2)

with no vanishing energy/source factor. Hence the direct colored
extension is valid but does not improve the dominant residual order.

## CDQ2. Color tilting does not restore SR8's structural hypotheses

Even in the zero-source case, tilting the law by a positive solution
color produces the usual instantaneous jump kernel

    K^F(z,w)=K(z,w)F(z+w)/F(z).

Regularizing to F+eta, eta>0, makes this kernel uniformly comparable
to K. It does not make it increment-even:

    K^(F+eta)(z,w)/K^(F+eta)(z,-w)
                     =[F(z+w)+eta]/[F(z-w)+eta].

Thus the zero symmetric-truncation drift and even-kernel hypotheses of
SR0/SR8 cannot be imported for this tilted process merely from positivity.
The loss is precisely represented by the cross-Gamma term in CDQ1.
Applying domination by the original velocity marginal instead recovers
the original SR8 estimate, not a new spatial posterior estimate.

Color-level stopping can keep F bounded below on a high-color branch.
Optional stopping bounds the probability of leaving such a branch by
its initial gap plus accumulated absolute source, divided by the chosen
gap threshold. This does not restore increment-evenness for jumps to
receiving colors, and it leaves R_xi^F unpaid. A color tilt or color stop
alone therefore supplies no missing quotient cancellation.

## CDQ3. Explicit bounded-density obstruction to a Fourier-only closure

There is a static binary family on the REAL LINE with all of the
following properties:

1. The two spatial probability densities are bounded by 2, with disjoint
   supports up to null sets. Their equal-prior label is perfectly
   predicted before smoothing.
2. Both class densities, their mixture, and their colored subdensity obey
   a uniform Fourier decay bound C |xi|^(-1/2) for |xi|>=1.
3. At every fixed Gaussian smoothing length l>0, the posterior smoothing
   loss tends to its maximal binary value 1/4.

This is stronger Fourier decay than SR8 supplies, and no spatial
singularity is involved. It demonstrates why even separate colored and
uncolored Fourier estimates cannot alone close OCS5.

Here is a complete construction, with no Fourier-flatness theorem used
as an input. Define polynomials

    P_0(z)=Q_0(z)=1,
    P_(n+1)(z)=P_n(z)+z^(2^n)Q_n(z),
    Q_(n+1)(z)=P_n(z)-z^(2^n)Q_n(z).

Their coefficients are all +1 or -1 and their lengths are N=2^n.
For |z|=1 the recursion gives

    |P_n(z)|^2+|Q_n(z)|^2=2N,
    |P_n(z)|<=sqrt(2N).

Put M=2N and B_M(z)=(1-z^N)P_n(z). Its M coefficients a_j are +1 or
-1, their sum is zero, and

    sup_(|z|=1)|B_M(z)|<=2sqrt(M).

Define a signed step density on [0,1] by

    r_M(x)=a_j for j/M<=x<(j+1)/M,
    r_M(x)=0 outside [0,1].

It has zero integral and absolute value 1 on [0,1]. For the convention
r_hat(xi)=integral exp(-i xi x)r(x)dx,

    r_M_hat(xi)=[1-exp(-i xi/M)]/(i xi)
                                      B_M(exp(-i xi/M)).

Consequently

    |r_M_hat(xi)|<=C min(M^(-1/2),sqrt(M)/|xi|)
                 <=C |xi|^(-1/2),    |xi|>=1.             (CDQ3.1)

For each fixed xi the stronger first bound tends to zero. Let

    p=1_[0,1],       p_0=p+r_M,       p_1=p-r_M.

These are the claimed disjoint class densities of total mass one.
The mixture density is p and the label-one colored density is
q=(p-r_M)/2. Since |p_hat(xi)|<=2/|xi|, every indicated density satisfies
the same uniform half-power bound. This holds for every real frequency,
not only integer modes.

Let k_l be the real-line Gaussian density of variance l^2 and write
p_l=k_l*p, r_(M,l)=k_l*r_M. The original posterior is

    beta=(1-r_M)/2 on [0,1],

so E beta^2=1/2. The smoothed posterior is

    beta_l=(p_l-r_(M,l))/(2p_l).

Using integral r_(M,l)=0 gives the exact quotient identity

    J_M(l)=E beta^2-E beta_l^2
           =1/4-(1/4)integral_R r_(M,l)(x)^2/p_l(x)dx.    (CDQ3.2)

The bound |r_M_hat|<=C M^(-1/2) and the integrable Gaussian Fourier
multiplier imply r_(M,l)(x)->0 for every x (indeed uniformly for fixed
l). On the other hand |r_(M,l)|<=p_l, and p_l is a fixed probability
density. Dominated convergence gives

    integral r_(M,l)^2/p_l ->0,
    J_M(l)->1/4 for every fixed l>0.                      (CDQ3.3)

Thus the denominator in the posterior quotient causes no technical
loophole in this example; it is treated exactly. The obstruction is
the accumulation of color information across many small Fourier modes.

If smooth strictly positive class densities are desired, convolve p_0
and p_1 with an additional Gaussian of scale eta_M decreasing sufficiently
fast to zero. Fourier decay is preserved. For each fixed M, their
unsmoothed prediction error tends to zero with eta_M, so choose eta_M
to make it at most 1/M. Their fixed-l prediction risk still tends to
1/4: it is at least the risk after the original fixed-l Gaussian, by
data processing. Hence the smoothing loss again tends to 1/4. Smoothness
alone does not remove this static obstruction.

## CDQ4. Precise remaining obligation

The static family is NOT an original kinetic solution-color family with
small source and energy. No such claim is made. Dynamics may exclude it
through an estimate retaining simultaneous frequencies, the spatial
posterior quotient, or a capacity norm of the colored residual. What is
excluded is a closure that uses only the separate Fourier decay outputs
for the total and colored spatial laws, even with bounded densities and
near-perfect prediction before smoothing.

CDQ1 isolates what the true solution martingale supplies beyond ordinary
SR8: its new source and cross-Gamma terms are quantitatively small. The
F-weighted nonconstant-kernel residual remains structurally unchanged.
A successful OCS5 upper bound must therefore gain something from that
residual beyond applying SR8 to each mode, or must exploit additional
dynamic information not retained by the Fourier-only bounds.
