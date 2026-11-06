# Independent audit of the dynamic quantile log-phase flux

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas/audit_cantor`.

## 1. Frozen sources, revisions, and provenance

The original complete candidate `quantile_log_phase_flux_20261025c.md` was
read at SHA-256
`10073cdc5593c71bbe9a6e51ada00b36a372ebb651353e49307fc570df75b3d3`.
The reviewer independently reconstructed the argument and sent the author
two scope clarifications: expose the inverse-moment sample-dimension
condition in the proposition, and require throughout-interval control in
the conditional integrated compact-domain observation.

The author made those changes, and the revised candidate was read completely.
This audit's final verdict applies to the revised frozen identity:

```text
bytes: 12678
SHA-256: 8652d26f74d1b3f88a1b2ee35862b22194e883ee81a4bac49ffa28329dfcbe69
Git blob SHA-1: 8e81a849ebfce4a6b5c1e96053e36b955b1e452c
```

The locally computed Git blob matches the identifier supplied by the author.
The author's confidence/status language was not correctness evidence. The
two requested qualifications are now explicit, and the formulas and
instantaneous construction are unchanged.

The following complete dependency texts were read:

```text
phase_area_measure_state_20261025c.md (PMS)
SHA-256: 28bf0c121330cf63a847e8d807144ac3900aa72c2782327776fcaab334dca22f
Git blob SHA-1: b69b152f75533bd63c6c1373a9ecca55f3329206

phase_area_supermartingale_20261025c.md (PSM)
SHA-256: b69c5b5a178094b77d98f7cabd11da06e8b9a1c1de86fdfe234c0e2ec655bb78
Git blob SHA-1: 1bf4b3e110c9c44a5d50c37ec4971c46b7db6634

global_phase_area_barrier_20261025b.md (GPA)
SHA-256: 8426260996b47946496c6f59ddef1b44bee1867514f90d411f6a0bfd7f864cd9
Git blob SHA-1: 1aaa2706ac10b9120878b42fcd16ebc6d07c99fb

fractional_rank_supermartingale_20261025b.md (FRS)
SHA-256: f860ff7bef8cdf96de4bcbd5c107206e5c9a97459c7aef3ea19555d566eb2a80
Git blob SHA-1: 4ea84e2b4571091243a96f57be09ade400ccac24
```

FRS was reread in full after detecting a local hash change during review.
The construction uses its displayed rate functionals; the all-dimension
MFS theorem and underlying actual LTA construction are not recertified
here. PMS's own-state and integer-exponent conditions remain prerequisites
for the asserted averaged generator sign.

No agents were spawned. The reviewer wrote only this audit, and made no
candidate, dependency, or checkpoint edits. Source revisions above were
made by the author after the review messages.

## 2. Verdict and exact scope

**Verdict: NO GAP FOUND in the revised smooth finite-partition identities
and the instantaneous comparison obstruction.**

For a fixed positive phase-area regularizer `h`, fixed integer `beta>=2`,
and the prescribed structural phase population `N`, the construction gives
smooth compactly supported initial densities with one common bounded
spatial marginal. For arbitrarily large even `K`, their quantile partition
has total positive internal face flux at least `cK`, whereas its weighted
frozen-generator contribution stays bounded. Every fixed global iid
population has uniformly bounded FRS crossing rate; its inverse-spread
rate is uniformly bounded when its fixed size `M` satisfies
`M-1>alpha+sigma`, in addition to any structural FRS population condition.

This disproves an instantaneous inequality controlling this face flux by
only those fixed-population global rate quantities with constants independent
of `K`. It does not disprove a signed time-integrated inequality, a bound
restricted to positive-age states reached from a common initial law, a
regularization-uniform temporal estimate, or a correctly charged comparison
with spatially selected populations. No target-theorem conclusion follows.

## 3. Moving quantiles and the exact normalized face score

Integrate the conservative forward equation in velocity. With the stated
integrability, the velocity generator has zero mass contribution and
`m_t+j_x=0`. The cumulative mass to the left of a quantile boundary is
constant, so its derivative is

```text
-j(t,b)+b'(t)m(t,b)=0,
```

using the assumed vanishing far-left flux. Positivity of `m` at the boundary
therefore gives `b'=u=j/m`.

For a smooth phase test `phi` and a cell `I=(b_-,b_+)` of constant mass
`p`, integration by parts gives

```text
d/dt integral phi dnu
 = integral (v partial_x+L)phi dnu
   +(1/p) integral (b_+'-v)phi(b_+,v)rho(b_+,v)dv
   -(1/p) integral (b_-'-v)phi(b_-,v)rho(b_-,v)dv.
```

Differentiating the `N` independent factors and using the symmetry of `F_h`
produces exactly the `N/p` boundary terms in QLP1. The interior terms are
`A_j` with the independent coordinate generator, not the simultaneous-tail
generator. Multiplying by `p_j/E_j` differentiates `p_j log E_j`; no
normalization derivative remains because `p_j` is constant.

At a common face, the right boundary of the left cell and the left boundary
of the right cell have opposite orientations. Their sum is exactly

```text
R_b=N integral (u_b-v)rho_b(v)[H_L/E_L-H_R/E_R]dv.
```

For a finite boundary measure of mass `m_b`, direct expansion gives

```text
integral (u_b-v)q(v)rho_b(v)dv
 =-m_b Cov_(rho_b/m_b)(v,q(v))
 =-(1/(2m_b)) double integral
       (v-w)(q(v)-q(w))rho_b(v)rho_b(w)dv dw.
```

This proves both QLP1.4 and QLP1.6 with their exact signs and factors.
The score has to be normalized separately by each posterior energy; a
common unconditioned score would not reproduce the derivative.

The averaged sign `A_j<=0` is correctly scoped. For a fixed posterior
`nu_j`, differentiating the PMS marginal-semigroup contraction at its
initial time gives the average of the independent generator on `F_h`,
where that derivative exists. The semigroup acts on a fixed initial
posterior here; moving-cell differentiation is accounted for separately by
the face terms. The conclusion is not a pointwise independent-configuration
generator sign. The instantaneous counterexample below needs only a uniform
absolute bound on `A_j`, so its comparison obstruction does not depend on
strengthening that averaged sign.

## 4. Static label entropy does not differentiate to a flux sign

For `mu=sum p_j nu_j`, positivity of `F_h` gives
`sum p_j^N E_j<=E`. Thus `a_j=p_j^N E_j/E` is a subprobability vector.
Taking logarithms and summing yields exactly

```text
sum p_j log E_j
 =log E+(N-1)H(p)-sum p_j log(p_j/a_j).
```

The last term is nonnegative: the log-sum inequality gives a lower bound
`-log(sum a_j)>=0`, or one can adjoin the missing-mass atom. For a binary
equal-mass split this implies QLP2.1, and iterated dyadic splits give
the stated `(N-1)log K` selection cost.

The label weights, and therefore this Shannon-entropy upper charge, are
constant in time. The relative-entropy term in the exact identity is not
constant. Differentiating an inequality with fixed additive slack cannot
supply a sign for the difference of energy derivatives. QLP correctly
retains the face flux instead.

## 5. The two score slopes and their covariance margins

With `N-1` copies at a phase point `z_0` and one receiving point `z`,
centering the configuration gives

```text
S=((N-1)/N)(z-z_0)(z-z_0)^T.
```

The rank-one determinant lemma and `E=det(C_h)^(-beta/2)` therefore
give the exact normalized score in QLP3.2. When the spatial offset
vanishes, its velocity profile is
`g(y)=(1+gamma y^2)^(-beta/2)`.

Direct differentiation gives

```text
g'(y)=-beta gamma y(1+gamma y^2)^(-beta/2-1),
g''(y)=beta gamma[(beta+1)gamma y^2-1]
                         (1+gamma y^2)^(-beta/2-2).
```

For `Q(v)=g(v-a)-g(v+a)`, this proves the stated strictly positive
`Q'(0)`. If `v>a+[(beta+1)gamma]^(-1/2)`, both arguments lie in the
strictly convex positive tail of `g`; its increasing derivative then
gives `g'(v-a)<g'(v+a)`, hence `Q'(v)<0`.

GPA's exact inverse entry is
`(C_h^(-1))_(vv)=2(a_0+1)/(kappa h^(a_0))`, with `a_0=2/sigma`.
Thus a fixed sufficiently small `h` makes the slope threshold small
enough to choose `a` and `v_*` in one fixed interior velocity interval.

Choose smooth probability bumps around the two selected points with
supports contained in regions of strictly negative derivative for `-Q`
and `Q`, respectively. If a score has derivative at most `-d<0` on
such a support, the pair covariance identity gives

```text
Cov(v,score(v))<=-d Var(v)<0.
```

The two fixed bumps have positive variance, so a common margin `c_0>0`
exists. A sufficiently small `C1` error in a score changes its covariance
by at most its derivative-error bound times the fixed variance. Hence
the margins persist uniformly after the approximations used below.

## 6. Smooth data realizing positive flux at every internal face

Choose one smooth compact spatial probability density with a positive
constant value `m_0` on `[0,1]`. This is possible with `m_0<1` and
smooth tails outside the plateau. Every one of its `K` equal-width
plateau subintervals has the same mass `m_0/K`.

Choose the two fixed narrow bulk velocity bumps near `+a` and `-a`.
At each face prescribe the fixed trace bump `w_*` for the ordering
`(+a,-a)` and `w_0` for `(-a,+a)`. Smooth disjoint face windows of
width a fixed small fraction of `1/K` interpolate those traces to
the neighboring bulk laws. The interpolation weights can be nonnegative
and sum to one at each spatial point. Thus the spatial marginal stays
exactly `m`, and every posterior belongs to a fixed finite convex mixture
of smooth compact velocity laws. At the two outer parent faces, one may
interpolate to a fixed exterior law using analogous windows; this keeps
the full density smooth while adding only two outer face terms.

The approximation here is weak/coupling control, not total-variation
convergence of a smooth density to an atom. More explicitly, for a cell
of width `1/K`, the expectations of a bounded uniformly continuous test
and its receiving-velocity derivative differ from their atomic values
by at most a common modulus of the bulk bump width and `1/K`, plus a
constant times the boundary-layer mass fraction. The same holds for
the finite `N` and `N-1` product expectations. Since all configurations
lie in one fixed compact region and `h>0`, there is a uniform positive
lower bound on every `E_j`. Division by `E_j` preserves this control.

Therefore choose the velocity bump width and boundary-layer fraction
small enough once, and then take `K` sufficiently large. Uniformly over
all faces, the score difference is close in `C1` to `Q` or `-Q`, with
error below half the fixed covariance margin. Neither of the two small
parameters has to decrease with `K` thereafter.

At an internal face, `rho_b=m_0 w_boundary` and its quantile velocity is
the mean of that trace. Thus

```text
R_b=-N m_0 Cov_(w_boundary)(v,q_L-q_R)
    >=N m_0 c_0/2.
```

There are `K-1` such faces. For large even `K`, their sum is at least
a fixed positive constant times `K`. All supports and smooth component
velocity laws remain fixed; only the spatial transition frequency grows.

The independent generator average is bounded separately. On the fixed
starting compact region the transport of `F_h` is bounded. The regularized
test is globally bounded and has globally bounded velocity Hessians,
so a stable upper bound gives

```text
|L_i F_h|<=C Lambda[||D_(v_i)^2 F_h||_infinity
                              +||F_h||_infinity]
```

after splitting increments at one, with constants depending on the stable
order. This bound does not contain derivatives of `rho_K`. Together with
the uniform lower bound on `E_j` and `sum p_j=m_0`, it yields the second
estimate in QLP3.1. Outer parent faces are uniformly bounded because their
trace laws and normalized scores are bounded and there are only two of them.

Each initial density is smooth and compactly supported, so its instantaneous
forward derivative under a constant stable kinetic generator is well-defined.
No uniform bound on its growing spatial derivatives is asserted. Initial
time is sufficient for the claimed instantaneous functional obstruction;
no common positive smoothing age is being inferred.

## 7. Fixed global FRS rate bounds are genuinely independent of K

Fix a population size `M`, independently of `K`, and take iid phase samples
from `rho_K`. Write `R^2=sum_i|V_i-Vbar|^2`. The elementary inequality
`|V_i-V_j|^2<=2R^2` gives

```text
|V_i-V_j|^2/R^(alpha+1)<=2R^(1-alpha).
```

The exponent is positive because `0<alpha<1`; the right side is uniformly
bounded on the fixed compact velocity support and tends to zero when
`R` tends to zero. After this bound, the possible dependence between a
particle's position and velocity disappears from the estimate. Independence
between the sampled particles and their common spatial marginal imply

```text
E eta_delta(X_i-X_j)
 =double integral eta_delta(x-y)m(x)m(y)dxdy
 <=||m||_infinity,
```

for every nonnegative normalized mollifier. Summing the fixed number of
pairs proves the crossing-rate bound uniformly in both `K` and `delta`.

The global velocity marginal is a convex mixture of a fixed finite list
of smooth compactly supported densities. Its support is fixed, and its
density is bounded above by a constant independent of the mixture weights
and hence of `K`. The `M`-fold product density is therefore uniformly
bounded on a fixed cube.

Pass orthogonally to the normalized mean coordinate and the centered
subspace of dimension `M-1`. The mean coordinate ranges over a fixed
bounded interval and `R` is the radial coordinate in that centered
subspace. The integral near zero is bounded by a constant times

```text
integral_0^1 r^(M-2-alpha-sigma) dr.
```

It is finite exactly when `M-1>alpha+sigma`. This proves the claimed
uniform inverse-spread bound, with constants depending on the chosen
fixed `M` and component laws. A sufficiently large `M` can be chosen once
to satisfy both this condition and the structural FRS condition.

These are direct estimates of the instantaneous global functionals.
They do not misuse FRS's positive-age theorem at time zero or assert
uniformity as `M` itself grows with `K`. Combined with the `cK` face
flux, they prove the intended obstruction to a fixed-population comparison.

## 8. Time integration, coupling scope, and resolved qualifications

The revised QLP4 now correctly makes its separate integrated observation
conditional on throughout-interval control. Concretely, if

```text
0<c_h<=E_j(t)<=C_h,
|A_j(t)/E_j(t)|<=D_h,
```

uniformly in the cells and throughout the interval, then the bounded
total partition mass gives bounded logarithmic endpoints and bounded
integrated weighted generator term. QLP1.5 consequently bounds the signed
time integral of the sum of face fluxes independently of `K`. This is
not a bound on the time integral of their absolute values. The constants
can depend badly on `h`.

Uniform compact phase support and bounded-test generator estimates over
the whole interval are one sufficient route to those bounds. Compact
initial support alone is not such a route for the constant full stable
equation, which immediately produces velocity tails. The revision says
this explicitly. Conversely, a large initial derivative can persist only
for a shrinking time, so the initial `cK` value does not show a large
signed integral at a fixed positive age. No temporal obstruction follows
from the construction.

Finally, the phase-area averaged contraction is transferred from the
simultaneous-tail coupling, whereas the global FRS process has single-block
jumps. QLP uses only their appropriate marginal/function-level consequences
in this comparison. Its final warning against placing both pathwise
inequalities on one common joint dynamics is necessary and correct.

The two review clarifications are resolved in the revised source:
the inverse-rate dimension condition is stated in the proposition, and
the compact integrated observation requires whole-interval control. No
remaining corrective mathematical issue was found. The exact quantile
identity, static entropy accounting, smooth positive-face construction,
and global fixed-population bounds are valid in the scopes above.
