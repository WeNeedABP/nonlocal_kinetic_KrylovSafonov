# The complete first-hit cost of a fast inward flight

Date: 3 November 2026. Author: `/root/trace_geometry`.
Status: complete auxiliary proof; independent audit requested.

The inherited IF estimate already proves a contracting stopped block
during a fast inward flight, including its genuine velocity-exit
overshoot. This note uses the newly audited FPM theorem to continue
AFTER that exit all the way to the first spatial hit. The new bound is
for the complete first-hit velocity, with a prefactor tending to one
at the fast-inward scale. It is not a general coupling cycle.

## NIP1. Statement

Let `D'=W` be in the actual scalar scope of FPM: D is continuous, W
is cadlag with no continuous martingale part or symmetric-truncation
drift, and its predictable full even row lies between
`lambda |z|^(-1-sigma)` and `Lambda |z|^(-1-sigma)`, `0<sigma<2`.
Arbitrary history dependence is allowed. Let `k=1+sigma`, and let
`beta in (0,min(1,sigma))` and `C_F` be fixed FPM constants. Start at

    D_0=d>0,        W_0=-v<0,
    epsilon=d/v^k,  tau=inf{t>=0:D_t=0}.

There exist structural `epsilon_0>0` and `C<infinity` such that, for
`epsilon<=epsilon_0` and `0<alpha<=beta/2`,

    E |W_tau|^alpha <= v^alpha[1+C alpha epsilon].    (NIP1)

The same conclusion holds conditionally after a stopping time at which
the stated starting inequalities hold. No first moment of W is needed.
The value at tau is the genuine original value; no bad exit is discarded
and no fixed-annulus or small-jump part is removed from the row.

## NIP2. A short stop and its exact bad-event budget

By the kinetic scaling `(t,D,W)=(v^sigma s,v^k Dbar,v Wbar)`, it
suffices to start at `(epsilon,-1)`. We henceforth omit bars. Take
`epsilon_0<=1/8`, and put

    zeta=inf{t>=0:|W_t+1|>=1/2},
    theta=tau wedge zeta wedge (2 epsilon).

Before zeta, `-3/2<W<-1/2`. If neither tau nor zeta occurred before
`2 epsilon`, integrating D' would give `D_(2 epsilon)<=0`.
Consequently theta is always tau or zeta (with the harmless possible
tie at `2 epsilon`). The only continuation event is

                         B={zeta<tau}.

It is measurable at zeta. On B, `theta=zeta<=2 epsilon` and, by
continuity of D,

                         0<D_theta<=4 epsilon.      (NIP2)

The ordinary even-row maximal estimate is

    P(sup_(s<=t)|W_s-W_0|>u)<=C Lambda t u^(-sigma). (NIP3)

It follows from the large-jump count and the L2 maximal estimate for
the centered jumps of size at most u/2. Predictability and evenness
are sufficient; no independence from future coefficients is required.

Apply NIP3 with `t=2 epsilon`. On B the same supremum is at least 1/2.
Integrating its tail from 1/2 to infinity, using `beta<sigma`, gives

    P(B)<=C epsilon,
    E[1_B (1+|W_theta|^beta)]<=C epsilon.            (NIP4)

For `R_theta=|D_theta|^(1/k)+|W_theta|`, NIP2 and beta<1 therefore give

                    E[1_B(1+R_theta^beta)]<=C epsilon. (NIP5)

These estimates include the full post-exit jump overshoot.

## NIP3. A smooth logarithm pays the short flight to first order in alpha

Choose a fixed smooth even function ell on R such that

    ell(w)=log|w| for |w|>=1/4,
    inf ell> -infinity,
    ell', ell'' are bounded.

Put `F_alpha(w)=exp(alpha ell(w))`. Then `F_alpha(-1)=1`, and
`F_alpha(w)=|w|^alpha` throughout the good velocity strip
`[-3/2,-1/2]`. Uniformly for departures in that strip and
`0<alpha<=beta/2`,

                       |L_(K_t)F_alpha(w)|<=C alpha. (NIP6)

To check the alpha factor, on sufficiently small increments use the
ordinary second derivative, which is O(alpha) uniformly in this strip.
For increments bounded away from zero use
`|exp(alpha a)-exp(alpha b)| <=alpha |a-b| exp(alpha max(a,b))`.
The resulting upper integrand is bounded by
`C alpha (1+|z|)^(beta/2) log(2+|z|)`, integrable against the stable
tail because beta/2<sigma. Evenness removes the first-order term.
This proves an absolute bound on the full operator, not merely its
favorable sign.

The stopped Dynkin identity at theta now gives

                       E F_alpha(W_theta)<=1+C alpha epsilon. (NIP7)

The generator is evaluated before the actual exit, while its endpoint
is the post-exit W_theta. A standard bounded localization followed by
the upper stable moment estimate justifies this use of the unbounded
test: its growth exponent is alpha<sigma, and its jump square growth
is integrable since `2 alpha<=beta<sigma`. No unspecified exit face
is lost.

## NIP4. FPM pays continuation from the bad exit

On B apply FPM conditionally at theta. Conditional Jensen gives

    E[|W_tau|^alpha | F_theta]
                    <= C_F^(alpha/beta) R_theta^alpha. (NIP8)

This uses only the lower/upper full-row bounds and the positive
remaining spatial gap. The already proved conditional FPM theorem
permits the complete original history at theta.

For every `r>=0` and every w, uniformly in `alpha<=beta/2`,

    C_F^(alpha/beta)r^alpha-F_alpha(w)
                          <=C alpha(1+r^beta).      (NIP9)

Indeed `F_alpha(w)>=exp(-C_ell alpha)`. For r<=1, the remaining
positive excess is O(alpha). For r>1 use
`r^alpha-1<=alpha log(r)r^alpha<=C_beta alpha r^beta`,
and the same estimate for the fixed factor `C_F^(alpha/beta)`.

On the complementary event theta=tau, the velocity is in the closed
good strip and `F_alpha(W_theta)=|W_tau|^alpha`. A simultaneous
velocity jump at the first spatial hit has probability zero because
the continuous-position hitting time is predictable and the jump
compensator is absolutely continuous in time. The closed-strip boundary
also has exact equality in the chosen F_alpha.

Use NIP8--9 on B, then NIP5 and NIP7:

    E |W_tau|^alpha
      <=E F_alpha(W_theta)+C alpha E[1_B(1+R_theta^beta)]
      <=1+C alpha epsilon.

This proves NIP1 after restoring the kinetic scaling. FPM ensures that
the complete hit is finite almost surely. The proof has included both
the short successful flight and every continued unsuccessful flight.

## NIP5. An exact original-profile consequence and its limited scope

Take two independent original scalar profile martingales, expressed in
the forward `X'=V` convention, with initial relative state `(d,-v)`.
Suppose their same-time modulus is

    |U(t,x_1,v_1)-U(t,x_0,v_0)|
         <=g_p(x_1-x_0,v_1-v_0)^alpha,
    g_p(D,W)=(|W|^p+|D|^(p/k))^(1/p),              (NIP10)

for a fixed p>0, on every time interval used below. At the first
spatial meeting, the modulus is exactly `|W_tau|^alpha`. Optional
sampling therefore yields

    |U(0,z_1)-U(0,z_0)|
                          <=v^alpha[1+C alpha d/v^k]. (NIP11)

For precision, one needs only uniform finite-window MRP realizations.
Apply optional sampling at tau wedge T and retain the genuine no-hit
face. FPM's maximal beta moment and hitting-time beta/sigma moment
bound its contribution by

    E[1_(tau>T) (|D_T|^(1/k)+|W_T|)^alpha]
          <=C R_0^alpha (T/R_0^sigma)^(-(beta-alpha)/sigma).

It tends to zero. A fresh stable continuation after T may be used only
for the auxiliary FPM estimate, with no assertion that U remains a
martingale on that continuation. Thus NIP11 does not require a single
infinite-horizon realization of the original profile.

As one conditional contact consequence, take `0<p<k` and a unit
inward contact with

    1=|U(0,z_1)-U(0,z_0)|=g_p(d,-v)^alpha,
    v^p+d^(p/k)=1,   d>0.

For sufficiently small structural d, one has v>=1/2 and

    log v+C d/v^k
        <=-d^(p/k)/p+C 2^k d<0.

Then NIP11 is strictly below one, a contradiction. This excludes a
small positive spatial gap on the INWARD branch under this exact
sharp-gauge premise. The pure velocity boundary d=0 and the OUTWARD
branch are not covered. The latter is precisely the unfavorable
transport branch in the reflected DSC calculation.

The conditional exclusion does not supply a new global sharp-profile
construction for g_p, choose a good contact, or close an alternating
coupling cycle. It records the improved complete first-hit constant
that any such construction may legitimately use.

## Provenance and unresolved cycle

Fully read inputs:

- `../../inward_flight_contraction_20261025.md`,
  `a5cb5357fb073a0c5698306bf3f33a0cc3aa69bf`: the earlier genuine
  stopped fast-inward contraction, ending before the spatial hit.
- `trace_uniform_scalar_first_passage_moments.md`,
  `8d8ed2e85857faf6f2289a7b5880daeb467aba7a`, separately audited at
  `f349ce1d3a54dfa222dcc067bbfd447845d9cd81`: conditional complete
  spatial hitting and small-power maximal bounds, used at NIP8.
- `../../randomized_area_cycle_20261025.md`,
  `8432b34cfa35d673fd4af5e20127168239548e27`: even the isolated
  reset/doubling velocity-return cycle has a nontrivial full-overshoot
  logarithmic sign, favorable below sigma=1 and adverse above it.

The complete first-hit estimate NIP1 is the contribution here. Reaching
the inward regime, paying all launch and unmatched residual costs, and
obtaining a strict negative logarithmic drift for a full cycle remain
unproved for arbitrary contrast. No target Holder theorem follows yet.
