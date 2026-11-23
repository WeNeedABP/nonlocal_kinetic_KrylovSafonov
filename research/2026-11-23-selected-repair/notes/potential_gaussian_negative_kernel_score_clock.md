# Gaussian negative curvature has a bounded actual fixed-output score clock

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **GSC37**.
Status: proved full-mark kernel estimate, actual conditional clock, and
finite potential moments; independent audit requested. The weighted
current/potential completion is not supplied by these estimates alone.

## 1. Why this is a different actual-history interface

RGC37 bounds the adverse frozen excess current by the critical constant
`C kappa^sigma`. The Gaussian's NEGATIVE curvature has additional decay
in its velocity score. This note retains that decay. At a FIXED output
`y` in the common free-transport chart, the source relative to y is an
actual kinetic process. It does not require a pair resampled from a
posterior at every time.

Read exact inherited sources:

* RTO35, `../../2026-11-22-rigorous-transfer/notes/contact_revealed_capped_observer_actual_history.md`,
  `b892602da21bb595d11a16dc13a3cc885e57455c`, with matching audit
  `caab12ddf955da4c6ca0d67e6c979a8bfb7967ba`.
* CFC35, `../../2026-11-22-rigorous-transfer/notes/challenge_capped_future_covariance_superpolynomial_passive_face.md`,
  `9b4d41fb047eb8281481c3d0de39505b6f4ad87a`.
* TPD26, `../../2026-11-16-evening-continuation/notes/root_explicit_actual_terminal_power_and_near_constant_dimension.md`,
  `6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630`; its stopping/projection
  interface was also checked in BRC36 and its complete matching audit
  `616ab8553e696b62425563e66f8bc9717fc017f1` /
  `18786ce0cf0225a39c3fe1e7847c599dc2d6c717`.

The current source RGC37,
`repair_relative_gray_clock_with_retained_decision_reserve.md`, frozen
blob `a2f0a7e6c755c3016a639dc9f61ec1aa20dafbeb`, was read in full.
Only its exact frozen-current representation is used below.

## 2. Full stable negative curvature of a Gaussian

Let K be a centered positive phase Gaussian, and let L map a physical
velocity mark into phase. Suppose its mark metric is isotropic:

    L^T Gamma^(-1)L=kappa^2 I_d.

For phase displacement `z-y`, define the d-dimensional whitened score

    xi=kappa^(-1)L^T Gamma^(-1)(y-z).

The exact receiving identity is

    delta_(Lw)^2 K(y-z)/K(y-z)
       =2[exp(-kappa^2|w|^2/2) cosh(kappa xi.w)-1].          (S1)

Thus its full negative-curvature ratio is

    A_Gamma(z,y)
      =int [ -delta_(Lw)^2 K(y-z)/K(y-z) ]_+ nu(dw)/2
      =C kappa^sigma N_(d,sigma)(xi),

    N_(d,sigma)(xi)
      =int [1-exp(-|u|^2/2)cosh(xi.u)]_+
                                              |u|^(-d-sigma)du. (S2)

For every `0<r<min(1,sigma)`,

    N_(d,sigma)(xi)<=C_(d,sigma,r)<xi>^(-r).                (S3)

Here and below `<z>=(1+|z|^2)^(1/2)`. Every physical mark is included.

### Proof of the score decay

For `R=|xi|<=2`, the bound follows from
`[1-exp(-|u|^2/2)cosh(xi.u)]_+<=min(C|u|^2,1)`.
For large R write `u=rho omega`. On `rho<=1`, negativity requires

    log cosh(R rho omega_1)<rho^2/2,

and hence `|omega_1|<=C/R`: on the bounded range allowed by this
inequality, `log cosh s>=c s^2`. The angular mass is at most C/R
(in d=1 the admissible angular set is empty for sufficiently large R).
The integrand is at most C rho^2. This part costs at most C/R.

For `rho>=1`, `log cosh s>=|s|-log 2` gives the necessary angular
restriction `|omega_1|<=C rho/R`. Its mass is at most
`C min(1,rho/R)`, with the same inequality valid in d=1. The radial
part up to R is therefore at most

    C R^(-1) int_1^R rho^(-sigma)d rho,

and all `rho>=R` cost at most `C R^(-sigma)`. Consequently the sharper
bounds are `C R^(-sigma)` for sigma<1, `C(1+log R)/R` for sigma=1,
and `C/R` for sigma>1. Each implies S3. No positive large-mark term
has been discarded from a signed integral; S2 itself is a declared
nonnegative negative-part integral.

## 3. RTO has exactly the required isotropic block geometry

Fix one terminal T, set `h=T-t`, `alpha=1+1/sigma`, `beta_s=1/sigma`,
and undo the free-transport chart at calendar t. The RTO covariance
then has the exact distribution

    Gamma_phys=D_h Sigma D_h,
    D_h=diag(h^alpha I_d,h^beta_s I_d),

    Sigma=[[S_2 I_d,-S_1 I_d],[-S_1 I_d,S_0 I_d]],
    S_j=int_(0,1) int v^j min(b,A(1-v)^(2/sigma)) N_0(dv,db). (S4)

The normalized Poisson intensity is the same fixed stable-variance
intensity as in CFC. The law of Sigma is independent of t,T,h.
Each variance mark is isotropic in velocity, so these are scalar
blocks, not an assumption that an arbitrary covariance has this form.

Almost surely `S_2>0` and `Delta=S_0 S_2-S_1^2>0`. Define

    g=S_2/Delta,   c=S_1/S_2>=1.

CFC/RTO's positive and inverse covariance moments give every fixed
positive moment of g. No upper bound on c is required below. For the
physical mark map `Jw=(0,w)`, S4 gives

    J^T Gamma_phys^(-1)J=h^(-2beta_s) g I_d,
    kappa=h^(-beta_s)sqrt(g).                              (S5)

Fix an output `y=(bar x,bar v)` in free coordinates. Along an actual
physical particle put

    Y_t=X_t-bar x-t bar v,   W_t=V_t-bar v.

Then `dY=Wdt`, and W retains the original actual even row bounds.
The score in S2 equals, up to an irrelevant overall sign,

    xi=h^(-beta_s)sqrt(g)[W_t+cY_t/h].                      (S6)

The fixed output is a deterministic kinetic reference trajectory.
It is not another source freshly sampled from a Gaussian posterior.

## 4. Actual fixed-output clock after independent covariance averaging

Fix `0<r<min(1,sigma)`. For the full future Poisson realization N,
write the pointwise majorizing clock

    a_N(t,z;y)=C kappa_(t,N)^sigma
       <kappa_(t,N)[W+c_(t,N)Y/h]>^(-r),                    (S7)

with C chosen so that S2--S3 give `A_(Gamma_t(N))(z,y)<=a_N(t,z;y)`.
The independent averaged clock is the deterministic nonnegative test

    abar(t,z;y)=E_N a_N(t,z;y).                             (S8)

On ANY actual kinetic law with the fixed even bounds, independent of
the realized observer N, this clock satisfies

    E[ int_S^T abar(t,Z_t;y)dt | F_S ]<=K                    (S9)

at every honest physical stopping start S. K is independent of H,R,
the starting phase, y, and the controlled annulus. It depends on the
fixed actual row bounds, sigma,d,r, covariance cap and observer
intensity. The latter can lie in a fixed positive compact interval.

### Proof using the literal terminal projection

Condition on the physical past at S, and first fix `t>S` and the
independent normalized covariance at t. Set `u=t-S`, `h=T-t`.
The terminal variable in S6 before multiplication by kappa is

    U_t=W_t+cY_t/h.

It is represented on `[S,t]` by the exact drift-free projection

    Z_s=(c/h)Y_s+[1+c(t-s)/h]W_s.

Its jump multiplier is `1+c(t-s)/h>=1`. Therefore its stable clock
is at least u, its ellipticity ratio is unchanged, and TPD applies
conditionally without a density or an initial moment. Choose
`0<b_0<min(r,b_TPD)`, where `b_TPD>0` is the d-dimensional TPD power.
The usual soft-ball sum gives

    E_S <kappa U_t>^(-r)
       <=C min(1,[kappa^(-1)/u^beta_s]^b_0).                (S10)

This is uniform in c and in the actual starting phase. The center y
is fixed, or may be F_S-measurable and then held fixed. Nothing in
TPD is being conditioned on future physical noise.

By S5, multiplying S10 by kappa^sigma and averaging N gives

    E_S abar(t,Z_t;y)
      <=C h^(-1) E[g^(sigma/2)
              min(1,(h/u)^(b_0/sigma)g^(-b_0/2))]
      <=C h^(-1) min(1,(h/u)^(b_0/sigma)).                  (S11)

Both needed g moments are finite and uniform. Substitute
`v=(t-S)/(T-S)` and integrate:

    int_0^1 (1-v)^(-1)
               min(1,[(1-v)/v]^(b_0/sigma))dv<infinity.

This proves S9, including every honest starting stop. Revealing N
for this conditional calculation does not change the physical row,
because the already-fixed RTO law does not inspect realized N.
The FINAL averaging in S11 is essential: S9 is not asserted with
one deterministic K after conditioning on an arbitrary full N.

## 5. All finite moments of the unaveraged future clock

For later potential calculations, the unaveraged clock has every
fixed integer moment under the product of the physical law and the
independent observer. More precisely, for every integer `p>=1`,

    E_N E_(t,z) [int_t^T a_N(s,Z_s;y)ds]^p <=C_p,           (S12)

uniformly in t,z,y and the same fixed row class. This is not a claim
of uniform exponential moments, or of a bound conditional on all N.

To prove it, order p calendar times `t<t_1<...<t_p<T`, condition on
the full independent N, and apply the physical TPD estimate S10
backwards at each time. With `h_j=T-t_j`, `Delta_j=t_j-t_(j-1)`,
and `delta_0=b_0/sigma`, the resulting deterministic N factor is

    F_j=C h_j^(-1)g_j^(sigma/2)
           min(1,(h_j/Delta_j)^delta_0 g_j^(-b_0/2)).

Hölder over N and CFC's moments give

    ||F_j||_(L^p(N))
       <=C_p h_j^(-1)min(1,(h_j/Delta_j)^delta_0).           (S13)

This uses only the marginal scaled covariance law at each time;
independence of different g_j is NOT assumed. Each last-time integral
of the deterministic kernel in S13 is uniformly bounded, by exactly
the integral in section 4. Iterating those integrals and multiplying
by the ordered-simplex factor p! proves S12. Nonnegative truncation
and Tonelli justify the expansion before finiteness is known.

For a fixed already-selected Markov row define the actual future
potential, retaining N as an independent parameter,

    P_N(t,z;y)=E_(q,t,z) int_t^T a_N(s,Z_s;y)ds.             (S14)

Jensen and S12 give `E_N P_N(t,z;y)^p<=C_p`. Along the same actual
law it has, for almost every N under each admitted entrance, the
ordinary conditional-potential version

    dP_N=dM_N-a_N(t,Z_t;y)dt,   P_N(T)=0.                   (S15)

The expectation is over the actual q future, with the true full
physical process. P_N is not uniformly bounded for every N. This
note does not insert P_N into the original capped fields or claim
that the original optimizer also optimizes a modified functional.

## 6. Gaussian-weighted potential moments are also finite

The covariance correlation cannot simply be discarded, but S12 is
strong enough for one useful weighted statement. For every fixed
integer `p>=1`,

    E_N int K_(Gamma_t(N))(y-Z_free)
                       P_N(t,z;y)^p dy <=C'_p,             (S16)

uniformly in t,z, where y remains in the same free chart. In
particular for every fixed gamma>=0,

    E_N int K_(Gamma_t(N))(y-Z_free)
                       exp(-gamma P_N(t,z;y))dy
                              >=exp(-gamma C'_1)>0.        (S17)

For the proof change to the current physical chart and then set the
whitened natural-coordinate displacement `r=D_h^(-1)(y_phys-z)`.
The Jacobian cancels the deterministic covariance scaling and the
Gaussian becomes `K_Sigma(r)`. For any fixed M>n, Gaussian decay
and CFC's positive and inverse moments give

    [E_N K_Sigma(r)^2]^(1/2)<=C_M(1+|r|)^(-M).              (S18)

Indeed square the Gaussian, use
`exp(-|r|^2/||Sigma||)<=C_M |r|^(-2M)||Sigma||^M`
away from zero, and pay the determinant inverse times this norm
power by Cauchy--Schwarz and the stated moments. Near zero the
determinant inverse moment alone suffices.

For each fixed r the corresponding y is deterministic. Apply
Cauchy--Schwarz to `K_Sigma(r) P_N(t,z;y)^p`, use S12 with exponent
2p, and integrate S18. This proves S16 despite their correlation.
Finally `N,y` with density `K_Gamma(y-Z_free)` is a probability
measure. Jensen for the convex exponential proves S17.

S17 is an averaged row-mass bound. It does NOT supply a uniform
positive row-mass bound for every realized N, nor a regularity
bound for derivatives of the normalizing factor.

## 7. The exact frozen-current domination and its remaining weight gate

At a fixed covariance, source and old decision, RGC's frozen loss is

    L_0(z,theta(y))
       =g_0(z)e^theta+g_1(z)e^(-theta)-2sqrt(g_0(z)g_1(z))>=0.

For the literal excess row `0<=r(z,w)<=Q`, a change of output variable
in the paired receiving terms gives

    J_frozen(r;Gamma)
      =int mu(dz)int dy L_0(z,theta(y))
                        int r(z,w)delta_(Lw)^2 K(y-z)nu(dw)/2
      >=-Q int mu(dz)int dy K(y-z)L_0(z,theta(y))a_N(t,z;y).
                                                               (S19)

The inequality is pointwise before any source, output or covariance
average. It preserves the same old decision, original source fields,
and every receiving mark. Common shifted features simply multiply
L_0 by their common factor s(t).

S9 cannot by itself replace the right side of the covariance average
of S19 by the product of an unweighted clock bound and a current gap.
The weights `K_Gamma L_0(theta_Gamma)` depend on N and on the current
output y. Nor may y be resampled from its posterior at each time and
then treated as the fixed reference of S9.

S14--S17 supply an actual future potential and a quantitative bound
even under the one-time Gaussian kernel weight. A closing use still
has to compute the COMPLETE derivative of any corrected observable,
including potential receiving increments, its covariance dependence,
the original height constraints and the remaining floor/copy reserve.
No such completed comparison is asserted here. In particular neither
S9 nor S17 alone proves that the weighted excess current in S19 is
paid, or that the unrestricted Holder target has been resolved.
