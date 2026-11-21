# CLC36 — Exact height tails pay the full unnormalized copy-current budget

21 November 2026. Author: `/root/contact_current`.
**Auxiliary same-cohort integrability theorem and a balance-only diagnostic,
version 2; independent audit requested.** The unrestricted target remains open.
Version 2 makes the unrevealed latent-past convention explicit. The exact
first version `089baae92b14e39744fb827666b51ff8b59a35cd` is preserved under
`versions/current_log_scale_classifier_and_cohort_budget_089baae9.md`.

The exact first-height moment should not be replaced everywhere by its
Markov bound. Combined with native logarithmic separation, its ACTUAL
tail pays an integral over logarithmic observation scales. BRR36 supplies
this first moment for all selected receivers, with their actual
multiplicity, even from finite-a.s. parent heights of infinite mean.
Their unchanged descendants consequently have an integrable full
unnormalized positive-before-mark binary current. The normalized current
in CAR remains a distinct obligation; Section 6 gives an explicit reason.

## 1. Exact source interfaces and native scope

The complete sources and the indicated matching audits were read:

* HSP35 v2, `fe42198eb3ab21c7ab8715666a791b6ec58385e8`, with root audit
  `4b7feb677d0406be381122d05ae460d3480e22d3`: an actual augmented law,
  nonnegative finite auxiliary height H, honest optional bounds, and the
  separately assumed native all-time own-height trace.
* EHT35, `503304cdeba4d06b37e77bf1321ab7586672034a`, with root audit
  `dd8bf0b23722d3cbc2a6c25dd64da04112ee7f9a`: canonical native extended
  heights and the original same-time pair barrier. Its consequences
  below retain the common native diagonal and genuine contact legality.
* BRR36, `ccdb94ff0fec0979e51eb7a9b05972db879b187a`, with independent
  audit `a8b6d886e2d317a744e27f431bd7a1772331534a`: a globally paid sum
  of ACTUAL original auxiliary receiving heights on an unchanged law.
* SFC, `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`: the unrevealed
  reflected kinetic stable copy and its exact directed current equation.
* CBR, `5dd3b3572b229db29b7b87e036d95964a0d24507`, with root audit
  `dfe0000fe98885c0797abdfbc2c80e3301c647e2`: the exact paired current
  and full-copy relative vertical score bounds at positive copy horizon.
* CAR, `9da361ce0edc205eed5a4e49bb0c1246426fb187`, with root audit
  `dde3b3d768deea24911408a0e85430c89e5b313e`: unchanged Campbell
  descendants and the exact source-age boundary identities.

Write the same-time kinetic distance as

    d_kin((x,v),(y,u))=|v-u|+|x-y|^(1/(1+sigma)).

The native geometric premise used here is the following uniform version
on the declared region of the carriers:

    H_i^native(t,z_i)<=C_* h_i, i=0,1
      implies
    d_kin(z_0,z_1)>=c_* exp[-C_*(1+h_0+h_1)].          (C1)

This follows from EHT's contact argument at DISTINCT centers as well as
at a common center. For a fixed curvature c and two bounded native
heights, select one true contact of each color with original height at
most a fixed multiple of `1+h_i` and displacement `O(c^(-1/2))` from
its center. Apply E18 at the two contacts, pass the native exponent to
zero while c remains fixed, and only then increase c. E21 gives C1.
At exceptional times use the prescribed one-sided trace and a single
sufficiently large finite c before the time limit. The constants in the
pair argument depend on the native barrier and the fixed transported
metric, not on the phase center. Each selected contact must remain legal.

For the WHOLE-law conclusion below, C1 must be available for the entire
declared limiting native carrier, for example through its original legal
exhaustion. If it is only known on a compact set, the same estimate holds
for priors restricted to that set, but such restriction changes a later
current equation. The complementary occupation loss must then be kept;
a fixed nonzero loss is NOT integrable over all logarithmic scales. No
unpaid outside-region removal is part of this theorem.

## 2. Exact first-height tails give a logarithmic-scale Bayes bound

At a fixed physical time, let mu be a finite tagged prior in
`(I,z,H)`, of mass m, with I in `{0,1}`. Its own native trace and C1
hold mu-almost surely. No density or Markov assumption is needed.
Let `W_h` have the independent SFC phase-copy law, with a fixed positive
additive stable intensity. Observe `O=z+W_h`; the copy path, its noise
marks and any covariance/clock representation remain UNREVEALED.

For its two observed densities put

    p_i(h,o)=integral_(I=i) k_h(o-z)mu(dI,dz,dH),
    p=p_0+p_1,       b=p_1/p,
    D_mu(h)=integral p b(1-b)do.                      (C2)

The SFC noise has, for a fixed `0<beta<min(1,sigma)`,

    E d_kin(W_h,0)^beta <= C h^(beta/sigma).          (C3)

Indeed its velocity component has stable scale `h^(1/sigma)` and its
position component has scale `h^(1+1/sigma)`; the snowflake in d_kin
makes both terms scale as `h^(1/sigma)`. The sub-sigma moments are
finite for the additive copy. Equivalently, the usual full-jump split
and the integrated-velocity relation give its required tail bound.

On `{H<=M}`, the two same-time phase level sets have distance at least
`c exp(-C M)`, by C1. A nearest-level-set classifier correctly recovers
the tag whenever the phase-copy displacement is less than one third
of that separation. Consequently, for every M>=1,

    D_mu(h)
      <= mu{H>M}+C m h^(beta/sigma) exp(C beta M).    (C4)

Bayes variance is at most optimal zero-one error, so a classifier bound
suffices. The classifier may be chosen separately at each time: D_mu
itself is the measurable posterior functional being integrated below.
No jointly measurable choice of closest points is required.

Choose a fixed small `a_*>0`, depending only on C1 and sigma, and set
`M=a_* log(1/h)`. Reducing a fixed `h_0<1` so M>=1 gives constants
`eta>0` and C with

    D_mu(h)<=mu{H>a_* log(1/h)}+C m h^eta,
                         0<h<=h_0.                  (C5)

The exact tail in C5 is the point. Tonelli and the change of variable
`r=log(1/h)` yield

    integral_0^(h_0) D_mu(h) dh/h
       <=a_*^(-1) integral H dmu+C m.                (C6)

Likewise `sum_(n>=n_0) D_mu(exp(-n))<=C integral(1+H)dmu`.
If only a finite positive p moment with p<1 is known, the analogous
direct argument does not pay this logarithmic integral. Replacing the
tail by `E H/(a_* log(1/h))` loses C6, even when E H is finite.

The same proof works after integrating over ANY genuine parameterized
family of finite priors, whenever its integrated first height moment is
finite. It uses each prior's own actual height and mass. It does not use
a maximal height expectation or a reselected contact law.

## 3. BRR pays all source-age descendants, including their multiplicity

Mark the actual BRR channel over a source window `[0,S]`, and retain
every selected birth tau and its unchanged actual future through age L,
where the whole strip `[0,S+L]` is legal. Let

    B_N=E number of selected births in [0,S],
    B_H=E sum_(selected tau<=S) H_tau.                (C7)

Both are finite. For a parent probability and BRR parameter R>=1,

    B_N<=c0 S,
    B_H<=6R+(6A+2R c0)S.                             (C8)

These are upper bounds on ALL selected receivers, not just the first.
The first-source version follows by retaining fewer nonnegative terms.
The selected receiving density may be compact as in BRR. If a literal
CBR smooth positive source edge is also needed, STR36
`particle_full_student_receiving_channel.md`,
`b714ba4d29f3c1a5689aa7ed062452268f885747`, extends the same channel
to a global Student rho while retaining the full exterior and exit
requirements. Its extension is not needed for C6 itself.

Honest optional sampling after each selected stopping time gives

    E sum_(tau<=S) H_(tau+a) <= B_H+A a B_N,
                                      0<=a<=L.      (C9)

To justify the infinite sum, first retain finitely many births and
finite-mean initial components, use the original conditional optional
inequality at each birth, and then apply monotone convergence. The
right side is finite because BRR pays the receiving heights, even if
the unselected parent's entrance height has infinite mean.

Let `mu_(s,a)` denote the unnormalized Campbell descendant prior at birth
time s and age a. The birth time and age are observed. The original
latent past/control record is retained in the LAW and remains UNREVEALED
in C2's posterior observation; revealing that record could reveal the
immutable label and would change the current under discussion. Its
mass `r_s` is constant in a, and `integral r_s ds=B_N`. The native
trace remains on the unchanged paths. Equations C6 and C9 give

    integral_0^S integral_0^L integral_0^(h_0)
                   D_(s,a)(h) dh/h da ds
       <=C [L B_H+(L+A L^2)B_N].                    (C10)

Every actual multiplicity is included and paid by C7--9. No inequality
between posteriors under different conditioning is used. This is not
the false assertion that descendants retain the receiving-velocity
product at positive age. Actual true exits, if present, must remain in
both C9 and the later source-age balance.

## 4. Consequence for the full positive-before-mark physical current

Use the SAME SFC observer and the SAME descendant cohort, with copy
intensity at most lambda/2. At output o and physical mark w write

    v_b=b(1-b),
    a=E[k-A_copy | O=o],
    delta_k=E[k|O=o,I=1]-E[k|O=o,I=0],
    S_b=b(o+(0,w))+b(o-(0,w))-2b(o),
    A_b=b(o+(0,w))-b(o-(0,w)).

CBR's exact paired integrand is

    j=v_b delta_k S_b-a(S_b^2+A_b^2)/4.              (C11)

The predictable row and all its original physical marks are retained.
It may depend on the complete cohort history and immutable color.
No derivative of that row appears. Define the positive-before-mark
current

    Q_(s,a)(h)=integral p(o) integral j(o,w)_+ nu(dw)do.

The inherited full-copy relative first/second vertical score bounds
give, for `|w|<=h^(1/sigma)`,

    |S_b|<=C v_b |w|^2 h^(-2/sigma).

Relative odds bounds along that short segment pay the source ambiguity
factor. Hence `j_+<=C v_b^2 |w|^2 h^(-2/sigma)` there. On all larger
marks, completion of the square in C11 gives `j_+<=C v_b^2`.
Integrating the COMPLETE stable mark measure therefore proves

    Q_(s,a)(h)
      <=C h^(-1) integral p v_b^2 do
      <=C h^(-1) D_(s,a)(h).                         (C12)

Combining C10 and C12 yields the finite budget

    integral_0^S integral_0^L integral_0^(h_0)
                        Q_(s,a)(h) dh da ds
       <=C [L B_H+(L+A L^2)B_N].                    (C13)

This is an UNNORMALIZED current. In particular no division by the
potentially tiny ambiguity D is present in C13.

## 5. The exact rectangle balance also pays the negative marked current

For the immutable label, the actual source-age equation is

    (partial_a-partial_h)D_(s,a)(h)=-T_(s,a)(h),
    T_(s,a)(h)=integral p(o) integral j(o,w)nu(dw)do. (C14)

At positive h all terms are the original finite current. Integration
over `0<=a<=L`, `epsilon<=h<=h_0` gives all four edges:

    integral T da dh
      =integral_epsilon^(h_0) [D_(s,0)(h)-D_(s,L)(h)]dh
        +integral_0^L [D_(s,a)(h_0)-D_(s,a)(epsilon)]da. (C15)

Its absolute value is at most `(L+h_0)r_s/4`, since each risk lies
between zero and `r_s/4`. At each positive h, the integral of the
negative part of the MARKED integrand equals `Q-T`. Thus C13 and C15,
followed by monotone convergence as epsilon decreases, imply

    integral_0^S integral_0^L integral_0^(h_0)
      integral p(o) integral |j(o,w)|nu(dw)do dh da ds
       <= C [L B_H+(L+A L^2+h_0)B_N].               (C16)

The positive part is taken before the mark integration throughout.
There is no cancellation-based claim that would hide infinite positive
and negative mark costs. Formula C16 permits ordinary dominated passage
in integrals carrying this unnormalized current over copy horizon.
It does NOT imply pointwise-in-horizon convergence of the current, or
an extra `dh/h` integrability of that current.

## 6. A precise remaining normalized-current obstruction

CAR needs propagation of a NORMALIZED budget, such as
`integral Q/D`, from its finite fresh-source edge. C13--16 do not
provide it. Even the exact directed equation plus a zero initial
normalized current and the new summability leave this issue open.

Here is a balance-only diagnostic. Put `r=a+h`, choose p,eta>0, and
take a smooth positive `b(r)<=1/4` with `b(r)~r^eta` near zero. Define

    D(a,h)=b(a+h) [h/(a+h)]^(p a/(a+h)),
    T(a,h)/D(a,h)
       =p [log((a+h)/h)/(a+h)+a/((a+h)h)].           (C17)

Since `r` is invariant under `partial_a-partial_h`, direct
differentiation verifies C14 exactly. At a=0, `T/D=0` for every
h>0, so its literal initial normalized edge is finite. At every
fixed positive age, however, `T/D~p/h` as h decreases to zero.
Its integral on any positive-age logarithmic strip diverges.

Nevertheless `integral da integral D dh/h` is finite on finite
rectangles. On a<=h use `D<=C h^eta` and the length of that age
interval. On a>=h use `a/(a+h)>=1/2`, so
`D<=C[h/(a+h)]^(p/2)`; interchanging the two nonnegative integrals
pays the region. The same estimates, with at most one additional
logarithm, pay `integral T da dh`. The h derivative of D is also
nonnegative if b is chosen nondecreasing, as a genuine copy risk
would require.

This is NOT a native-height law, a kinetic martingale example, or a
counterexample to the target. It proves only that the scalar balance,
the finite initial edge, and the new Dini bound cannot by themselves
close the actual positive-age normalized-current obligation.

## 7. Supported use and next test

The supported gain is a global, actual-cohort logarithmic observation
budget and a finite full signed marked-current integral, paid by one
BRR receiving-height reservoir. No maximal-height first moment, later
velocity product, source-receiver symmetry, or prescribed rough-row
realization was introduced.

The next useful test is a source/receiver or transport commutator whose
unpaid term is genuinely bounded by `D/h` on these SAME cohorts. C10
can then pay it. Replacing the outstanding normalized current by the
unnormalized one, or silently integrating an additional factor `1/h`,
would reopen rather than resolve the central gate.
