# Dimension-independent shell response and the precise nonlinear norm gap

Date: 2026-10-28. Author: /root/counterexample_probe. Status: complete
forced-response extension; independent audit requested. Input: the scalar
hazard calculation MFR2--4 in
`counterexample_probe_multifrequency_shell_response.md`.

## MFD1. Geometry of the d-dimensional Fourier characteristic

Use the isotropic stable OU baseline in R^d_v, x on the d-dimensional
2pi torus, with gamma>0 and Fourier multiplier -a|eta|^sigma. Its
invariant velocity probability p0 has

    phat0(eta)=exp[-a|eta|^sigma/(gamma sigma)].

Use the radial increment shell 1/m<=|w|<2/m. Its nonnegative multiplier
is Q_m(eta)=m^sigma Q(|eta|/m), with
Q(z)<=C min(z^2,1), constants depending on d,sigma.

For spatial mode n!=0, set N=|n| and e=n/N. The OU Fourier
characteristic starting at zero is

    eta_s=(N/gamma)(1-exp(-gamma s))e.

Consequently the characteristic is STILL one-dimensional. The same
probability measure mu_N from MFR2 gives, for forcing L_m H_n,

    rhat_n(0)=-int [Q_m(u)/(a u^sigma)]
                                     Hhat_n(u e) mu_N(du). (MFD1.1)

The uniform density estimate dmu_N/du<=C/u for u>=U from MFR3 holds
for every N>0 without change. The constants absorb the dimension's
stable normalization. Reflection is no longer needed: e carries the
direction of n.

## MFD2. General source estimate with a weighted L2 norm

Suppose H(x,v) has finitely many spatial Fourier modes and

    ||H||_weighted^2
      =int_(T^d) int_(R^d) |H(x,v)|^2/p0(v) dv dx<infinity.

Its zero spatial mode is omitted from the response marginal, as in MFR.
The velocity Fourier restriction in (MFD1.1) is well-defined because
each H_n is integrable. Define its one-dimensional marginal along e by

    H_(n,e)(z)=int_(e-perp) H_n(z e+y)dy.

Let p_(0,e) be the corresponding probability marginal of p0. Its
Fourier transform is exp[-a|eta|^sigma/(gamma sigma)], so it is bounded
uniformly in e, by the integrability of that Fourier transform. Cauchy--
Schwarz on each transverse fiber gives

    |H_(n,e)(z)|^2
       <=p_(0,e)(z) int_(e-perp) |H_n(z e+y)|^2/p0(z e+y)dy.

Hence

    ||H_n||_L1<=||H_n||_weighted,
    ||H_(n,e)||_L2<=C||H_n||_weighted.                  (MFD2.1)

Its one-dimensional Fourier transform is Hhat_n(u e). On 0<u<U,
the ratio Q_m(u)/(a u^sigma) is at most C m^(sigma-2), and mu_N is
a probability, so that part of (MFD1.1) is at most
C m^(sigma-2)||H_n||_L1. On u>=U, the hazard density estimate bounds
the kernel by the scalar function

    f_m(u)=C min(m^(sigma-2)u^(1-sigma),
                                      m^sigma u^(-1-sigma)).

The calculation MFR4 gives ||f_m||_L2(U,infinity)<=C e_sigma(m),
where

    e_sigma(m)=m^(-1/2),                       sigma<3/2,
               m^(-1/2)sqrt(log m),           sigma=3/2,
               m^(sigma-2),                   sigma>3/2.

Cauchy--Schwarz in u, one-dimensional Plancherel for H_(n,e), and
(MFD2.1) give

    |rhat_n(0)|<=C e_sigma(m)||H_n||_weighted.           (MFD2.2)

The term m^(sigma-2) is no larger than C e_sigma(m). Summing over n
and applying Parseval in x proves the dimension-independent estimate

    ||R_m H||_(L2_x)<=C e_sigma(m)||H||_weighted.        (MFD2.3)

No periodicity or smoothness of H in velocity is required. The estimates
define a bounded extension to the full weighted L2 space. This is a
forced Fourier-response statement; it imports no differentiability of
a stationary probability with respect to a coefficient perturbation.

## MFD3. Arbitrarily many periodic coefficient modes

If H=p0 b with b periodic in v as well as x, the weighted norm is
int p0|b|^2. To compare this with unweighted velocity-torus L2 without
appealing to a tail estimate for p0, one can use the following direct
Fourier argument, which also makes the dimensional multiplicity clear.

For a velocity Fourier vector k in Z^d the response kernel contains

    exp[-c|u e-k|^sigma].

Uniformly in the unit vector e, the kernel from u>=0 to k in Z^d
has the two Schur bounds

    sup_u sum_k exp[-c|u e-k|^sigma]<=C,
    sup_k int_0^infinity exp[-c|u e-k|^sigma]du<=C.

The first follows by counting lattice points in successive unit annuli
around an arbitrary center; the second follows from
|u e-k|>=|u-e.dot k|. Cauchy--Schwarz with these two bounds gives a
uniform L2(du)->ell2(Z^d) operator norm. Applied to f_m, and with the
low-u exponentially decaying lattice tail handled as in MFR4, it yields

    sup_(n!=0) sum_(k in Z^d)|T_(n,k,m)|^2
                                      <=C e_sigma(m)^2.

Thus the first-response estimate for arbitrary finite trigonometric
coefficient b in MFR1.1 holds in EVERY dimension with the SAME rates
e_sigma(m), with dimension-dependent constants. There is no factor
m^(d/2): a Fourier characteristic samples a tube around a ray, rather
than the entire d-dimensional high-frequency ball.

## MFD4. Arbitrary bounded increment dependence within the shell

The first-response smallness also holds without a separated increment
factor. Let B(x,v,w) be any bounded measurable multiplier, periodic in
x and even in w at every base. Restrict it to 1/m<=|w|<2/m and perturb
the baseline by epsilon B there. The exact adjoint source at p0 is

    F(x,v)=(1/2)int_shell delta_w^2[p0(v)B(x,v,w)]nu(dw),
    nu(dw)=|w|^(-d-sigma)dw.                             (MFD4.1)

Here delta_w^2 acts on the whole v-dependent expression while w is
held as a parameter. This equality follows from the ordinary finite-
annulus gain/loss formula and the evenness B(x,v,w)=B(x,v,-w).

For one fixed w, its Fourier multiplier is -(1-cos(eta.dot w)).
On the shell, along any characteristic ray eta=u e,

    |1-cos(u e.dot w)|<=C min((u/m)^2,1).

This is m^(-sigma) times the multiplier upper bound used in MFD2.
Repeating that proof gives the per-mark operator bound

    ||R_w H||_(L2_x)
       <=C m^(-sigma)e_sigma(m)||H||_weighted.

Apply it to H_w=p0 B(.,.,w), whose weighted norm is at most ||B||_infinity,
since p0 is a probability and spatial Haar measure is normalized.
The stable mass of the shell is C m^sigma. Minkowski's integral
inequality therefore gives the complete first spatial response

    ||R_shell B||_(L2_x)<=C e_sigma(m)||B||_infinity.     (MFD4.2)

One can first use finite spatial Fourier polynomials and then pass by
L2 approximation; the bounded finite-annulus integral and these uniform
operator estimates justify the passage. The estimate is independent of
the number of spatial modes, velocity modes, increment subchannels, or
factorization rank. It is still a FIRST forced response around the
smooth stable OU baseline, not a nonlinear invariant-law estimate.

## MFD5. What a nonlinear use would still require

If an actual stationary correction satisfies the same forced equation
with source H=b rho, then (MFD2.3) bounds its spatial marginal by

    C |epsilon| e_sigma(m)
                         ||b rho||_(L2(dx dv/p0(v))).   (MFD5.1)

This implication is conditional on that weighted norm being finite;
uniform smallness over a family requires a UNIFORM bound for it. The
fixed-contrast kernel hypotheses, the saved entropy theorem, and POF's
Fourier decay do not supply that weighted L2 bound for an accumulated
rough invariant density. Entropy control must not be silently upgraded
to L2 control. Multiple shells would likewise require controlling this
source norm or a substitute throughout the actual nonlinear construction.

Accordingly, frequency multiplicity alone does not overcome the
linear small-shell loss from a smooth OU baseline, but this estimate
does not exclude an infinite nonlinear cascade with growing source
concentration. The OU confinement also remains outside the original
zero-drift problem. No conclusion about a classical target counterexample
or unrestricted regularity follows without these additional steps.
