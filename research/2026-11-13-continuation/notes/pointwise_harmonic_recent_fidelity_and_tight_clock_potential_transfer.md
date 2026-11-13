# Pointwise harmonic recent fidelity pays signed potentials against tight clocks

Date: 2026-11-13 UTC. Author: /root.
Abbreviation: **HPT**, version 1.
Status: new auxiliary estimate and abstract comparison extension;
independent audit requested. The common-velocity flux remains unresolved.

HSF correctly warns that an L1-small scalar potential cannot automatically
be multiplied by an arbitrary rough horizon clock. NLA's actual harmonic
calibration supplies an additional POINTWISE estimate at the polynomial
source age. This note uses that estimate to remove this bookkeeping
restriction for the stated scalar GAC clocks. It does not estimate the
unpaid flux itself.

## 1. Same actual law and exact counted terminal input

Fix one original classical stage, NLA v2's natural law, its genuine
constant-rate a product reset, its first-source birth S, and the same
immutable bit I. Choose elapsed ages 0<=c<=A with S+A before reward.
The one future reward Y belongs to [0,1], and the same harmonic field is

    U(S+c,Z_(S+c))=E[Y | F_(S+c)].

The filtration includes S and I. The full final count N_H includes every
later genuine reset. Let

    D=E[(1+N_H/a)|Y-I|].

The native estimate is D<=C alpha+e_j, with e_j removed at fixed alpha.
One may work with the normalized genuine source cohort, or multiply all
identities by its fixed finite mass. No birth fiber is divided by its
possibly small individual mass.

Use the seeded actual recent weight

    L_h(c)=exp(-c/h)
       +(a h)^(-1) sum_(S<R_k<=S+c) exp[-(S+c-R_k)/h],
                         0<h<=1.                         (HPT1)

Its representation of the recent phase family and its full descendants
are exactly NLA21/BSC. The original birth S remains observed; the later
reset timestamp is not added to the observation.

## 2. A pointwise bound which complements the integrated bound

For each deterministic elapsed c, S+c is a stopping time and L_h(c) is
measurable in its filtration. Binary affinity and optional conditioning
give the exact equality

    epsilon_h(c)
      :=E[L_h(c)|U(S+c,Z_(S+c))-I|]
       =E[L_h(c)|Y-I|].                                  (HPT2)

Pathwise,

    L_h(c)<=1+N_H/(a h)<=h^(-1)(1+N_H/a).

Consequently

    sup_(0<=c<=A) epsilon_h(c)<=D/h.                       (HPT3)

This estimate is uniform in c but loses 1/h. It is distinct from, and
used together with, NLA's sharper integrated estimate

    integral_0^A epsilon_h(c)dc<=C D.                      (HPT4)

The latter integrates the exponential age kernel before bounding the
final count. Neither estimate asserts an h-uniform instantaneous bracket.

At c=0, L_h=1 and ordinary harmonic calibration gives epsilon_h(0)<=D.
All bounds concern the AGGREGATE original-birth measure. They are not a
uniform assertion after conditioning on an arbitrary birth fiber.

## 3. Uniform smallness of the finite-age scalar potential

Use HSF's actual potentials on c=L-tau:

    E_(h,L)(tau)=V_(h,L)(tau)-B_(product,L)(tau),

where V is the true variance of U on the seeded recent population and
B_product is the immutable product-source Brier risk. NLA uses r0=r,
so the natural initial phase measure is exactly m0 times eta.

HVR's same-prior comparison and BSC's colored output estimate give

    |E_(h,L)(tau)|<=2 epsilon_h(L-tau)+C h/tau.              (HPT5)

Thus, on one common positive floor tau_min and all eligible horizons,

    sup_L sup_(tau_min<=tau<=L) |E_(h,L)(tau)|
        <=delta:=2D/h+C h/tau_min.                        (HPT6)

The coarse endpoint is sharper: |E_(h,L)(L)|<=2D because c=0.
No total variation estimate for dE is inferred.

The pointwise bound here is for the scalar potential AFTER integration
over the observed original birth coordinate and output. This is exactly
the object used by HSF and GAC. If a proposed clock were instead an
arbitrary unbounded function of the individual birth fiber, HPT6 would
not pay its fiberwise product; that is a different, unproved assertion.

## 4. Exact integration against a tight nonnegative horizon clock

Keep GAC's fixed nonnegative Gamma and amplification

    mathcal G(tau)=exp[integral_tau^tau0 Gamma],  tau<=tau0,
    mathcal G=1 above tau0,
    G_max=mathcal G(tau_min).

Let A_(alpha,L)>=0 be the SAME scalar clock in a proposed current bound.
For a fixed K restrict the final horizon integration to the common set

    Good_K={L: integral_tau_min^L A_(alpha,L)<=K}.           (HPT7)

This is a restriction on the final deterministic L integral, not a
conditioning or alteration of any physical law.

For r>=tau_min and L in Good_K put q=A+Gamma and

    W_L(tau)=exp[integral_tau^L q(s)ds],   r<=tau<=L.

Then W_L(L)=1, W_L'=-q W_L and
W_L(tau)<=exp(K) mathcal G(tau).
For an absolutely continuous or bounded-variation E on this fixed-floor
interval, exact Stieltjes integration by parts gives

    integral_[r,L] W_L dE
      =E(L)-W_L(r)E(r)+integral_r^L q W_L E dtau.          (HPT8)

Endpoint conventions may be taken in the continuous versions furnished
at each classical stage. Since

    integral_r^L q W_L dtau=W_L(r)-1,

HPT6 implies the uniform estimate

    |integral_[r,L] W_L dE|
       <=2 exp(K) G_max delta.                            (HPT9)

No derivative of A, no regularity of A beyond nonnegative integrability,
and no total variation of E is used. In particular,

    integral_r^L W_L q |E| dtau
       <=exp(K)G_max delta,                               (HPT10)

and the A|E| pairing is paid on this SAME good horizon set.
If an exact identity contains dE-qE dtau, its weighted integral is just
E(L)-W_L(r)E(r); retaining that cancellation is even sharper.

These statements remain valid for a signed E. They do not make dE a
small nonnegative error measure.

## 5. A signed-potential extension of the GAC comparison

Suppose a nonnegative scalar risk B has GAC's integrated logarithmic fine
budget, bounded positive coarse face, and on the actual same-law strip

    dB <=(A+Gamma) B dtau + de + dE,                       (HPT11)

where e is a nonnegative measure with vanishing location-weighted
integral and E satisfies HPT6. The same conclusion holds with -dE or a
fixed finite sum of such potentials, and with additional qE terms paid
by HPT10. This is an ABSTRACT CONDITIONAL implication, not a current
inequality proved for the target.

Gronwall at r=exp(-z), including the signed potential through HPT8, gives
on Good_K

    B_L(L)<=exp(K)G(z)B_L(exp(-z))
       +exp(K) integral_[r,L] mathcal G de_L
       +2exp(K)G_max delta.                               (HPT12)

Average with dz/[H(Z)G(z)] exactly as in GAC, where
H(Z)=integral_(z0)^Z dz/G(z). Integrating L and using its bounded strip
length yields

    coarse risk on Good_K
      <=C exp(K)[1/H(Z)+weighted_error+G_max delta].        (HPT13)

If A-clock integrals are uniformly tight in L, the complementary
coarse risk is at most C_B times the bad horizon measure. First send
alpha to zero for fixed K, then K to infinity. Thus the ordinary GAC
contradiction still follows when

    H(Z_alpha)->infinity,   G_max delta_alpha->0.           (HPT14)

The native nonnegative errors, if separately present, retain their
original location or worst-case amplification. HPT does not suppress
any of them.

## 6. HPA/HSF parameters meet the stronger requirement

After the prescribed classical passage, D<=C alpha. Use HPA's

    h=alpha^(1/2),   tau_min>=alpha^(1/8),

and HSF's possibly smaller cap
G_max<=alpha^(-delta_*), 0<delta_*<=1/8.
Then

    G_max delta
       <=C[alpha^(1/2-delta_*)+alpha^(3/8-delta_*)]
       <=C[alpha^(3/8)+alpha^(1/4)] ->0.                  (HPT15)

Z_alpha still tends to infinity, and the reciprocal amplification
integral diverges. HSF's paid color-flux exponent is retained by choosing
delta_*<=theta_*/2. All classical, cutoff and original exit errors in D
are removed at fixed alpha,h,tau_min BEFORE this final limit.
No quantitative diagonal depending on an individual derivative is used.

HPT4 remains available for the sharper integrated fine-budget transfer.
Using HPT3 for the rough-clock pairing does not replace that linear
integrated estimate by a power-loss estimate.

## 7. Consequence for the exact source-square reduction, and limit of scope

HSF19 is the finite-h identity

    S_h^U-D_h=M+F_color+D_copy-R_phys+E_(h,L)'.

The color flux, copy term and physical remainder have their already
checked bounds. HPT makes the signed E' term legal even in a GAC
comparison containing an arbitrary nonnegative TIGHT scalar horizon
clock outside the original-birth integral. Replacing one risk by the
other introduces qE; HPT10 pays that term, or the exact
dE-qE cancellation may be retained.

Therefore the conditional comparison need not stop merely because HSF
first recorded an L1 potential bound. A proposed closing estimate for
the common-velocity flux or the source-minus-square can be transferred
through this finite-age potential at the compatible polynomial floor,
with the stated risk-sized constants and errors.

The common-velocity/fresh-receiver term M itself remains UNBOUNDED by
a closing clock. No source sign, spatial density, overlap theorem,
pointwise fiber estimate, or target Hölder exponent is proved here.

Exact sources:

- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9;
  root audit 6b7015a0133bbf424508c04e403df55020babf74.
- HVR 39f5d7e13dbbb32466bbae912a7c1c5a05834c14.
- HSF b8ba41dbaba041e45205784d955c6bd6b9aab4ea;
  audit 62a87276ce33460a7484647abb46ee3316c71e83.
- HPA 51a5fcb9f517c62ea3155d1cd1c2315f6646427c.
- GAC v2 369338011ea2f0a62edd4920776cbb9245f73264.
All current-window source and audit paths are in SOURCE_INDEX.md.
