# Positive real Fourier columns localize the smooth-product L2 obstruction

Date: 2026-11-16 UTC. Author: /root. Identifier: LPF26, version 1.
Status: complete candidate; independent audit requested.

This strengthens RPF26's uniform GLOBAL spatial L2 obstruction to a
uniform LOCAL obstruction on any one fixed ball about the origin.
The same smooth compact spatial density and the same full smooth
Student velocity receiver are used for every row. The ellipticity
interval is fixed. The timewise Fourier representation remains an
extra coefficient-class restriction, and this is not a bounded
classical solution counterexample to the authoritative target.

## 1. Precise conclusion and fixed parameters

Take d=2, sigma=1/4 and p=1/8. There exist fixed 0<lambda<Lambda,
one fixed smooth compact probability density f_X on R^2, one fixed
smooth Student probability density eta on R^2, and a sequence of
actual original-even stable-comparable rows q_N such that, from

    Law(X_0,V_0)=f_X(x)dx tensor eta(v)dv,

for every fixed R>0 the actual spatial occupation satisfies

    ||rho_N||_(L2([1/2,1] times B_R(0)))^2
           >=c_R N^(43/64)/(log(eN))^4 ->infinity.       (LPF1)

If an occupation measure has no L2 density on the displayed set,
its norm is interpreted as infinity. The constants may depend on
R and the fixed parameters, not on N. The laws and rows are those
of RPF's general timewise Fourier-measure construction with the
following smaller, still fixed, Mellin exponents:

    beta_-=1/320, beta_*=1/160, beta_+=1/128.             (LPF2)

For these exponents MCL's same small-c calculation applies:

    B_beta=(3-sigma)beta+(2-sigma)^2-d
           =(11/4)beta+17/16>0,

and 0<beta_*<sigma. Choose one sufficiently small c>0 with
R_(beta_*)(c)>1, and FIX

    epsilon=1/R_(beta_*)(c), lambda=1-epsilon, Lambda=1+epsilon.

This choice is made once, before N varies. The coefficients are
q_N of RPF11, with its corresponding T_N and integer M_N. Only the
three fixed powers and the fixed initial spatial density are changed.
RPF1--4 then give the same lattice coefficient lower bounds with
beta_+ from LPF2. This is not a claim that RPF's older fixed epsilon
works for a different set of Mellin exponents.

## 2. A fixed source with nonnegative transform at every real frequency

Let u be the uniform probability density on [-pi,pi]^2, let z be
one fixed nonnegative smooth compact probability density, and put

    phi=u*z,        f_X=phi*phi_tilde,
    phi_tilde(x)=phi(-x).

Then f_X is a nonnegative smooth compact probability density and

    fhat_X(k)=|phihat(k)|^2>=0 for every real k.           (LPF3)

Moreover phihat(n)=0 at every nonzero integer vector n. Consequently
f_X periodizes to Haar probability modulo 2pi, as does M X_0 modulo
2pi for every positive integer M. This preserves the exact initial
Haar property used in RPF's projected periodic dynamics.

Choose eta(v)=C(1+|v|^2)^(-A) for any fixed A>d/2 with p<2A-d.
Both the native r receiver and eta_g=g^2/int g^2 are allowed choices.
Its Fourier transform is nonnegative at every real frequency.
Indeed, using the positive gamma integral,

    (1+|v|^2)^(-A)
       =Gamma(A)^(-1) int_0^infinity s^(A-1)e^(-s)e^(-s|v|^2)ds,

and Fourier transforming the Gaussian gives a positive integrand.
Tonelli or an initial Gaussian regularization justifies the formula;
A>d/2 makes the mixture integrable. Thus

    Phihat_0(k,eta)=fhat_X(k) etahat(eta)>=0              (LPF4)

at every real phase frequency. The initial law is independent of N.
Its product structure and fixed receiving width are literal.

## 3. Positivity is retained on the FULL real frequency space

For each RPF row q_N the coefficient is one negative cosine relative
to the constant stable baseline. In FMP's symmetric two-atom notation,
its multiplier is b=-1. The bounded characteristic Duhamel equation
therefore has the form

    Phi=G+epsilon K Phi,                                 (LPF5)

where K is a POSITIVE integral operator on real frequency-time
functions. Its kernel consists of stable damping, the nonnegative
physical symbol 1-cos(eta_r.w), and the fair two-sign recording of
the coefficient frequency. Its norm is at most one in the normalized
baseline convention. The free term is

    G(t;k,eta)=exp[-int_0^t|eta+(t-s)k|^sigma ds]
                                Phihat_0(k,eta+t k)>=0.

Since epsilon<1, the exact actual-law Neumann series converges
absolutely and every term is nonnegative. Hence

    Phi_N(t;k,eta)>=0                                   (LPF6)

for every real phase frequency and every t in [0,1]. In particular
this is not positivity only on the periodic integer lattice.
Neither an arbitrary initial law nor an arbitrary complex Fourier
multiplier would have this property; the source and signs in
Sections 2--3 are part of the construction.

The same fixed product still makes the initial projected phase
M_N(X_0+V_0) Haar, even conditional on V_0. Thus RPF's actual projected
clock and its power barriers remain unchanged. The uniform original
velocity p moment gives the same physical-time window. In particular,
with fixed c1,c2>0 and

    delta_N=c1 M_N^(-1) N^(-1-beta_+/p),

one has for every t in [1-delta_N,1] and N/2<=|n|<=N,

    Phi_N(t;M_N n,0)>=c2 N^(-beta_+).                   (LPF7)

There are at least cN^d such lattice points. The uniform actual
spatial p moment, also proved in RPF, gives at each physical time

    |Phi_N(t;k+u,0)-Phi_N(t;k,0)|<=C|u|^p               (LPF8)

for every real k,u. The constant is independent of the base frequency,
the row index and the physical time on [0,1]. It follows from
|exp(iu.x)-1|<=C_p|u.x|^p and the same actual X moment.

## 4. A fixed compact spatial cutoff loses no negative Fourier remainder

Fix R>0. Choose one nonzero nonnegative real psi in C_c^infinity
with support in B_(R/2), and let

    chi=psi*psi_tilde,   psi_tilde(x)=psi(-x).

Then chi>=0, its support lies in B_R, and

    chihat(u)=|psihat(u)|^2>=0,
    chihat(u)>=c_R>0 for |u|<=r_R                       (LPF9)

for some fixed positive r_R. Since chi is smooth and compact,
chihat is integrable.

For mu_(N,t)=Law(X_t) the finite cutoff measure chi mu_(N,t) has
Fourier transform

    (chi mu_(N,t))hat(k)
      =(2pi)^(-d) int chihat(u) Phi_N(t;k-u,0)du.         (LPF10)

This is literal Fourier inversion of chi and Fubini against a
finite measure. Every integrand is nonnegative by LPF6 and LPF9.
There is therefore no uncontrolled contribution from frequencies
outside a selected small neighborhood.

Choose c3>0 so that C c3^p<=c2/2 and put

    a_N=c3 N^(-beta_+/p).

For sufficiently large N, a_N<=r_R. By LPF7--8,
Phi_N(t;M_N n-u,0)>= (c2/2)N^(-beta_+) whenever |u|<=a_N
and t,n belong to the ranges in LPF7. Restricting the nonnegative
integral LPF10 to that ball yields

    (chi mu_(N,t))hat(M_N n)
          >=c_R N^(-beta_+(1+d/p)).                     (LPF11)

The physical frequency width here is a_N, not M_N a_N. Its cost
is exactly the d beta_+/p loss shown in the exponent. The rest of
the convolution is not discarded by an absolute-value inequality;
its sign is supplied by the actual full-frequency expansion.

## 5. Fixed-support Parseval and the local lower bound

Suppose the actual occupation has a local L2 density rho_N on
[1/2,1] times B_R. Its restriction multiplied by chi then has,
for almost every time, density chi rho_N supported in that fixed
ball. Periodize this density modulo 2pi. The number of nonzero
translates at any torus point is at most C_R, independent of N.
Cauchy--Schwarz and Parseval give

    sum_(k in Z^d) |(chi mu_(N,t))hat(k)|^2
                  <=C_R ||chi rho_N(t,.)||_2^2
                  <=C_R ||rho_N(t,.)||_(L2(B_R))^2.     (LPF12)

The frequencies M_N n are distinct integer vectors because M_N
is an integer. Summing LPF11 over the cN^d points of its annulus
and then integrating over the actual window of length delta_N
therefore proves

    ||rho_N||_(L2([1/2,1] times B_R))^2
       >=c_R M_N^(-1)
            N^(d-1-2beta_+-(2d+1)beta_+/p).              (LPF13)

For LPF2 and d=2,p=1/8 the exponent is

    1-1/64-5/16=43/64>0.

The integer microfrequency M_N is at most C(log(eN))^4, exactly as
in RPF because sigma=1/4. This proves LPF1. If the local measure
is not L2, the asserted failure of a uniform finite bound already
holds and no density is invented for the Parseval argument.

Every fixed ball about the origin works, with its own fixed cutoff
and constants. This conclusion is stronger than merely allowing a
spatial truncation radius to grow with the frequency index.

## 6. Scope and consequence for the research program

A structural uniform local L2 spatial occupation estimate for all
strict-reserve GENERAL TIMEWISE Fourier-measure rows is false even
from one fixed smooth compact spatial source times one fixed full
smooth Student velocity receiver. In particular a generic actual
propagation bound of that strength cannot be inferred solely from
these product and Fourier representation premises.

The conclusion remains a FAMILY obstruction. No single row with a
fixed smooth source is proved here to have non-L2 occupation. The
source is not supplied with the near-bit fidelity, immutable native
history, or a common actual harmonic classical field of a target
failure sequence. The construction also does not have fixed outgoing
frequency labels. It proves neither failure of weaker integrability
or absolute continuity, nor failure of colored overlap, nor a
bounded classical solution contradicting the saved Holder target.

The same-law cross source in HRC/HBT has additional cancellation and
small receiving-fidelity structure; LPF does not automatically apply
to it. Differences of initial laws can likewise cancel a common
adjoint concentration and are not estimated by this positive-column
construction. Those possibilities remain open.

## Exact dependencies and audit request

- RPF26 v1, notes/fourier_rounded_mellin_modes_and_smooth_product_column_obstruction.md,
  dcc6037fe0d6a71ba4f88943ce7ebf8d87286e87; root written audit
  54f58a03b546fed152e222804ae126569c18d1b0. Its complete periodic
  chain, rounded-label asymptotic, deterministic-time extraction,
  fixed product clock and uniform moment proofs were reconstructed.
  LPF changes the fixed exponents and source as explicitly stated.
- MCL26 v2, notes/fourier_mellin_cusp_and_timewise_spatial_column_limit.md,
  e2b3767e4c4cfec3710b5739866cab8428ebab0c; root audit
  d5f29069bb065728d059d6f18d0c5b750bb9ff48. The full sign calculation
  is used with the new fixed beta_*; its formula remains positive.
- FMP v1, research/2026-11-16-continuation/notes/fourier_measure_full_activity_martingale_problem.md,
  f61c863c3375a4b1fafcf8c65dceda872340ddc6; matching audit
  0b02deaf61f031ad5797c7af79dff6864a9435e5. Its actual bounded
  characteristic expansion is used on ALL real phase frequencies.

The new independent audit should check positivity on the complete
real Fourier space, the fixed source's Haar property, the compact
cutoff convolution sign, the frequency-width loss, and the local
Parseval exponent. No numerical certificate is substituted for those
steps. No exhaustive novelty claim against the historical corpus
is made for the localization device.
