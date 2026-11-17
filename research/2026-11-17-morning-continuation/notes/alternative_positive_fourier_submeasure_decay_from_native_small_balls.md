# Positive Fourier velocity submeasures have a pointwise kinetic power

Date: 2026-11-17 UTC. Author: `/root/alternative_route`.
Identifier: **PSF27**, version 1.
Status: complete auxiliary candidate; independent audit requested.
The complete Fourier velocity measure must have one positive scalar phase.
No such structure is asserted for general native colors.

PFM27 bounds a positive Fourier coefficient which dominates a fixed
fraction of the whole velocity marginal. Here that lower comparison is
removed. The coefficient may concentrate on any velocity submeasure.
The actual positive-age scalar small-ball bound supplies the missing
coercivity. A scaled rational test, estimated in L1 of the ACTUAL velocity
law rather than in supremum norm, gives the kinetic power
`beta/(1+sigma)`. The exact product-start natural ground transform pays
the small-ball premise at every original native color and birth fiber.

## 1. Full law and the scalar small-ball premise

Fix D>=m>=1, `0<sigma<2`, and a coordinate projection
`P:R^D->R^m` with `PP^T=Id_m`. Use an existing full natural kinetic law
with `X'=V`, or its position observation `x=PX`, and the complete generator

    Q(t,X,v,dw)=q(t,X,v,w) g(v+w)/g(v) |w|^(-D-sigma)dw,
    lambda<=q<=Lambda,        q(t,X,v,w)=q(t,X,v,-w),
    g(v)=c <v>^(-D-sigma).                                (PSF1)

The small-mark canonical drift is included through the paired original-
even formula. There is no transformed-evenness assumption, discarded
large receiver, or projected natural Markov process.

Let mu_t be its probability law on a physical strip J. For a fixed unit
vector e, put `r=e.v`. The additional input for Sections 2--5 is

    sup_c mu_t^V{|r-c|<=rho} <= C_SB rho^beta,
    0<rho<=1,       0<beta<1,       t in J.               (PSF2)

An almost-everywhere version in t suffices. Constants below may depend
on `C_SB,beta,D,sigma,lambda,Lambda`, but not on the center c, the
frequency, or any coefficient derivatives. Section 6 proves PSF2 for
the original product-start natural cohorts at a fixed positive age.

## 2. Small-ball integration of the scaled rational test

For `0<delta<=1`, define

    f_(c,delta)(v)=(r-c)/(delta^2+(r-c)^2),
    h_(c,delta)(v)=(r-c)f_(c,delta)(v)
                    =(r-c)^2/(delta^2+(r-c)^2).         (PSF3)

For each fixed delta these are bounded C2 tests, and
`r f_(c,delta)=h_(c,delta)+c f_(c,delta)` is bounded for each fixed c.
No unweighted velocity moment is needed in the phase test below.

Write `f_delta(u)=u/(delta^2+u^2)`. For j=0,1,2 its explicit rational
derivatives obey

    |f_delta^(j)(u)|<=C_j delta^(-1-j)
                         min(1,(delta/|u|)^(1+j)),     (PSF4)

with the value at u=0 interpreted by the first bound. Split into
`|u|<=delta`, the dyadic annuli between delta and one, and the complement
of the unit interval. PSF2 then gives, uniformly over EVERY center c,

    integral |f_delta^(j)(r-c)| mu_t^V(dv)
                          <=C delta^(beta-1-j).        (PSF5)

For example each annulus of radius `2^l delta<=1` contributes at most
`C delta^(beta-1-j)2^(l(beta-1-j))`; this is summable because beta<1.
The tail beyond one is bounded and is absorbed by the same right side.

The uniformity over c is important: PSF5 remains valid after replacing
c by `c-z` for any scalar z. The integral remainder formulas therefore
give, for every scalar z,

    E|f_delta(r-c+z)-f_delta(r-c)|
       <=C min(|z|delta^(beta-2),delta^(beta-1)),

    E|f_delta(r-c+z)+f_delta(r-c-z)-2f_delta(r-c)|
       <=C min(z^2 delta^(beta-3),delta^(beta-1)).        (PSF6)

These are expectations under the unchanged mu_t, not under a translated
physical law. Only the scalar test center is translated in PSF5.

## 3. Full natural generator in the actual L1 norm

The main estimate is

    BOX:
    integral |L_q^g f_(c,delta)(v)| mu_t(dX,dv)
                          <=C delta^(beta-1-sigma),     (PSF7)

uniformly in c, t in J, and `0<delta<=1`.

### 3.1 Small marks and the canonical ground correction

On `|w|<=1`, let `z=e.w` and `R_+-=g(v+-w)/g(v)`. The full paired
integrand is the sum of

    delta_z^2 f_delta(r-c),
    (R_+-1)[f_delta(r-c+z)-f_delta(r-c)],
    (R_--1)[f_delta(r-c-z)-f_delta(r-c)].                (PSF8)

The fixed radial ground has a bounded logarithmic gradient, hence
`|R_+-1|+|R_--1|<=C|w|` on this region, uniformly in v.
Keep the actual q at its actual sender, bound it by Lambda, and use
PSF6 with `|z|<=|w|`. The first term has expected absolute integral

    C integral_0^1 min(rho^2 delta^(beta-3),
                                      delta^(beta-1))rho^(-1-sigma)drho
                          <=C delta^(beta-1-sigma).     (PSF9)

The two ground corrections are bounded by

    C delta^(beta-2) integral_0^delta rho^(1-sigma)drho
       +C delta^(beta-1) integral_delta^1 rho^(-sigma)drho. (PSF10)

This is no larger than `C delta^(beta-1-sigma)` for every fixed
`0<sigma<2`. At sigma=1 the actual logarithm in the second term is
bounded by this larger power; no small-mark first moment is presumed.
Thus the complete small natural operator, including its compensated
ground drift, satisfies the required estimate.

### 3.2 Uniform scalar density of the complete large receiving row

There is a structural bound, pointwise for all v and v',

    1_(|v'-v|>1) g(v')/[g(v)|v'-v|^(D+sigma)]
       <=C[1_(|v'-v|>1)|v'-v|^(-D-sigma)
                                      +<v'>^(-D-sigma)]. (PSF11)

For `|v|<=2`, the second term alone suffices. For `|v|>2`, split at
`|v'-v|=|v|/2`. Inside that ball the ground ratio is uniformly bounded;
outside it the mark power cancels the reciprocal of g(v), leaving
a fixed multiple of <v'>^(-D-sigma). The ground normalization cancels.
This proves PSF11 for the entire large tail.

Both terms on the right have uniformly bounded one-dimensional scalar
projection densities and finite mass. For the translated truncated
stable tail this follows by integrating over the hyperplanes e.w=z:
the truncation removes the singularity at z=0, and for large z the
projection is `C|z|^(-1-sigma)`. The projected Student ground is bounded
and integrable as well. Consequently the complete large receiving
measure, for every incoming v, satisfies

    (e.v')_# Q_>1(t,X,v,dv') <= C du',
    Q_>1(t,X,v,R^D)<=C.                                (PSF12)

The first bound refers to its scalar density; it does not assert a
bounded density of the actual phase or velocity law.

Split the receiving integral at `|u'-c|=1`. Since

    integral_(-1)^1 |u|/(delta^2+u^2)du
                                          <=C[1+log(1/delta)],

PSF12 gives the uniform incoming-state estimate

    integral_>1 |f_(c,delta)(v+w)| Q(t,X,v,dw)
                                          <=C[1+log(1/delta)].

The departure term is bounded after expectation by
`C E|f_(c,delta)(V)|<=C delta^(beta-1)`. Since beta<1, that power
also absorbs `1+log(1/delta)`. This proves the large-mark part of
PSF7, with room to spare. Every full receiving tail is retained.

## 4. Positive Fourier velocity submeasures

Fix a nonzero spatial frequency `xi in R^m` (or a nonzero lattice
frequency on a spatial torus), put

    k=|xi|,       e=P^T xi/k,

and suppose the complete Fourier velocity measure has one scalar phase:

    integral exp(-i xi.PX) mu_t(dX,dv)
                          =exp[-i phi(t)] alpha_t(dv),
    alpha_t>=0,                                          (PSF13)

where phi is C1 on the physical interval under consideration. The
automatic upper domination is `alpha_t<=mu_t^V`; there is NO lower
comparison between these measures.

Repeat PFM's actual sine test with the scaled rational function
`f_(c0,delta)` and a fixed center c0. Its time-cutoff term vanishes
by PSF13, and transport combines with phase motion. On a common
full-measure set for rational c0, continuity of the fixed-delta Cb2
tests permits choosing `c0=c(t)=phi'(t)/k`. This gives exactly

    k integral h_(c(t),delta) dalpha_t
       =-integral sin[xi.PX-phi(t)]
                             L_q^g f_(c(t),delta) dmu_t. (PSF14)

No phase acceleration is differentiated. The argument uses the full
physical generator, with no Fourier cancellation assumed inside q.
For a Euclidean position space, compact spatial cutoffs can first be
removed at a fixed velocity cutoff; then the velocity cutoff is
removed using bounded `r f_(c0,delta)` and the full generator bound.
This order avoids adding a transverse velocity first-moment premise.

By PSF7 and positivity,

    k alpha_t(h_(c(t),delta))<=C delta^(beta-1-sigma).

Inside `|r-c(t)|<=delta`, the measure alpha has mass at most
`C_SB delta^beta`. Outside that interval `h_(c(t),delta)>=1/2`.
Therefore

    alpha_t(1)<=C delta^beta
                             +(C/k)delta^(beta-1-sigma). (PSF15)

For k>=1 choose `delta=k^(-1/(1+sigma))`. The two terms have the
same exponent, giving the pointwise positive-age conclusion

    BOX:
    |E exp(-i xi.PX_t)|=alpha_t(1)
                              <=C |xi|^(-beta/(1+sigma)). (PSF16)

The constant is independent of the carrier speed phi'/k and of all
coefficient derivatives. This is a one-frequency estimate; the
positivity hypothesis may be imposed at that frequency alone.

## 5. Comparison with the unscaled test

PFM's unscaled rational test alone gives
`k alpha(h_c)<=Cf`. Combining it with PSF2 and the lower bound
`h_c>=delta^2/2` outside the delta interval gives only

    alpha(1)<=C delta^beta+C/(k delta^2),

hence the power `beta/(beta+2)`. A scaled test estimated merely in
supremum norm would give `beta/(beta+1+sigma)`. The latter is always
weaker than PSF16. The weighted improvement comes from PSF5--10:
scalar small-ball information also pays the ACTUAL average generator
cost of the singular rational test. It is used on both sides of the
exact phase identity.

The unscaled bound can be stronger when sigma is close to two. Keeping
both valid estimates yields

    |E exp(-i xi.PX_t)|<=C |xi|^(-gamma_*),
    gamma_*=beta/min(1+sigma,2+beta).                    (PSF16b)

For completeness, take a rational test width a in (0,1] and a separate
excluded velocity radius rho in (0,1]. PSF7 and
`h_(c,a)>=rho^2/(a^2+rho^2)` outside that radius give

    alpha(1)<=C rho^beta
       +(C/k)[a^(beta-1-sigma)
                            +a^(beta+1-sigma)/rho^2].    (PSF16c)

If sigma<=1+beta, taking a comparable to rho recovers PSF16. If
sigma>=1+beta, taking a=1 recovers the unscaled power. Thus PSF16b
records the better of these rational-test regimes. No universal
optimality claim over other velocity tests is made.

PFM/VFM retain their stronger `k delta_t<=C` conclusion whenever
alpha dominates `delta_t mu^V`. PSF16 is useful when no such lower
comparison is available and the positive mode is concentrated on a
proper velocity submeasure.

## 6. Exact native initial law, ages, and original colors

The small-ball premise is available for the actual ordinary native
cohorts, at any fixed positive age from their ORIGINAL product birth.
Use NML's normalized original receiver and ground

    r_D(v)=c_D <v>^(-D-sigma),
    g(v)=epsilon_* r_D(v),
    a=int r_D(v)g(v)dv,
    eta(v)=r_D(v)g(v)/a.                                (PSF17)

Start the existing original even-row law at an arbitrary original
spatial/color/birth-record distribution, with independent velocity r_D.
The corresponding natural law starts at the SAME spatial/color/birth
record with independent receiver eta. On a horizon t after that birth,
the exact product-start likelihood is

    dP^g/dP | F_t
       =g(V_t)/a * exp[-int_birth^t (L_qg/g)(s,X_s,V_s)ds],
    |L_qg/g|<=C.                                        (PSF18)

The incoming ground factor has canceled against the changed receiver.
For a fixed maximum horizon H, `g/a` is uniformly bounded by a
structural constant, so the complete natural path law on that horizon
is dominated by `C exp(CH)` times the original one. This domination
is used only for NONNEGATIVE small-ball events, not for Fourier
cancellation.

The scalar projection e.V of the original full velocity has an actual
predictable even stable row after integration over orthogonal marks.
Both ellipticity endpoints acquire the same dimensional multiplier.
The scalar TPD theorem therefore gives a positive exponent
`beta_0=c_(1,sigma) lambda/Lambda<min(1,sigma)` uniformly in e.
After a fixed age buffer a_0>0, it yields PSF2 for any fixed
`0<beta<=beta_0`, with a structural constant depending on a_0,H.
PSF18 transfers that bound to the unchanged full natural law.

This applies separately to EACH normalized original color and EACH
original birth fiber whose age lies in `[a_0,H]`. Mixing those same
original birth records preserves PSF2 because its constant is uniform;
there is no inverse color-mass loss beyond normalizing the initial
color law itself. The original S, receiving eta, and all subsequent
full physical marks are unchanged. A future condition on an actual
velocity realization or a newly selected path event is not allowed.

For these native laws NML also supplies a uniform velocity moment of
some order p>1. Thus the spatial characteristic function is C1 on
compact positive-age strips: `X'=V`, stochastic continuity of V, and
uniform integrability give the continuous derivative
`-i xi.E[PV_t exp(-i xi.PX_t)]`. Consequently, wherever this marginal
characteristic function is nonzero, its scalar phase can be chosen
locally C1. If its complete velocity Fourier measure is positive
after scalar rotation, that rotation is exactly this marginal phase;
the C1 phase requirement in PSF13 adds no separate native smoothness
premise there. At a zero marginal coefficient, the bound is trivial.

The theorem concerns existing native laws or uniform estimates at the
constructed classical stages. It does not infer a new limiting
martingale law or a pointwise-in-time disintegration from an abstract
unaugmented forward limit.

## 7. Provenance and remaining limitation

Complete sources inspected for this calculation:

- PFM27 v1, `joint_current_positive_fourier_velocity_measure_kinetic_bound.md`,
  blob `9fcdd85a97f805e670c945fbc02c61395c7ac308`: exact positive-phase
  sine identity, fixed-center selection, and full-row bounded tests.
- VFM27 v1, `joint_current_vector_frequency_positive_measure_corollary.md`,
  blob `94f29e8c4967456e40bf5ef101cf19571ffa88c7`: vector frequency
  substitution inside the full-dimensional law.
- TPD26 v1, `../../2026-11-16-evening-continuation/notes/root_explicit_actual_terminal_power_and_near_constant_dimension.md`,
  blob `6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630`: direct full-row
  positive-age small-ball barrier and exact scalar projection.
- NML v2, `../../2026-11-13-continuation/notes/sharper_natural_path_moments_and_fixed_dimension_lift.md`,
  blob `4e3c82f3e99140dcb5623cce6f500514d923e758`: exact product-start
  ground likelihood, bounded potential, and uniform velocity moments.
- NFT27 v1, `audit_pressure_natural_fourier_time_average_and_sparse_codes.md`,
  blob `eba4f32ad60b65acebe548f480efabd357f5a9a5`: read to retain the
  distinction from its general complex-coefficient time-averaged bound.

NFT controls arbitrary complex coefficients after physical-time averaging.
PSF is pointwise in time with a stronger power under the substantial
positive Fourier velocity-measure premise. General coefficients have
velocity-dependent complex phases and signed real parts. The native
nearbit and receiving-fidelity estimates have not paid those defects.
No dense Fourier-block bound, common spatial occupation, or resolution
of the unrestricted Hölder target follows from PSF16.
