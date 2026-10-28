# Temporal frequency blocks and an actual nonlinear spatial response bound

Date: 2026-10-28. Author: /root/counterexample_probe. The sharper direct
free-characteristic scaling in TSR3 was independently supplied by
/root/entropy_approximation. Status: complete
auxiliary argument; independent audit requested. Unlike MFR/MFD, the
baseline here has NO OU drift. The result concerns finite-time actual
laws on T^d_x x R^d_v, not a solution of the unrestricted Holder target.

## TSR1. Free causal response and the two norms

Fix 0<sigma<2 and a constant isotropic stable velocity generator with
Fourier symbol -a|eta|^sigma, a>0. Write P_s for its free kinetic
forward semigroup. Its projected position transition density, given
initial (x,v), is

    G_s(y-x-sv),
    Ghat_s(n)=exp[-a|n|^sigma s^(sigma+1)/(sigma+1)],

on the spatial torus of period 2pi, with normalized Haar measure.
Fix a positive radial probability reference

    pi(v)=c(1+|v|^2)^(-(d+beta0)/2),  beta0=sigma/2.

Every one-dimensional marginal of pi is bounded by the same constant.
For a signed source H(t,x,v), extended by zero outside its prescribed
time interval, let R_w H be the spatial projection of the causal free
response to the half-centered velocity difference D_w H:

    R_w H(t,y)=int_0^infinity int
          D_(s w) G_s(y-x-sv) H(t-s,x,v) dx dv ds,
    D_z f=[f(.+z)+f(.-z)-2f]/2.                         (TSR1.1)

For 1/m<=|w|<2/m, m>=2, there are uniform bounds

    ||R_w H||_(L1(dt dx))<=C |w|^sigma ||H||_(L1(dt dx dv)),
                                                               (TSR1.2)
    ||R_w H||_(L2(dt dx))
       <=C m^(-sigma)e_sigma(m)
                        ||H||_(L2(dt dx dv/pi(v))),      (TSR1.3)

where

    e_sigma(m)=m^(-1/2),                      sigma<=3/2,
               m^(sigma-2),                  sigma>=3/2. (TSR1.4)

The two expressions agree at sigma=3/2. There is no logarithmic loss
at that order for this FREE characteristic.

The spatial zero mode is identically zero. These estimates permit
arbitrary temporal and spatial frequency multiplicity. The L2 bound
does not depend on a temporal Fourier frequency or a focal time.

## TSR2. The L1 endpoint is uniform after shell integration

The isotropic stable spatial density with Fourier transform
exp(-tau|xi|^sigma) satisfies

    ||D^2 p_tau||_L1<=C tau^(-2/sigma).

For completeness, subordinate a Gaussian by a positive sigma/2-stable
clock S_tau. Gaussian second-derivative L1 norms are at most C/S_tau,
and

    E[S_tau^(-1)]=int_0^infinity exp(-tau r^(sigma/2))dr
                                                   =C tau^(-2/sigma).

Mixture and periodization preserve the derivative bound. Taylor's
formula and the trivial difference bound, with
tau=a s^(sigma+1)/(sigma+1), now give

    ||D_(s w) G_s||_L1
       <=C min(1, |w|^2 s^(-2/sigma)).

Since sigma<2,

    int_0^infinity min(1, |w|^2 s^(-2/sigma))ds
                                                   =C_sigma |w|^sigma.

Tonelli and translation invariance prove (TSR1.2). No large-time
mixing estimate, initial velocity moment, or OU confinement is needed.
In particular

    int_(1/m<=|w|<2/m)|w|^sigma |w|^(-d-sigma)dw=C_d log 2,

so integration over a shell has an L1 operator bound independent of m.

## TSR3. The same small L2 response survives all temporal frequencies

Take the temporal Fourier transform and a nonzero spatial mode n,
N=|n|>=1, e=n/N. For initially smooth compact-time sources, (TSR1.1)
has transform

    Rhat_w H(omega,n)
      =int_0^infinity [cos(s n.dot w)-1]
         exp[-aN^sigma s^(sigma+1)/(sigma+1)] exp(-i omega s)
                                  Hhat(omega,n,s n) ds. (TSR3.1)

Change variables u=N s. The new oscillatory factor exp(-i omega u/N)
has modulus one. The remaining scalar kernel is

    K_(N,w)(u)=N^(-1)[cos(u e.dot w)-1]
                     exp[-a u^(sigma+1)/((sigma+1)N)].

Put h=N^(1/(sigma+1))>=1. The substitution u=h z and
|1-cos(u e.dot w)|<=C min((u/m)^2,1) give

    ||K_(N,w)||_L2(du)
       <=C N^(-1) h^(1/2) min((h/m)^2,1).

Indeed the remaining z integral is bounded by the integrable envelope
max(1,z^4)exp(-c z^(sigma+1)). After multiplying by m^sigma, the right
side becomes

    C m^sigma h^(-sigma-1/2) min((h/m)^2,1).

On 1<=h<=m this is C m^(sigma-2)h^(3/2-sigma); on h>=m it is
at most C m^(-1/2). Taking the supremum over h>=1 gives exactly
e_sigma(m) in (TSR1.4). This keeps the full characteristic before
optimization and avoids the critical logarithm of a coarser envelope.

To justify the Fourier-ray restriction in any dimension, put

    H_(omega,n,e)(z)=int_(e-perp) H_(omega,n)(z e+y)dy.

Fiberwise Cauchy--Schwarz against pi and the bounded pi marginal give

    ||H_(omega,n)||_L1<=||H_(omega,n)||_weighted,
    ||H_(omega,n,e)||_L2<=C||H_(omega,n)||_weighted.

One-dimensional Plancherel and Cauchy--Schwarz with K_(N,w) now pay
the entire ray integral. The constant is uniform
in BOTH omega and n. Plancherel in physical time and torus position
proves (TSR1.3). Approximation extends it to all sources with the stated
weighted L2 norm; agreement with the L1 definition holds on the
intersection by approximation and the two bounds.

## TSR4. Arbitrary increment dependence and entropy interpolation

Let rho(t,x,v)>=0 have mass one at almost every t in [0,T], and let
B(t,x,v,w) be bounded, measurable, and even in w. Its source on the
shell is exactly

    F=(1/2)int_shell delta_w^2[B(t,.,w)rho]nu(dw),
    nu(dw)=|w|^(-d-sigma)dw.

This is the finite-annulus adjoint gain/loss identity, with w fixed
while delta_w^2 acts on the whole product. Denote the projected causal
response by R_shell(B rho)=int_shell R_w(B_w rho)nu(dw).
Let

    E_T=int_0^T int rho log_+(rho/pi) dx dv dt<infinity.

For L>1 split u=rho/pi at u=L. The low part has weighted L2 norm at
most ||B||_infinity sqrt(LT), while the high part has L1 norm at most
||B||_infinity E_T/log L. Minkowski's inequality, (TSR1.2)--(TSR1.3),
and the shell mass C m^sigma therefore give, after restricting output
to [0,T],

    ||R_shell(B rho)||_(L1([0,T]xT^d))
      <=C ||B||_infinity
                 [T e_sigma(m)sqrt(L)+E_T/log L].       (TSR4.1)

The factor T in the low term comes from sqrt(LT) and the L2-to-L1
conversion on a time-space set of volume T. Taking L=e_sigma(m)^(-1)
for sufficiently large m gives

    ||R_shell(B rho)||_L1
      <=C ||B||_infinity
           [T sqrt(e_sigma(m))+E_T/log m].              (TSR4.2)

There is NO weighted-L2 assumption on rho in this conclusion. The
source remains the actual B rho. Uniform integrability with respect
to pi would suffice qualitatively; entropy supplies this explicit
modulus. No temporal smoothness of B is required.

## TSR5. Actual finite-shell laws supply the entropy

Start an actual conservative law from uniform position and the velocity
probability pi. Let its even multiplier be

    k_N(t,x,v,w)=a0+sum_(j=1)^N B_j(t,x,v,w)1_(E_j)(w),
    E_j={1/m_j<=|w|<2/m_j},  m_(j+1)>2m_j,
    lambda<=k_N<=Lambda,       |B_j|<=B_*.

It has X'=V, no continuous velocity martingale, and zero symmetric
truncation drift. Every finite N has a literal finite-proposal
construction: retain a fixed constant additive Levy density outside
the finite shell union and a constant lower density within it, then
add the bounded finite residual proposal intensities. This construction
permits measurable state/time acceptance. The conclusions below apply
to that actual law and, more generally, to any existing law with these
characteristics.

EAD applies with factor a0 and remainder the displayed shell sum. Its
actual critical remainder budget is at most

    E_R<=C T B_*^2 N,

because each shell has the same logarithmic width. The stable upper
bound supplies the needed uniform initial/future beta moment for any
0<beta<beta0. Consequently

    E_T(rho_N)<=C_T(1+N),                               (TSR5.1)

independently of shell locations, frequency multiplicity, and derivatives.
Here the relative entropy is bounded by phase positive entropy plus
int rho_N |log pi|, and |log pi(v)|<=C_beta(1+|v|^beta).

Here is a direct interface to the existing EUCLIDEAN EAD theorem,
independently supplied by /root/reset_trace during audit. Lift the
torus path to Xtilde_t=Xtilde_0+int_0^t V_s ds, with Xtilde_0 in a
fixed compact fundamental cell, and use periodic coefficients. Its
position and velocity beta moments are uniformly bounded, so EAD
applies directly to the lifted occupation. On spatial cell k in Z^d,
choose a reference density equal to q_k pi(v) divided by cell volume,
where q_k is proportional to (1+|k|)^(-d-beta). Its negative logarithm
is bounded by C(1+|Xtilde|^beta+|v|^beta). Thus the relative entropy
of the lifted occupation against this reference is at most EAD's positive entropy plus
the uniform moment payment, hence C_T(1+N). Projection modulo the
torus sends this reference to Haar times pi. The elementary entropy
data-processing/Jensen inequality under that projection gives the
same bound for the torus relative entropy. Its positive part exceeds
the full relative entropy by at most 1/e per unit physical time,
because u log u>=-1/e. This proves (TSR5.1) without importing a
separate torus entropy or heat-kernel theorem.

The finite-annulus forward equation and variation of constants give
the EXACT identity

    rho_(N,x)-1=sum_(j=1)^N R_(E_j)(B_j rho_N)           (TSR5.2)

on [0,T]. The free projected baseline is one because initial position
is uniform. This identity first holds for measures by the bounded
finite-annulus Duhamel formula; EAD then supplies the density and
entropy needed for (TSR4.2). In particular

    ||rho_(N,x)-1||_L1
      <=C_T sum_(j=1)^N
                  [sqrt(e_sigma(m_j))+(1+N)/log m_j].  (TSR5.3)

For ONE shell the actual spatial occupation approaches uniform in L1
as m tends to infinity, uniformly over all bounded admissible B, even
with arbitrary temporal, spatial, velocity, and increment dependence.
For many shells all shifted sufficiently far toward small increments,
(TSR5.3) gives the corresponding explicit finite-family restriction.

## TSR6. Exact limit of the conclusion

Dense focal times or many temporal Fourier targets within one shell
cannot evade (TSR4.2) by multiplicity alone. The theorem is a finite-time
nonlinear actual-source statement at fixed contrast, with no confinement
drift. It concerns spatial occupation in L1; it is not a pointwise
endpoint density bound and not a classical Holder estimate.

For a nested sequence, the global entropy bound grows with N. It does
not justify replacing E_T(rho_N) by a shell-local constant, nor does
(TSR5.3) telescope between successive actual laws: old shell sources
also change when rho_N changes. A separate compactness/telescoping
argument is required for a proposed infinite recursion. No unrestricted
same-clock overlap conclusion is asserted.
