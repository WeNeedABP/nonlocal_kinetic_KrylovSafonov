# A chronological Gaussian trace on the unchanged original kinetic law

Date: 2026-11-03. Author: `/root/defect`.
Status: complete auxiliary estimate; independent audit requested.
Abbreviation: CGT. All comparisons below use the original law and its
retained initial tag. No generator replacement or selected-success
conditioning is used. The unrestricted target remains open.

The new application is chronological: an original future spatial copy
dominates a narrower copy of the current outgoing position. The Gaussian
translation inequality is elementary and is already used elsewhere in
the repository. It is not claimed as a new analytic kernel estimate.

## CGT1. Actual filtration and a conditional stable maximal estimate

Let `(I,X_t,V_t)` be one conservative actual kinetic law on `[0,T_*]`,
where `I in {0,1}` belongs to the initial sigma field and `X'=V`.
Relative to its actual filtration, the velocity has no continuous
martingale part, zero symmetric-truncation drift, and predictable jump
compensator

\[
 k_t(\omega,w)|w|^{-d-\sigma}\,dw\,dt,
 \qquad k_t(\omega,w)=k_t(\omega,-w),\quad 0\le k_t\le\Lambda.
                                                        \tag{CGT1}
\]

The row may retain the entire actual history. No Markov property,
coefficient continuity, or lower kernel bound is used in CGT1--5.
The original sharp-family laws supplied by MRP satisfy these hypotheses.

For deterministic `t,h` with `t+h<=T_*`, put

\[
 R=h^{1/\sigma},\qquad \ell=hR=h^{1+1/\sigma},
 \qquad Y_{t,h}=X_t+hV_t.
                                                        \tag{CGT2}
\]

For every `K>=1`, the actual conditional maximal estimate is

\[
 P\left(\sup_{0\le u\le h}|V_{t+u}-V_t|>KR
                  \mid\mathcal F_t\right)
                \le C_{d,\sigma}\Lambda K^{-\sigma}.
                                                        \tag{CGT3}
\]

To verify this directly, split marks at a fixed fraction of `KR`.
The conditional expected number of larger marks is at most
`C Lambda h(KR)^(-sigma)`. After excluding them, the velocity increment
is the compensated smaller-mark martingale: all intervening annular
drifts vanish by evenness. Its conditional quadratic variation is at
most `C Lambda h(KR)^(2-sigma)`. Conditional Doob and the union bound
give CGT3, first after bounded stopping and then by localization.
This proof does not ask a first moment of the large stable jumps.

Fix once a structural `K` large enough that the right side is at most
one half. On the event in the complement of CGT3,

\[
 |X_{t+h}-Y_{t,h}|
 =\left|\int_t^{t+h}(V_s-V_t)\,ds\right|\le K\ell.
                                                        \tag{CGT4}
\]

The same conditional estimates hold at a genuine bounded stopping time
with an available future interval of length h. Applications to ordinary
time occupation below use deterministic t, so no stopping-time density
or selected-time comparison is needed.

## CGT2. A future Gaussian copy dominates the outgoing copy

Write `g_r` for the centered d-dimensional Gaussian density with
covariance `r^2 Id`. The exact translation inequality is

\[
 g_r(z-b)\ge2^{-d/2}e^{-|b|^2/r^2}\,g_{r/\sqrt2}(z).
                                                        \tag{CGT5}
\]

Indeed the ratio of the left side to `g_(r/sqrt2)(z)` equals
`2^(-d/2) exp(|z+b|^2/(2r^2)-|b|^2/r^2)`.
Apply CGT5 on the event CGT4 and then average conditionally. For every
y and almost every incoming history,

\[
 \boxed{\quad
 E[g_\ell(y-X_{t+h})\mid\mathcal F_t]
       \ge c_*g_{\ell/\sqrt2}(y-Y_{t,h}),\qquad
 c_*=2^{-1-d/2}e^{-K^2}>0.
 \quad}                                                 \tag{CGT6}
\]

The left side is the density of an independently Gaussian-observed
ACTUAL future position, conditioned on the incoming history. The
conditional actual endpoint itself need not have a density. The good
event has been integrated out; the final comparison does not condition
the physical population on that event.

Since I is retained in `F_t`, multiplication by `1_(I=i)` and averaging
give, for i=0,1,

\[
 E[1_{I=i}g_\ell(y-X_{t+h})]
       \ge c_* E[1_{I=i}g_{\ell/\sqrt2}(y-Y_{t,h})].
                                                        \tag{CGT7}
\]

The same step permits any nonnegative incoming measurable weight,
provided that weight is retained on BOTH sides. An anticipatory
successful-start indicator is not such an incoming weight.

Let `H(u,v)=uv/(u+v)`, with `H(0,0)=0`. It is coordinatewise increasing
and homogeneous of degree one. Integrating H of the tagged densities
therefore proves

\[
 \boxed{\quad
 E\operatorname{Var}(I\mid t,Y_{t,h}+\ell G/\sqrt2)
 \le c_*^{-1}E\operatorname{Var}(I\mid t+h,X_{t+h}+\ell G).
 \quad}                                                 \tag{CGT8}
\]

Every Gaussian in this note is fresh and independent of the actual
path and the tag. At a fixed deterministic time the displayed time
coordinate is redundant; it records which posterior must be used when
integrating time. The map `t -> t+h` is one-to-one.

## CGT3. Exact original-time buffers and the sharp-family consequence

For a width r define the ordinary original-law risk density

\[
 \mathcal R_r(t)=E\operatorname{Var}(I\mid t,X_t+rG).
\]

Fix a deterministic buffer `[a,b]` with `0<=a<b` and `b+h<=T_*`.
Integration of CGT8 gives the unchanged-population estimate

\[
 \int_a^b E\operatorname{Var}(I\mid t,Y_{t,h}+\ell G/\sqrt2)\,dt
       \le c_*^{-1}\int_{a+h}^{b+h}\mathcal R_\ell(s)\,ds.
                                                        \tag{CGT9}
\]

The inherited OLU theorem applies to the full normalized MRP package.
With `q=1+sigma`, fixed `0<beta<min(1,sigma)`, and

\[
 L(s)=1+{\log(2+s)\over\log(e+\log(2+s))},\qquad
 \theta_0={\beta\over d+\sigma+\beta},
\]

it gives

\[
 \int_0^{T_*}\mathcal R_{e^{-s}}(t)\,dt
      \le C_*[L(s)/s]^{\theta_0},\qquad
 s\ge s_0,\quad \alpha s\le q.                         \tag{CGT10}
\]

Thus CGT9 pays the natural outgoing spatial-copy risk on ORDINARY
incoming occupation at

\[
 s=\log(1/\ell)=q\log(1/R),\qquad h=R^\sigma.
                                                        \tag{CGT11}
\]

There is no factor depending on an annular cutoff, number of inspected
blocks, inverse success probability, or an altered occupation law.
The growing receiver-ball refinement GRB, proved in the companion note,
can replace theta_0 by `beta/(sigma+beta)`.

## CGT4. The SAME future posterior works at the incoming outgoing point

This is stronger than merely bounding two separate optimal risks.
Let

\[
 b_r(s,y)=
 {E[1_{I=1}g_r(y-X_s)]\over E[g_r(y-X_s)]}.
                                                        \tag{CGT12}
\]

The denominator is positive; the formula gives a common Borel version
of the original future spatial-copy posterior. Tagged density
domination CGT7 transfers ANY nonnegative loss evaluated with the same
function of `(i,y)`. In particular,

\[
 E|I-b_\ell(t+h,Y_{t,h}+\ell G/\sqrt2)|^2
                 \le c_*^{-1}\mathcal R_\ell(t+h).
                                                        \tag{CGT13}
\]

Define the smooth spatial readout

\[
 F_\ell(s,x)=\int b_\ell(s,x+y)g_{\ell/\sqrt2}(y)\,dy.
                                                        \tag{CGT14}
\]

Jensen and CGT13 imply

\[
 E|I-F_\ell(t+h,Y_{t,h})|^2
                      \le c_*^{-1}\mathcal R_\ell(t+h).
                                                        \tag{CGT15}
\]

Also `g_(ell/sqrt2)<=2^(d/2)g_ell`, so the same Jensen argument at the
current actual position gives

\[
 E|I-F_\ell(t,X_t)|^2\le2^{d/2}\mathcal R_\ell(t).
                                                        \tag{CGT16}
\]

Consequently the actual common readout satisfies the integrated
ballistic consistency estimate

\[
 \int_a^b E|F_\ell(t+h,X_t+hV_t)-F_\ell(t,X_t)|^2dt
  \le C\int_{[a,b]\cup[a+h,b+h]}\mathcal R_\ell(s)\,ds.
                                                        \tag{CGT17}
\]

When the intervals overlap the right side may instead count them with
multiplicity two; this only changes C. CGT17 gives no bound after
division by h or h squared. Its logarithmically small right side does
not by itself justify a transport derivative or a chain rule for the
limiting moving partition.

There is also an ABSOLUTE-loss version at the same rate, without taking
a square root. For any binary posterior b, conditioning on its output
gives `E(|I-b| | output)=2b(1-b)`. Therefore CGT7 and Jensen yield

\[
 \begin{aligned}
 E|I-b_\ell(t+h,Y_{t,h}+\ell G/\sqrt2)|
       &\le 2c_*^{-1}\mathcal R_\ell(t+h),\\
 E|I-F_\ell(t+h,Y_{t,h})|
       &\le 2c_*^{-1}\mathcal R_\ell(t+h),\\
 E|I-F_\ell(t,X_t)|
       &\le 2^{1+d/2}\mathcal R_\ell(t).
 \end{aligned}                                         \tag{CGT17a}
\]

The triangle inequality gives the L1 counterpart of CGT17 with the
same integrated right side. In particular this common readout can be
used in a terminal log-loss ledger with its actual absolute error,
without a gratuitous square-root loss. This binary linearity was
already used in CPT4; `/root/communication2` pointed out its direct
application to CGT. No additional time normalization is paid.

## CGT5. Any bounded ideal spatial shift has the same paid trace

Let B be an auxiliary shift, on any enlargement of the incoming law,
such that `|B|<=B_0 ell` almost surely. Its law may depend on the
incoming history; the following bound only uses its size. The
observation Gaussian is independent of everything else. The elementary
upper translation inequality is

\[
 g_r(z-b)\le2^{d/2}e^{|b|^2/(2r^2)}g_{\sqrt2r}(z).
                                                        \tag{CGT18}
\]

Indeed its ratio to `g_(sqrt2 r)(z)` is
`2^(d/2) exp(-|z-2b|^2/(4r^2)+|b|^2/(2r^2))`.
Meanwhile CGT4--6 at observation width `2ell` give

\[
 E[g_{2\ell}(y-X_{t+h})\mid\mathcal F_t]
 \ge 2^{-1-d/2}e^{-K^2/4}
                   g_{\sqrt2\ell}(y-Y_{t,h}).
                                                        \tag{CGT19}
\]

Combining CGT18--19 shows, as tagged density measures,

\[
 \operatorname{Law}(I,Y_{t,h}+B+\ell G)
    \le C_{d,K,B_0}\operatorname{Law}(I,X_{t+h}+2\ell G).
                                                        \tag{CGT20}
\]

This notation means domination separately for each label and each
spatial measurable set. It does not compare the physical endpoints
without their Gaussian observations. Hence

\[
 E\operatorname{Var}(I\mid t,Y_{t,h}+B+\ell G)
       \le C\mathcal R_{2\ell}(t+h),                    \tag{CGT21}
\]

and evaluating the SAME posterior `b_(2ell)(t+h,.)` on the ideal
observation has squared error at most that same right side.
Its absolute error is at most twice that right side, by the identical
binary-posterior identity and tagged density domination.
After integration in `[a,b]`, CGT10 applies with `s-log 2`; for large
s this gives the same asymptotic rate and stays in its allowed range
whenever `alpha s<=q`.

For the two guaranteed marks of FSW/RWT, the ideal spatial displacement
relative to the incoming outgoing point is

\[
 B=(h-\tau_1)w_1+(h-\tau_2)w_2.
\]

With `|w_j|<=R/2` it has `|B|<=ell`. Thus the prescribed ideal two-mark
channel acting on ORDINARY incoming occupation has the paid trace
CGT21 without extracting a successful clock window. This conclusion
does not assert that the physical future follows that ideal channel.

For an anticipatorily selected successful start A, one cannot replace
t by A in CGT6 while conditioning on success: the good-event
conditional probability could change. RWT retains its separate value
as a SAME selected actual/ideal population comparison. CGT supplies a
simpler and stronger ordinary-time outgoing trace, not a removal of
every selection in that experiment.

## CGT6. Exact remaining obligation and provenance

CGT pays the ordinary incoming outgoing-position trace and a common
future classifier. It does not lower-bound overlap between the two
incoming colors at the natural scale ell, establish a density for the
unobserved actual endpoint, or permit iteration through Gaussian-copied
sources as though they were actual sources. The estimate uses only the
upper row bound; communication from the lower row remains essential.

The following sources were inspected for scope and provenance:

- OLU, `../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md`,
  frozen `dff516979027fa63cb85d0d789f7e5fd17514f06`, completely read:
  the original-law trace, actual filtration/compactness, and moving
  spatial partition were already established there.
- CGL, `../2026-11-03-window/alternative_coarse_gaussian_density_lindeberg.md`,
  frozen `30ccb3719267ffb6905b01a80228fee0fa2039a1`, and EGR,
  `../2026-11-03-window/root_even_jump_gaussian_information_remainder.md`,
  frozen `4db0612314b36aa0beba4dd8837a298f26f0f699`: Gaussian widening
  and Taylor-error domination are inherited elementary tools; their
  quantitative matrix/Taylor arguments differ from CGT6.
- RWT, `comm_randomized_window_spatial_trace.md`, in particular RWT5
  and RWT7: the selected-window ideal Gaussian lower comparison and
  the exact remaining outgoing-position overlap were already explicit.
- CPT, `defect_copy_posterior_terminal_test_bridge.md`, frozen
  `88679e363b14bef4727aff52625aac92f1186ae0`: posterior test smoothing
  is inherited; CGT13--17 keep its future chronological classifier on
  the unchanged original law.

The substantive additions here are the conditional future-kernel
domination on the tag-retaining filtration, its direct original-time
trace application, the same-future-posterior estimate, and the ordinary
incoming bounded-ideal-shift consequence. None resolves the remaining
cross-color communication problem.
