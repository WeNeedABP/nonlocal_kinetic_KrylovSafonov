# Native product sources retain posterior velocity spread at every age

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **PSP**, version 1.
Status: proved auxiliary extension; exact-hash independent audit requested.

PLP allows arbitrary initial phase laws but requires one full incoming
history window. The exact native product source supplies the missing
velocity spread when that window extends before a birth. This note
covers arbitrarily young source cohorts and the literal birth face,
while retaining the same source, immutable bit, and actual continuation.
No source-field trace or terminal-reaction estimate is inferred.

## 1. Likelihood and genuine product-source hypotheses

Use the original-even row q and its exact natural law Q=q g'/g from
FGP/GOP/PLP, including the canonical drift. The native ground is

    g(v)=<v>^(-d-sigma),       0<sigma<2.

The original even law itself is also allowed by taking g=1. Fix any
auxiliary scale 0<h<=1 and rho=h^(1/sigma). A bounded strictly positive
C^2 phase likelihood L satisfies the exact PLP scale bounds

    h rho |D_x L| + rho |D_v L|
      +(h rho)^2 |D_xx L| + h rho^2 |D_xv L|
      +rho^2 |D_vv L| <= A L.                            (PSP1)

The current physical time is t. Unlike PLP's arbitrary-initial-law
theorem, h need not be smaller than the age of every source cohort.

At a source time s<=t, let the actual initial marked measure be

    B_s(dx,dv,di)=m_(s,i)(dx) eta(v)dv,                  (PSP2)

where eta is a strictly positive C^1 probability density with

    |D_v eta|<=B eta.                                   (PSP3)

Only the uniform logarithmic derivative bound is used. In particular,
the exact native eta=r_0 g/a_* is admissible: both r_0 and g are fixed
Student factors with bounded logarithmic derivative. Neither eta nor
the spatial source m_(s,i) is replaced by a new law. The immutable bit
I remains part of the original source history.

Let P_(s,t)^g be the full actual natural continuation, and let M_t be
any finite positive mixture of the cohorts B_s P_(s,t)^g, including
continuous accumulation of the established first-product sources.
Then the L-weighted posterior of the actual velocity satisfies

    sup_(|e|=1,b) P_(M_t,L){|e.V-b|<epsilon rho}
                     <=C epsilon^eta_*,   0<epsilon<=1,

    eta_*=beta sigma/[sigma+beta(1+sigma)]>0,             (PSP4)

where beta is the same structural small-natural PTC exponent as in
GOP/PLP. The constant depends only on the structural tuple, A and B.
It is uniform in every source age t-s, including t-s=0, and in the
mass and spatial distribution of each source. Each immutable color
separately has the same bound when its likelihood mass is positive.

## 2. The initial product receiver has a relative slab estimate

Fix x, a free-flight age 0<=a<=h, and a unit direction e. The initial
velocity likelihood is the positive measure

    R_(x,a)(dU)=eta(U)L(x+aU,U)dU.                       (PSP5)

Along a line U=U_perp+r e, its logarithmic derivative has magnitude
at most

    B+C A/rho<=C_(A,B)/rho.                             (PSP6)

Here the derivative of L is a D_x L+D_v L, and a<=h. From any point
on the line, move a distance rho in either fixed direction. The
whole segment remains in the support and its density stays within
a structural factor of the original value. Consequently that value
is at most C/rho times the line's full integral. Integrating over a
slab of width 2epsilon rho and then over U_perp gives

    R_(x,a){|e.U-b|<epsilon rho}
                           <=C epsilon R_(x,a)(R^d).    (PSP7)

This is the PLP genuine-receiver line argument without an excluded
ball. Boundedness of L and integrability of eta justify all positive
integrals. Lines with infinite integral cause no issue for Tonelli;
the total integral is finite. The estimate is uniform in x and in
the slab center, so arbitrary positive spatial and color mixing is
permitted. At a=0, PSP7 already proves the literal birth-face claim.

## 3. A young no-large-event source cohort

Keep the EXACT GOP decomposition at |w|=rho. Its finite channel
J_rho has hazard at most C/h, and its small generator has the
canonical drift b_rho^g. Let S_(s,t) denote the small continuation
killed at that actual finite-channel hazard. On an interval of
length at most h its path weight lies in [exp(-C),1].

For a source cohort of age a=t-s=u h<=h, first use the unkilled
small law. Conditional on its initial receiver U, PLP11 gives

    e^(-Cu)L(x+aU,U)
       <=E_small[L(X_t,V_t)|X_s=x,V_s=U]
       <=e^(Cu)L(x+aU,U),

    E_small[L(X_t,V_t)1_(|V_t-U|>=Rrho)|X_s=x,V_s=U]
                     <=C u R^(-sigma)L(x+aU,U),          (PSP8)

for 0<R<=1. These are the actual weighted velocity-increment cutoff
estimates, with no velocity moment or terminal field inserted.

If V_t belongs to an epsilon-rho slab and |V_t-U|<Rrho, then U is
in the enlarged (epsilon+R)-rho slab. Integrating PSP8 against the
literal source density eta and using PSP7 therefore gives

    source-cohort posterior slab probability
                       <=C[epsilon+R+u R^(-sigma)].      (PSP9)

If the enlarged slab width exceeds rho, its trivial mass bound is
already covered by the same right side. The lower estimate in PSP8
pays the denominator with that cohort's own likelihood mass.
The bounded killed-small factor preserves PSP9, with a structural
constant. Thus this estimate holds for the genuine no-large-event
source cohort, including ages tending to zero.

## 4. All source ages and the complete actual continuation

Fix a splitting value u_* in (0,1]. For a no-large-event source
cohort of age a<=u_*h, choose R=u_*^(1/(1+sigma)) in PSP9. Its
posterior error is at most

    C[epsilon+u_*^(1/(1+sigma))].                        (PSP10)

If u_*h<=a<=h, apply PLP12 on only its FINAL interval of length
u_*h. The preceding killed-small history is merely a positive
starting measure, and the final killing factor remains bounded.
This gives

    C[epsilon^beta u_*^(-beta/sigma)+u_*].               (PSP11)

The full source cohort of any age a<=h has the exact last-event
decomposition

    B_s P_(s,t)^g
      =B_s S_(s,t)
          +int_s^t B_s P_(s,r)^g J_(rho,r) S_(r,t)dr.    (PSP12)

The first term is treated by PSP10--11. Every other term is a
genuine PLP4 large-event receiver followed by killed-small
continuation. PLP15 and its young/old split give the same two bounds
for those terms. All inequalities are relative to each positive
cohort's own likelihood mass, and hence add in PSP12.

For a source older than h, condition its full actual law at t-h
and apply PLP on the final h interval. The product structure is
not needed for this old-source case. Taking

    u_*=epsilon^[beta sigma(1+sigma)/
                                   (sigma+beta(1+sigma))]

balances PSP10--11 and proves PSP4 for every age. Positive mixing
over s, the original spatial source, and I then proves the asserted
accumulated-population result. No last-event time is treated as a
stopping time, and no future survival selection is added.

## 5. Original endpoint ground and the exact IRA posterior

For an original source m_(s,i)(dx)r_0(v)dv, its natural initial
velocity is exactly eta=r_0 g/a_*. The original endpoint-ground
measure g(V_t)B_s P_(s,t)^q differs from that natural continuation
only by its fixed source normalization and the bounded positive
Feynman--Kac factor of FGP22. On the established bounded horizon,
the relative posterior bound therefore survives uniformly in s.
Existing nonnegative native errors retain their original linear
power under that bounded factor.

Apply PSP4 to the exact IRA likelihood PLP19--21, with h=tau and
rho=tau^(1/sigma). It follows that PLP22 holds for the ENTIRE native
first-product population, without imposing PLP23's old-source
buffer. This includes the literal original source face. The
reference kernel, terminal weight, observation floor, output-only
weight, and normalization are exactly those already present in IRA.

The stronger single-reference-age scales of PLP24 can likewise be
used for every product-source age. Thus for each b>=A_0 tau, put

    ell_b=tau min(b^(1/sigma),1),
    h_b=ell_b^(sigma/(sigma+1)),
    rho_b=ell_b^(1/(sigma+1)).                            (PSP13)

For tau<=1 one has h_b<=1. PLP's verified relative likelihood
bounds hold at these scales. If the physical cohort is younger
than h_b, Sections 2--4 supply its replacement for the missing
history. Consequently, after hiding the SAME latent reference age,

    P_N{|e.V-c|<r | F=f}
       <=C E_N[min(1,(r/rho_B)^eta_*) | F=f]             (PSP14)

for every genuine product-source age, including zero. All reference
ages, their actual posterior weights, and the independent Gaussian
floor are retained. The finite weighted IRA measure makes the
sigma-finite reference-age disintegration legitimate, as in PLP.

## 6. What this extension supplies and does not supply

The pointwise pair-energy, bounded-dispersion, and conditional
covariance consequences of PLP now apply uniformly to arbitrarily
young native product cohorts and to the literal birth law. They
can be integrated against any nonnegative output weight. Finite
covariance still needs its separate moment hypothesis.

This is an uncolored distributional statement, also valid with
each immutable color retained. It does not identify a Bellman or
harmonic field evaluated at a spatial or reference-velocity
receiver with the original actual field value. It gives no new
smallness bound for the signed terminal-ground reaction. In
particular the conclusion concerns actual V, and it does not
automatically give spread of IRA's reference W or of X.

## Exact source bindings and provenance

- PLP v1, `e1fd82f6d88049969eaee1acc275396d9693b65e`:
  the general likelihood derivative class, all small-law cutoff
  estimates, genuine-event cohorts, and the exact IRA likelihood.
- GOP v1, `d2ac04479c87eab3bee2e7810f39a3f1053903a0`, with audit
  `4ea78159f0fcea95e146eb6098d60ad901c3cb4a`:
  the exact rho-scale channel, its C/h hazard, and truncated PTC.
- FGP v1, `3902f9d13064fc96e82a8d493ba1ed3606bb388b`, with audit
  `6fc44cb08da87a014bfa76db65feee64e286b217`:
  native ground transformation and full-channel chronology.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`, and NGB v2,
  `2c07b3240b5265ba83bfe59e03f373e114d57ef8`:
  the actual original first-product source and its exact eta transform.

The initial-product extension was proposed and derived by this author.
Covariance_gate requested a separate note so that PLP's audit binding
would remain unchanged. Its proof uses the existing actual receiver
method, replacing only the young no-event cohort's initial receiver
by the source that was already present.
