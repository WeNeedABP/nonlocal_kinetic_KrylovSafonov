# Source-paid kinetic regularisation of the original carré current

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Status: complete auxiliary theorem; author reconstruction, independent review requested.
Identifier: **SCT34**, version 2. The unrestricted target remains open.

This proves a solution-dependent Hörmander-scale estimate for one exact signed
current. It requires no factorization, radial regularity, phase density, or
source--receiver symmetry of the physical coefficient. It does **not** estimate
the separate coloured row residual displayed in Section 6.

## 1. One original law and the precise source

Put `sigma=2s in (0,2)` and `nu(dw)=|w|^(-d-sigma)dw`. Let
`Z_t=(X_t,V_t)`, `0<=t<=H<=1`, be one conservative kinetic jump law of total
mass at most M on every physical-time slice, with `dX_t=V_t dt`, no continuous
velocity martingale, and its original symmetric-truncation convention. Its
predictable physical jump intensity is `q(t,omega,w)nu(dw)dt`, where
`0<=q<=Lambda`; evenness is needed for the centred row identity in Section 6,
not for the signed-current estimate itself. The law may depend on its entire
past. No velocity moment is assumed.

Let g be a bounded adapted feature with actual receiving increment
`delta_w g(t,omega)=g(t,Z_(t-)+(0,w))-g(t,Z_(t-))` in the state-function case.
More generally use its actual mark increment on this same history. Suppose

    E_g = E integral_0^H integral q |delta_w g|^2 nu(dw)dt < infinity.  (S1)

Expectation is an integral against the original mass-M population, not a
renormalized rare cohort. Define the signed current distribution by

    <Xi_g,phi> = E integral_0^H integral
                  q delta_w g [phi(t,Z_(t-)+(0,w))-phi(t,Z_(t-))]
                  nu(dw)dt.                                      (S2)

For compact smooth phi, this is absolutely integrable by Cauchy--Schwarz,
the bound on q, and `integral min(|w|^2,1)nu(dw)<infinity`. Thus (S2)
defines a distribution; it need not be a finite signed measure.

Fix any structural constant `u>0` and let `S_tau` be the constant-u stable
kinetic semigroup. Write

    Theta_tau(x,v)=(x+tau v,v),
    S_tau^*delta_z(dy)=p_tau(y-Theta_tau z)dy.

The Duhamel image of (S2) has the formal expression

    C_g(t,y) = integral_0^t E integral q delta_w g
       [p_(t-r)(y-Theta_(t-r)(Z_(r-)+(0,w)))
                        -p_(t-r)(y-Theta_(t-r)Z_(r-))]nu(dw)dr.    (S3)

Finite annular truncations define (S3) first. The estimates below show that
they converge in the stated norms, independently of the chosen exhaustion.
In particular C_g is an actual signed occupation **density** in spacetime.
No transition density at every selected terminal time is asserted.

## 2. The kernel estimate that transfers velocity noise to position

Set

    Q=d(1+2/sigma),        a_x=1+1/sigma.

At positive age tau the constant kinetic kernel satisfies, for `1<=p<infinity`,

    ||delta_(tau w,w) p_tau||_p
       <= C_p tau^(-Q(1-1/p)) min(1,|w|tau^(-1/sigma)).             (S4)

Here delta denotes a first translation difference. Spatial and velocity output
differences satisfy the stronger product estimates

    ||Delta_h^x delta_(tau w,w) p_tau||_p
       <= C_p tau^(-Q(1-1/p))
          min(1,|h|tau^(-a_x)) min(1,|w|tau^(-1/sigma)),            (S5)

    ||Delta_b^v delta_(tau w,w) p_tau||_p
       <= C_p tau^(-Q(1-1/p))
          min(1,|b|tau^(-1/sigma)) min(1,|w|tau^(-1/sigma)).        (S6)

These are constant-reference estimates, not regularity claims about q.
For completeness, the time-one kinetic density is a Gaussian mixture obtained
by subordinating Brownian velocity with a sigma/2-stable increasing clock.
Two separated clock intervals bound its covariance below by a fixed positive
multiple of the smaller of two positive stable increments. Those increments
have every negative moment: their Laplace transform and the Gamma integral
give this directly. Conditional Gaussian derivative estimates then give
finite L1 and Linfinity norms for all time-one derivatives needed in
(S4)--(S6). Interpolation gives Lp. Kinetic scaling gives their powers of tau.
For (S5), use the four bounds with no derivative, the x derivative, the
`(tau w,w)` derivative, and their mixed derivative; the minimum of these
four bounds is the product of the two displayed minima. (S6) is identical.

This is the same reference mechanism used in yesterday's finite-activity
theorem, source `8496f62ba3df9bcec168bef774eea1199727b2ae`, Section 3;
the product estimates and energy-current use here are separate derivations.

Radial integration yields the exact scaling

    integral min(1,|w|tau^(-1/sigma))^2 nu(dw)
       = |S^(d-1)| [1/(2-sigma)+1/sigma] tau^(-1).                 (S7)

The factor `tau^(-1/2)` after taking a square root is the weak diffusion
scale. The displacement `tau w` in position is essential; dropping it would
lose the kinetic spatial exponent.

## 3. L2-time integrability on the original source carrier

Let

    e(r)=E integral q |delta_w g(r)|^2 nu(dw),
    beta_p=Q(1-1/p).

Minkowski in the output and Cauchy--Schwarz against the **same** source
measure, using (S4)--(S7), give

    ||C_g(t,.)||_p
       <= C_p sqrt(M) integral_0^t
                         sqrt(e(r)) (t-r)^(-beta_p-1/2)dr.        (S8)

No event normalization, independently selected receiver, or future-law
substitution occurs. The fact that the actual source has ordinary `dr`
and mass at most M at each r is used here. It is stronger than an arbitrary
spacetime point-source hypothesis.

For

    1<=p<p_c(Q):=2Q/(2Q-1),                                      (S9)

the age kernel in (S8) is integrable. Young's inequality in physical time,
with `||sqrt(e)||_2=sqrt(E_g)`, proves

    ||C_g||_(L2(0,H;Lp(phase)))
       <= C_p sqrt(M E_g) H^(1/2-Q(1-1/p)).                       (S10)

The constant may diverge as p increases to p_c. No endpoint strong estimate
is claimed. Since Q>1, the range in (S9) lies below 2; Hölder in time also
gives

    ||C_g||_(Lp((0,H) times phase))
       <= C_p sqrt(M E_g) H^([1-Q(p-1)]/p).                       (S11)

At p=1 this is `||C_g||_L1 <= C H sqrt(M E_g)`. Thus the original signed
current is small in occupation variation when its actual jump energy is
small, although Xi_g itself can have infinite variation.

## 4. Hörmander-scale translation bounds

Use (S5) with p=1 in the same argument. The time-convolution kernel now is

    K_h(tau)=tau^(-1/2) min(1,|h|tau^(-1-1/sigma)).

Splitting at `tau=|h|^(sigma/(1+sigma))` gives

    ||K_h||_(L1(0,H))
       <= C min(H^(1/2), |h|^(sigma/[2(1+sigma)])).                (S12)

Hence

    ||Delta_h^x C_g||_(L2_t L1_phase)
       <= C sqrt(M E_g)
              min(H^(1/2),|h|^(sigma/[2(1+sigma)])).              (S13)

Likewise, (S6) and the split at `tau=|b|^sigma` give

    ||Delta_b^v C_g||_(L2_t L1_phase)
       <= C sqrt(M E_g) min(H^(1/2),|b|^(sigma/2)).                (S14)

Thus this exact current has velocity Besov order `sigma/2=s` and spatial
Besov order `sigma/[2(1+sigma)]=s/(1+2s)` in L2 physical time and L1
output. These are the weak kinetic scaling exponents. This statement is
about the source image, not an unweighted Sobolev norm of the original f.
For L1 in physical time, multiply the right sides by `H^(1/2)`.

The estimates also have the direct dual form. For any bounded spatial test
Phi with `||Phi||_(L2_t Linfinity_x)<infinity`, pairing its translation
difference with the projected current is bounded by the right side of
(S13) times that norm. This is a quantitative regularisation mechanism
for actual source observables; no phase-adjoint Lq premise is imported.

## 5. Spatial projection and power-height energy

Project (S3) in output velocity. The exact spatial reference kernel is the
sigma-stable density k_tau with Fourier transform

    exp[-c_u tau^(1+sigma)|xi|^sigma/(1+sigma)].

The receiving centre is `X_r+(t-r)(V_r+w)`, while the sending centre is
`X_r+(t-r)V_r`. The original source velocity remains in both centres.
All proofs hold with

    Q_X=d(1+1/sigma)

in place of Q, and (S13) remains unchanged. In particular the projected
signed current lies in `L2_t Lp_x` for
`1<=p<2Q_X/(2Q_X-1)`, with the corresponding H power in (S10).

There is an exact interface with convex power sources. For `1<p0<=2` and
`a,b>=0`, write

    B_p0(a,b)=b^p0-a^p0-p0*a^(p0-1)(b-a).

Then

    B_p0(a,b)>=(p0-1)|b^(p0/2)-a^(p0/2)|^2.                     (S15)

To check the constant, divide by a^p0 when a>0 and put t=b/a. The difference
between the two sides is
`(2-p0)t^p0+2(p0-1)t^(p0/2)-p0*t`, which is nonnegative by weighted
AM--GM with weights `(2-p0)/p0` and `2(p0-1)/p0`. The cases a=0 and
p0=2 follow directly. Thus the actual source Bregman energy of a height
F controls (S1) for `g=F^(p0/2)`, provided g is bounded as required.

More generally, (S3)--(S14) allow a nonnegative source-side weight W and
a passive label y. Replace the source by
`q W(t,omega,w,y) delta_w g delta_w phi`, retain y in the output with L1
norm, and use

    E_W=E integral dt integral nu(dw) integral dy
                                      q W |delta_w g|^2,
    integral W(t,omega,w,y)dy<=B.

The same proof gives `sqrt(B M E_W)` instead of `sqrt(M E_g)`, first in
`L2_t L1_y Lp_phase` and consequently in `L2_t Lp_phase L1_y` by Minkowski.
This permits a bounded
posterior/source weight only when it is genuinely attached to this
original source measure (or to a passive observer label). An
output-dependent weight cannot silently be pulled through the kinetic
convolution; its commutator is separate. If W uses a revealed future,
an independently justified Palm/source identity is still needed before
calling the weighted object an actual compensated source.

The current window's native convention is instead the **inverse power**
`F_p(u)=u^(-p)` for a positive height u. It has the particularly clean
inequality, for every p>0 and u,u'>0,

    D_Fp(u',u)>=|u'^(-p/2)-u^(-p/2)|^2,                         (S15a)

where `D_Fp(u',u)=F_p(u')-F_p(u)-F_p'(u)(u'-u)`. Dividing by F_p(u)
and writing a=u'/u, the difference is
`p(a-1)+2(a^(-p/2)-1)>=0`, the supporting-line inequality for the convex
function `a^(-p/2)`. Thus an actual inverse-power height source pays the
signed current of `g=sqrt(F_p(u))` with constant one. When u>=1 this g
is bounded by one. The source's actual weight, law and receiving height
must remain those used in its Bregman reserve. An output-posterior
weight is covered only if it has the source-carrier property stated
above; no such property is inferred merely from its name.

## 6. Exact coloured law identity and the remaining coefficient term

Suppose, at the classical/stopped stage, the actual feature has decomposition

    dg_t=b_t dt+dM_t,

or its finite-variation-measure version. At the physical jump use its literal
receiving value. The product rule against a smooth phase test is

    d E[g_t phi(t,Z_t)]/dt
      = E[g(T+L_q)phi + phi b] + <Xi_g,phi>_time.                (S16)

After comparison with the constant-u generator, the mild equation for
`mu_g(t)=E[g_t delta_(Z_t)]` therefore has four terms:

    mu_g = S^*mu_g(0) + S^*(b mu) + R_g + C_g.                   (S17)

The row term is exactly

    R_g(t,y)=(1/2) integral_0^t E integral
           g_r (q(r,omega,w)-u)
           delta^2_( (t-r)w,w ) p_(t-r)(y-Theta_(t-r)Z_r)
           nu(dw)dr.                                          (S18)

At this stage (S18) is a distribution; its asserted norm must be justified
separately. Evenness centres the coefficient without moving it to a receiver.
The drift source retains its sign and true finite variation. For a true stop,
the exit jump uses the actual post-exit feature, and the subsequent feature
may be frozen on the globally continued original law. Setting it to zero
would create a different source.

SCT34 proves strong kinetic regularisation of C_g and of a separately finite
drift source. It does **not** prove a bound for R_g, a cancellation of the
across-history coefficient covariance, a common overlap of two original
colours, or the target Hölder theorem. In particular `g` nearly constant
along original paths does not make `g(q-u)` small. A useful next step is to
retain the signed coloured row residual in a two-population entropy and
use (S13)--(S15) for its genuine feature-change component only.

## 7. Provenance and relation to existing work

The local Aleksandrov paper arXiv:2610.13921v1, Section 7, and Niebel's
kinetic-mollification paper arXiv:2605.13582v1 were inspected. Their local
finite-matrix or divergence-source input is not assumed for the target.
The positive Riesz-flux representation and matching audit, blobs
`25c02c2cf7231b903ba6a001ce7b90b949aace81` and
`3a220acea82d3b14b46c6d6c6a08a360ad7c6057`, were also read completely:
their fractional mass and principal transport commutator remain unremoved.

Yesterday's source-paid finite-activity theorem and projected corollary,
blobs `8496f62ba3df9bcec168bef774eea1199727b2ae` and
`70ad0bc556b6cc7a1e25472488fcf9438e8fa359`, regularize a different source:
the entire finite-variation coefficient perturbation. The current theorem
uses no such perturbation premise, but regularizes only the precise signed
carré current paid by (S1). Its natural native application still needs
the separate term (S18) and all original boundary/source identities.
