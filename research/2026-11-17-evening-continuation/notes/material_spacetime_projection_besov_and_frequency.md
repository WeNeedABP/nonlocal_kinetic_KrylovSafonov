# Uniform spacetime projections of actual kinetic occupations

Date: 2026-11-17 UTC. Author: `/root/material_time`.
Identifier: **SPV28**, version 1.
Status: proposed complete auxiliary theorem; independent audit requested.
The unrestricted target and native same-clock Borel communication remain open.

This develops the suggested time-frequency extension of PAV27 in real
space. PTC supplies a uniform-center, all-age velocity slab estimate,
so a compact velocity localization gives a Besov density for EVERY
normalized scalar spacetime projection, with no initial moment premise.
It gives uniform decay of the joint spacetime Fourier transform. The
underlying spacetime measure itself need not thereby have a density.

## 1. Actual law, original colors, and an all-age slab bound

Let (X_t,V_t), 0<=t<=H, be an existing kinetic semimartingale with X'=V,
zero symmetric-truncation velocity drift, no continuous velocity
martingale part, and predictable increment-even row

    lambda<=q_t(w)=q_t(-w)<=Lambda,
    nu(dw)=|w|^(-d-sigma)dw,     0<sigma<2.                (SPV1)

The row may depend on retained history. Let tau<=H be a stopping time,
including its true stopping endpoint and actual velocity overshoot.
Let I be an immutable initial bit with pi_i=P(I=i). Fix nonnegative
eta in C^1([0,H]). No initial position or velocity moment is assumed.

The PTC theorem at blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`
provides a structural beta_0 in (0,sigma). Fix 0<beta<=beta_0. Its
velocity case, applied after conditioning only on I=i, gives

    P(I=i, |e.V_t-c|<=r)
       <=pi_i min(1,C (r/t^(1/sigma))^beta)              (SPV2)

for every deterministic t>0, unit e, real c, and r>0. Conditioning on
the initial bit preserves the actual row bounds and has no rarity loss.
Integrating t^(-beta/sigma), which is integrable at zero, gives

    E int_0^tau 1_(I=i)1_(|e.V_t-c|<=r)dt
       <=C_H pi_i r^beta,       0<r<=1,                 (SPV3)

uniformly in every real c. Multiplication by eta costs ||eta||_infinity.
No terminal velocity moment or derivative of c is involved: c is fixed
within each test, and SPV2 is uniform over its value.

For a law specified only up to tau, SPV3 still follows by an explicit
auxiliary continuation for this upper bound. On a product probability
space attach an independent isotropic stable process after tau, retaining
the entire original stopped path and its true endpoint. Its predictable
row is q_t before and at tau and a fixed admissible even row after tau.
This continued process satisfies PTC, and the original pre-tau event is
a subevent of the corresponding unconditional terminal event. No
continued path is used as a receiving endpoint in any later identity;
all identities below are stopped at the original tau.

## 2. Every scalar spacetime direction after velocity localization

Fix a smooth cutoff kappa with 0<=kappa<=1, kappa=1 on B_1 and support
in B_2. For R>=1 put kappa_R(v)=kappa(v/R). Define the finite genuine
spacetime occupation

    mu_(i,R)(dt,dx)
       =eta(t) E[1_(t<tau)1_(I=i)kappa_R(V_t)delta_(X_t)(dx)]dt.

For a unit direction q=(a,b) in R times R^d, define its scalar
pushforward m_(i,R,q) under (t,x)->a t+b.x. Set

    N=1+sigma,       alpha=beta/(N+beta).                (SPV4)

There is a constant C, depending only on the structural parameters,
H, kappa, ||eta||_infinity and ||eta'||_1, such that

    ||T_h m_(i,R,q)-m_(i,R,q)||_TV
       <=C pi_i min(1,(R|h|)^alpha)                     (SPV5)

for every q, R>=1, and h. Thus m_(i,R,q) has an L1 density rho_(i,R,q),
and SPV5 is its L1 translation estimate. Here TV means the total mass
norm of a signed measure, without a probability factor of one half.

### Directions with a nontrivial spatial component

Suppose |b|>=1/(8R), set e=b/|b| and c=-a/|b|, and put
S_t=a t+b.X_t. Choose the PAV smooth cutoff chi, zero on [-1,1] and
one outside (-2,2). For 0<delta<=1/2 use

    f_delta(v)=kappa_R(v) chi((e.v-c)/delta)/(e.v-c).

It is extended smoothly by zero at the apparent pole. Uniformly in
c and R>=1,

    ||D_v^j f_delta||_infinity<=C delta^(-1-j), j=0,1,2,
    ||L_(q_t) f_delta||_infinity<=C delta^(-1-sigma).    (SPV6)

The last bound pairs w and -w and splits their FULL stable integral
at |w|=delta. The cutoff derivatives are uniformly bounded because
R>=1. No coefficient derivative or first moment of large marks occurs.

Since S'=|b|(e.V-c), the stopped product formula applied to
eta(t) phi(S_t) f_delta(V_t), with the original initial bit, identifies
the distributional derivative of the off-resonant positive measure
m_delta obtained by inserting chi((e.V-c)/delta). It gives

    |D m_delta|(R)<=C pi_i |b|^(-1) delta^(-N).         (SPV7)

The exact right side consists of the true terminal face, the initial
face, the eta' integral, and the full L_q f_delta integral, divided
by |b|. Each is a finite signed measure acting on phi. The test's jump
martingale is true after localization: its bounded jump increments have
uniformly finite small-jump quadratic integral and finite large-jump
intensity. Its transport product is bounded by |b| ||phi'||_infinity.
Consequently no spatial or velocity density is needed to remove this
localization, and no overshoot is clipped.

A finite measure with finite distributional derivative on R is a BV
density, by convolution and local BV compactness. Also SPV3 gives

    ||m_(i,R,q)-m_delta||_TV<=C pi_i delta^beta.        (SPV8)

The BV translation inequality now yields

    ||T_h m_(i,R,q)-m_(i,R,q)||_TV
      <=C pi_i [delta^beta+(|h|/|b|)delta^(-N)].       (SPV9)

Optimize at delta=(|h|/|b|)^(1/(N+beta)) when that is small, and use
the mass bound otherwise. This gives
`C pi_i min(1,(|h|/|b|)^alpha)`, and hence SPV5 in this region.

### Directions close to the time axis

Suppose |b|<1/(8R). Since a^2+|b|^2=1 and R>=1,
`|a+b.v|>=1/2` on |v|<=3R. Thus

    f(v)=kappa_R(v)/(a+b.v)

is smooth by zero extension outside that region, with
`||D_v^j f||_infinity<=C R^(-j)` for j=0,1,2. Its full generator is
bounded by C R^(-sigma). The same stopped product identity now has
transport factor `(a+b.v)f=kappa_R`, with no discarded slab and no
division by |b|. Therefore m_(i,R,q) itself is a BV density with
variation at most C pi_i. Its translation bound C pi_i min(1,|h|)
implies SPV5. This includes the pure-time directions b=0.

### Absolute continuity and Lp

Convolving SPV5 against a probability approximate identity gives
convergence of the smoothed measures in total variation, so the
unmollified scalar measure is absolutely continuous. For each fixed R
and every 1<=p<1/(1-alpha), PAV's elementary dyadic mollifier argument
then gives a uniform Lp density bound, with constants depending on R
and p and scaling linearly in pi_i. No endpoint Lp claim is made.

## 3. Small intervals, negative moments, and joint Fourier decay

An integrable BV density on R has essential supremum bounded by its
variation. Applying this to m_delta in SPV7, and adding SPV8, gives
the same optimized interval estimate. Together with the time-axis
case, uniformly for every center z and radius r>0,

    m_(i,R,q)([z-r,z+r])
       <=C pi_i min(1,(Rr)^alpha).                    (SPV10)

Hence for every 0<gamma<alpha,

    sup_z int min(1,|u-z|)^(-gamma) dm_(i,R,q)(u)
       <=C_gamma pi_i R^gamma.                        (SPV11)

This follows by splitting the layer-cake integral at r=1/R; the
remaining constants depend on alpha-gamma and the original mass bound.

For a scalar Fourier frequency k, choose a translation h=pi/k, so
`|exp(ikh)-1|=2`. SPV5 then bounds the scalar Fourier transform.
Equivalently, for every spacetime frequency zeta=(omega,xi),

    |hat mu_(i,R)(omega,xi)|
       <=C pi_i min(1,(R/|zeta|)^alpha).              (SPV12)

This is a decay estimate for the JOINT spacetime Fourier transform,
not merely its slice omega=0. The stronger off-resonant estimate
`C pi_i/|omega|` follows in the cone |omega|>=8R|xi| by the same
untruncated denominator test. PAV's time derivative debit has not been
dropped: the fixed eta' occurs in every constant. Instead, the tested
scalar coordinate already contains the temporal oscillation.

## 4. Unlocalized variants and precise moment payment

For the unlocalized occupation mu_i obtained by replacing kappa_R by 1,
every fixed direction with b!=0 has the same argument with
`f_delta=chi((e.v-c)/delta)/(e.v-c)`. It yields

    ||T_h m_(i,q)-m_(i,q)||_TV
       <=C pi_i min(1,(|h|/|b|)^alpha).              (SPV13)

Its constants are independent of the slope c=-a/|b|, with no initial
moment. In Fourier language this gives

    |hat mu_i(omega,xi)|<=C pi_i min(1,|xi|^(-alpha))
                                                        (SPV14)

uniformly in omega whenever xi!=0. The pure-time projection is the
bounded density eta(t)P(I=i,t<tau); it is BV because the survival
function is monotone. No uniform power in every normalized direction
follows without a tail premise: arbitrarily large deterministic
initial velocities can make nearly temporal projections almost flat.

Suppose, in addition, that for some q0>0 the actual weighted occupation
moment obeys

    E int_0^tau eta(t)1_(I=i)|V_t|^q0 dt<=pi_i M_q0.   (SPV15)

This is an explicit assumption on the unchanged law, not a consequence
of SPV1 without an initial moment. Positivity and kappa_R=1 on B_R give
`||mu_i-mu_(i,R)||_TV<=pi_i M_q0 R^(-q0)`. By SPV5,

    ||T_h m_(i,q)-m_(i,q)||_TV
       <=C pi_i [M_q0 R^(-q0)+(R|h|)^alpha].          (SPV16)

Choosing R=|h|^(-alpha/(q0+alpha)) for small h gives a uniform
all-direction Besov exponent

    alpha_full=alpha q0/(alpha+q0)>0.                 (SPV17)

Constants retain the displayed moment M_q0. The corresponding
all-direction interval, negative-moment and joint Fourier statements
follow by the same decomposition. The exponent is not asserted sharp.

## 5. What this does not resolve

1. SPV5 controls every scalar projection, not translations of the
   full spacetime measure in total variation. Smooth scalar projections
   and positive Fourier decay do not imply a joint density in dimension
   d+1. No conditional velocity spread given (t,x), native normal trace,
   or arbitrary bounded Borel test continuity follows from this theorem.

2. The time weight is fixed C^1. A time-varying center c(t) in the
   reciprocal test creates the material derivative of that test, which
   SPV3 does not control. A general complete decoder H(t,x) is not a
   single ridge function of a t+b.x. A bounded decomposition into such
   functions with a controlled total norm is an additional premise.

3. Two INDEPENDENT spacetime occupations may be paired and SPV10 applied
   conditionally on the other spacetime point; this pays projection
   small balls of their full spacetime difference. For two copies at
   the SAME physical time, that difference has time coordinate zero.
   Its pure-time projection is an atom. Thus no all-direction covariance
   face estimate for a same-clock pair is supplied by SPV10--12.

4. A bounded positive change of law may transfer SPV10--11 or the
   density Lp consequence by domination. It does not transfer the TV
   translation estimate SPV5, Besov regularity, or strong L1 compactness
   without another argument. The same correction was required in PPC28.

5. The full original even row remains essential in PTC and SPV6. This
   statement is not automatically about the actual ground-transformed
   natural generator or an arbitrarily conditioned surviving law.
   Ordinary true stopping is handled as a submeasure and by the retained
   stopped product formula, never by conditioning the row on survival.

## Provenance and next actual obligation

PAV27 source: `research/2026-11-17-morning-continuation/notes/root_one_projection_time_average_besov_density.md`.
Its BV decomposition and dyadic Lp proof are reused. PTC's complete
source is `research/2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.
AFH, blob `f24368bf15fd78968162cf35c53affddc9630f0d`, instead controls
L2 in physical observation time per spatial frequency with arbitrary
L2 time weights. ORT27 controls an entire bounded fast-temporal cone
without a frequency-count loss. Neither stronger time-weight freedom
nor a complete bounded spectral decomposition is claimed here.

The specific next question is whether a genuine material-time or
normal-trace estimate can combine these exact all-direction projections
with the native zero-deficit color graph. Merely replacing a projected
measure by its joint Fourier transform does not establish that bridge.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
