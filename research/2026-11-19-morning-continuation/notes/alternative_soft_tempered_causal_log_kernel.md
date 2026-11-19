# A soft-tempered causal observer with a full logarithmic clock

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **STC32**, version 1.
Status: auxiliary observer theorem. Independent audits requested.
The causal shape identity and the full physical logarithmic estimate
hold for every `0<sigma<2`. The live endpoint decision regret remains
unpaid. No horizon/amplitude convolution amplification is asserted.

The proof transfers the actual missing-packet promotion argument of
HTK32, `alternative_powered_triangle_relative_derivatives.md`, blob
`af04de376208212bdb2e8ad005a0bcff48378d9f`, and its cited complete
TKH29 v2 source `5ed5d24c8d0f77d25510feb963c16cd8cf63296e`.
The relevant new feature is a moderate translation ratio for the
distinguished packets, together with pointwise domination by finitely
many first-good-packet levels. A polynomial upper tail and a separate
polynomial lower tail are not substituted for that comparison.

GSI32, `root_global_log_score_increment_and_full_mark_clock.md`, blob
`c8a39c5babd390fd6c587c8fe13705981fc08d17`, was read completely.
Its hard-cap full logarithmic clock required sigma>1. Here the
observer itself has soft tails of exponent below sigma, so its
complete logarithmic clock is finite at every order under study.

## 1. One actual causal infinitely divisible family

Fix

    d>=1,  0<sigma<2,  0<a0<min(1,sigma),
    b>0,   c>0,       m>=0,
    nu(dw)=|w|^(-d-sigma)dw,   D_u w=(u w,w).

Define the phase Levy measure

    M_h=b int_0^h (s/h)^m
          exp[-(|w|/(c s^(1/sigma)))^a0]
                         (D_(s-h))_*nu(dw) ds,     (STC1)

where the displayed integral includes the w integration. Every weight
is nonnegative. This defines a genuine symmetric infinitely divisible
probability law. Its phase density will be denoted K_h.

Put

    t=b c^(-sigma),
    S_h=c diag(h^(1+1/sigma)Id_x,h^(1/sigma)Id_v).

Changing variables `s=h r` and `w=c h^(1/sigma)W` proves that K_h is
the push-forward under S_h of the law with Levy measure

    M_*=t int_0^1 r^m exp[-|W|^a0/r^(a0/sigma)]
                              (D_(r-1))_*nu(dW)dr. (STC2)

Thus there is one normalized density p, depending only on the fixed
parameters, such that

    K_h(z)=det(S_h)^(-1)p(S_h^(-1)z).              (STC3)

No large-intensity threshold is needed in this theorem: t can be any
fixed positive number. Constants can deteriorate as t decreases.

## 2. Dyadic packets dominated by the entire true Levy measure

Use slope intervals

    I_1=[-1/4,-1/8],      I_2=[-3/4,-5/8],
    r_j=2^(-j),           j=0,1,2,... .

On both intervals, the birth parameter `s=1+u` is at least 1/4.
Consequently the true mark density in STC2 is bounded below there by

    t 4^(-m) exp[-B0|w|^a0]|w|^(-d-sigma),
    B0=4^(a0/sigma).                              (STC4)

Choose a fixed B>B0 and the normalized even density

    q(w)=Z^(-1)exp[-B(1+|w|^2)^(a0/2)].           (STC5)

It is strictly positive, has moments of every order, and satisfies
`|D^ell q|<=C_ell q` for every fixed multi-index. Indeed all positive
order derivatives of `(1+|w|^2)^(a0/2)` are bounded since a0<1,
and the exponential differentiation formula gives the assertion.
Its moderate translation estimate is

    exp[-B|e|^a0]<=q(w+e)/q(w)<=exp[B|e|^a0].     (STC6)

For STC6 use the Lipschitz property of `w -> (1+|w|^2)^(1/2)`
and `|r^a0-s^a0|<=|r-s|^a0` for nonnegative r,s.

There is a finite constant C such that

    sum_(j>=0) r_j^(-d-sigma)q(w/r_j)
      <=C |w|^(-d-sigma) exp[-B0|w|^a0], w!=0.    (STC7)

For a direct check, multiply by `|w|^(d+sigma)` and put
`y_j=2^j|w|`. The terms are bounded by
`C y_j^(d+sigma) exp[-B y_j^a0]`. When |w|<=1, the part with
y_j<=1 is geometric and the remainder is uniformly summable;
the factor exp[-B0|w|^a0] is then bounded below. When |w|>=1,
the polynomial factor is absorbed by a portion of the strict
exponential margin B-B0, and the remaining dyadic sum is bounded
by a constant times exp[-B0|w|^a0]. This proves STC7 globally.

Choose delta>0 so small that C delta<=t 4^(-m). The packet Levy
measures

    1_(I_l)(u) delta r_j^(-sigma)r_j^(-d)
                                    q(w/r_j)dw du,
                  l=1,2, j>=0,                    (STC8)

have a sum dominated by M_* in the actual slope/mark coordinates.
Subtracting them leaves a nonnegative genuine Levy measure. Its
whole probability law is an independent convolution factor throughout
the proof. No small or outer physical observer marks are deleted.

## 3. All missing-packet components are retained

The independent count N_(j,l) of packet j,l is Poisson with mean

    lambda_(j,l)=delta |I_l|2^(j sigma).

Given the counts, its marks have density `r_j^(-d)q(./r_j)` and
independent uniform slopes in I_l. The expected sum of their
conditional variances is bounded by

    C sum_(j>=0)2^(-j(2-sigma))<infinity.

Symmetry makes the conditional means zero. Thus the centered infinite
packet series is defined in conditional L2 and almost surely, along
with the independent remainder law. This is not a finite-activity
substitute for the observer.

Let J be the first j for which both N_(j,1) and N_(j,2) are positive.
It is finite almost surely. Conditional on an array with J=j,
distinguish one mark from each of these two bins. For their slopes
u_1 in I_1 and u_2 in I_2 the map

    (w_1,w_2) -> (u_1 w_1+u_2 w_2,w_1+w_2)          (STC9)

is invertible, and its inverse has a uniform bound. The distinguished
two-mark phase density therefore is positive everywhere, has relative
derivatives bounded by `C_ell 2^(j|ell|)`, and satisfies

    g(z+e)>=exp[-C 2^(j a0)|e|^a0]g(z).           (STC10)

These inequalities remain true after convolving any independent
probability measure and after averaging the two slopes. In particular
they hold for the conditional density f_n of the entire count array.
Infinite-array statements are obtained by conditioning first on finitely
many bins and using the conditional L2 limit with the distinguished
density; no infinite array is assigned positive count probability.

Let F_j be the unnormalized density contribution from J=j. For j>=1
promote an array with J=j by inserting one mark into each empty bin
at level j-1. There is at least one and at most two such bins.
The new first good level is j-1. The new Poisson count probability
divided by the old one is the product of the means of the inserted
bins, since those bins had count zero. For all sufficiently large j
this is at least `c 2^(j sigma)`.

Each added phase mark has size at most `C 2^(-j)` with a fixed
positive probability. On that event, STC10 bounds the new conditional
density below by a fixed multiple of the old conditional density at
every phase point. The number of preimages of any promoted array is
at most three, corresponding to which of its two bins were previously
empty. Integrating this finite-bin comparison over the remaining
independent counts gives

    F_j(z)<=C 2^(-j sigma)F_(j-1)(z)              (STC11)

for every sufficiently large j, pointwise in z. This includes all
components with zero coarse packet counts, rather than discarding
their compound-Poisson atoms.

For every fixed integer L>=0, iteration yields

    sum_j 2^(jL)F_j(z)<=C_L sum_j F_j(z)=C_L p(z). (STC12)

The products of the factors in STC11 decay quadratically in j in
their logarithms. Conditional derivative bounds and STC12 imply

    |D^ell p(z)|<=C_ell p(z)                       (STC13)

for every fixed derivative order. To justify smooth representatives,
the distinguished density and its derivatives are absolutely bounded
by `C_ell 2^(j(2d+|ell|))`, whereas
`P(J=j)<=2 exp[-c2^((j-1)sigma)]` for j>=1. The series and all fixed
derivatives therefore converge uniformly. The positive-mass J=0
component is everywhere positive, so p is everywhere positive.

## 4. A global translation ratio for the full law

Choose a fixed J_* so that the factor in STC11 is at most 1/2 for
j>J_*. Its geometric tail then gives the POINTWISE comparison

    p(z)<=2 sum_(j=0)^(J_*) F_j(z).                (STC14)

By STC10 every term in this finite sum satisfies a common moderate
ratio. Hence

    p(z+e)>= (1/2) exp[-C 2^(J_* a0)|e|^a0] p(z).

Applying the same estimate at z+e with displacement -e gives the
opposite inequality. Consequently

    |log p(z+e)-log p(z)|<=C_0+C_1|e|^a0           (STC15)

uniformly in the base point z and displacement e. The proof controls
the FULL density before taking its ratio; it does not compare two
different tail exponents.

STC13 for orders one and two gives a bounded full logarithmic Hessian.
Combining it with STC15 proves

    |delta_e^2 log p(z)|<=C F_a0(|e|),
    F_a0(r)=r^2 for r<=1,  F_a0(r)=r^a0 for r>1.   (STC16)

The harmless additive constant in STC15 is absorbed for r>1.
Positive convolutions with arbitrary finite priors inherit STC13
and the two-sided translation ratio, although the present current
uses the observation kernel itself.

## 5. The complete physical logarithmic clock at every order

For a physical velocity mark `D_0w=(0,w)`, STC3 and STC16 give

    |delta_(D_0w)^2 log K_h(y-z)|
          <=C F_a0(|w|/[c h^(1/sigma)]).           (STC17)

For ANY increment-even original row `0<=q(z,w)<=U`,

    |L_q^z log K_h(y-z)|<=C/h                      (STC18)

uniformly in original sender z and output y. It is an absolutely
convergent full paired integral, with its actual normalization 1/2.
The change of variables contributes `c^(-sigma)/h`, and the remaining
radial integrals are exactly bounded by constants times

    1/(2-sigma)+1/(sigma-a0).

Thus every original large velocity mark remains. No phase density of
the original law, spatial exchange symmetry, or frozen posterior is
assumed. Constants depend on the fixed observer parameters and U.

## 6. Exact positive age/transport identity

In slope coordinates -h<u<0 write

    ell(h,u,w)=b ((h+u)/h)^m
                    exp[-(|w|/[c(h+u)^(1/sigma)])^a0].

Both `partial_h ell` at fixed u and `partial_u ell` are nonnegative.
Their exact difference is

    partial_u ell-partial_h ell=(m/h)ell.         (STC19)

Let A_h and C_h be the Levy generators with these two respective
positive slope densities, and let the vertical boundary generator be

    B_h=L_(b_h),
    b_h(w)=b exp[-(|w|/[c h^(1/sigma)])^a0].        (STC20)

The left boundary contributes zero in the Levy test norm. For example,
as s=h+u tends to zero, the integral of
`min(|D_u w|^2,1) ell(h,u,w)nu(dw)` is bounded by a constant times
`s^(m+(2-sigma)/sigma)` on a fixed positive-h neighborhood. This tends
to zero because sigma<2. Its derivative has an integrable bound of
order `s^(m+(2-sigma)/sigma-1)`. This also justifies differentiation
and the slope integration by parts on smooth test functions.

Exactly as for the triangular causal observers,

    partial_h K_h=A_h K_h,
    [v.grad_x,K_h*]=(C_h-B_h)K_h*,
    C_h-A_h=(m/h)L_(M_h).                          (STC21)

In particular, on the true decreasing-age diagonal h=T-t,

    (T- partial_h)(K_h*F)
       =K_h*(TF)+(m/h)L_(M_h)(K_h*F)
                                      -B_h(K_h*F). (STC22)

For m=0 the own-amplitude term is absent and the physical transport
pays the entire age generator except for the genuine vertical birth.
For m>0 the displayed own-amplitude term has a positive Levy measure.
It is not a freely large reserve: every shape and derivative constant
also depends on m. Moreover `b_h<=b`; choosing b below the lower
original row floor is permitted but does not by itself absorb the
live endpoint regret.

All statements first hold against smooth compact test functions and
then as convolution identities. STC13 and the finite second differences
in L1 make the positive-floor generator terms meaningful. Alternatively
STC3 differentiates directly in L1: the first moments of p and its
relative derivative bounds make `int |partial_h K_h|<=C/h`.

## 7. Fast own-noise moments and the fine-face input

The normalized observer has a genuine stretched-exponential moment:
for some eta_*>0,

    int exp[eta_* |z|^a0]p(z)dz<infinity.           (STC23)

Here is a full-law proof. Split M_* into phase jumps of size at most
one and those of size greater than one. The bounded-jump part has
every linear exponential moment, by its Levy cumulant and finite
small-jump second moment; a finite coordinate cover gives its norm
exponential moment. The large-jump part is compound Poisson. Because
`|D_(r-1)w|<=sqrt(2)|w|` and its density contains
`exp[-|w|^a0/r^(a0/sigma)]`,

    int_(|z|>1) [exp(eta_*|z|^a0)-1]M_*(dz)<infinity

for eta_* sufficiently small. Subadditivity
`|sum z_j|^a0<=sum |z_j|^a0` then bounds the compound-Poisson
moment by the corresponding Poisson exponential formula. Independence
of the two parts proves STC23. This retains all outer jumps.

In particular, for every fixed N there is a constant C_N such that

    P(|Z|>C_N[log(1/alpha)]^(1/a0))<=alpha^N

for small alpha. Such a noise cutoff is only logarithmic in the native
parameter. Under the ordinary kinetic scaling STC3 its kinetic radius
is `h^(1/sigma)` times a fixed power of log(1/alpha). Thus the original
sharp-modulus fine-face estimates that use a fast observation tail
retain their usual exponent with only an o(1) change in that exponent.
In particular the cutoff does not impose a fixed ceiling on a desired
polynomial fine-face error. Native fidelity errors, actual removals,
and any live-label source remain those of the chosen original ledger.

This theorem does not assert the fine face of a new physical law or
erase a bad source population. It supplies the observer input needed
to reuse an already justified same-law fine-face argument. A native
application must still state its own label, optimizer, and exact
coarse/fine and removal faces.

## 8. Polynomial variant and the remaining endpoint

For completeness, replace the soft factor in STC1 by

    (1+|w|^2/[c^2s^(2/sigma)])^(-beta/2),
                       beta>2-sigma.

Choose the packet density `q(w)~(1+|w|^2)^(-P/2)` with
`P>max(d+2,d+sigma+beta)`. Its dyadic sum is dominated by the
true tempered measure on the same two slope intervals: at small marks
use the stable dyadic estimate, and at large marks the sum is
`O(|w|^(-P))`. The same promotion proves relative derivatives and
pointwise finite-level domination. Its two-mark moderate ratio then
gives a full-density polynomial translation ratio, and hence

    |delta_e^2 log p(z)|<=C |e|^2       for |e|<=1,
    |delta_e^2 log p(z)|<=C log(2+|e|)  for |e|>1.

This also gives STC18 for every sigma. Its finite polynomial tail
order must, however, be retained in a fine-face argument; increasing
beta changes the clock constants as well. The soft profile avoids
that particular compatibility issue by STC23.

Neither profile supplies a uniform relative endpoint bound
`|B_h K_h|/K_h<=C/h`. Moderate log translation is not such a bound:
the packet comparison constants can exceed the birth tempering, and
the continuous slope measure has an actual boundary direction.
PEB32, `native_polynomial_causal_endpoint_ratio_obstruction.md`, blob
`e1b7ff24eaedcc924cf856b889cb708346d59495`, already exhibits the
polynomial endpoint obstruction in its stated d=1 scope. The complete
live current must retain the real decision-regret endpoint and any
shared-receiver reserve. STC18--23 remove a shape/logarithm obstacle;
they do not prove that remaining comparison or the exact target.
