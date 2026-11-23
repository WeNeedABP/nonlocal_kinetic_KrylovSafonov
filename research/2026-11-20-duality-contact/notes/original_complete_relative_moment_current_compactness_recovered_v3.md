# FMC35 — Complete genuine current, recovered version 3

20 November 2026. Author: `/root/original_law`.

**Recovery provenance.** The workspace became unavailable after the
version-2 theorem and its independent review had been completed. The exact
version-2 bytes, previously hashed as
`1d723af2330db2f5f3102094df25ec09816c494b`, were not recoverable from the
author's compacted context. This is a NEW recovery version, not a claim to
have reproduced that hash. It retains the complete published version-1
proof below, obtained exactly from Git blob
`514d085bd9fa9b7d53f58effb5b1b75815b81f8c`, and adds the two version-2
clarifications in F11: predictable source-row disintegration and the true
exit-jump indicator. The original version-2 audit hash
`123ed993e8ce5d7ab4db599f2ffcf941abffba37` records its historical review;
a fresh scoped review of THIS recovered version is requested.

# FMC35 — A complete genuine current from the relative-moment experiments

20 November 2026. Author: `/root/original_law`.
**Compactness and current-identification theorem for the actual compatible
experiments; independent audit requested.** The target remains open.

This supplies the complete-moment passage left conditional in RTM35 R7
and SRM35 U36. It uses their actual finite-stage laws and uniform stopped
budgets. It does not construct a feedback law for an arbitrarily prescribed
discontinuous original row, nor identify a weakly moved source with the
value of that row. The limiting row is obtained from the ACTUAL source-row
occupation and can be random and history dependent.

Exact inputs: RTM35 v4 `5969621aa0537aa79c0c861e09593b4d25d8e413`;
SCR35 v2 `0c6c2769d3110a56bbf0b83ef4a869b6320e3755`;
SRM35 `7733e93c0d5b43fd3f96029f995422e885c72a3d`, with scoped audit
`9d8156df471505d81e8f1ef93800deddb93e614a`.
The construction and source/receiver restoration of those notes are inputs;
the subsequence, complete jump law, and source-row passage below are proved
from explicit uniform bounds instead of postulated separately.

## F1. Fix the physical tests before any native limit

Choose a countable family `psi_j in C_c^infinity(R^(2d))` whose linear
span is dense for compact smooth tests in the graph norm

    ||psi||_* = ||psi||_infinity+||v.grad_x psi||_infinity
                 +||grad_v psi||_infinity+||D_v^2 psi||_infinity. (F1)

One may use a countable dense family on each compact support box and take
their union. It separates Borel probabilities. Choose positive weights
w_j so fast decreasing that the fixed, TIME-INDEPENDENT map

    Psi(a)=(w_j psi_j(a))_(j>=1) in E=ell^2             (F2)

has globally bounded value, material derivative `v.grad_x Psi`, first
velocity derivative, and second velocity derivative, with uniformly
vanishing Hilbert coordinate tails for all four quantities. Compact
support of each test makes its material derivative globally bounded.

A varying native label ell_n is a SEPARATE scalar coordinate. Its
derivatives are not included in an alleged uniform bound for F2. The
full finite-stage penalty may use `(Psi,ell_n)`; the physical family
Psi remains fixed throughout the argument.

Let `m(mu)=integral Psi dmu`. This is a continuous injective map from
probabilities with their weak topology into E. Coordinate convergence
and the uniform value tails prove continuity. Separation proves
injectivity.

## F2. Precisely required actual experiments and uniform estimates

Fix a finite horizon T, a relative cost parameter a>0 and an exponent
`0<p<sigma`. Let kappa_n tend to infinity. Suppose SCR/RTM, or its
signed SRM variant, has supplied actual adapted finite-stage experiments
with:

* a common full stable kinetic center Z_n driven by N_n of intensity
  `lambda_0 dt nu(dw)`, `lambda_0=lambda/2`;
* an actual optimizing probability mu_n(t), physical target H_n(t), and
  actual source rows k_n(t,a,w), all read on their declared legal source
  interval, with `lambda<=k_n<=Lambda` and increment evenness;
* a nonnegative state bound U_n (V_n in RTM, or V_n+J_n in SRM) such that

      integral q(t,a-Z_n(t))dmu_n(a)<=C U_n(t),
      ||m(mu_n(t))-H_n(t)||^2<=C U_n(t)/kappa_n;        (F3)

* for every honest bounded stop before source exit, including its true
  post-jump value,

      E U_n(tau)+E integral_0^tau B_n(s)ds<=Q,
      P(sup_(live s<=T)U_n(s)>M)<=C Q/M,              (F4)

  where Q is independent of n. Here B_n denotes the retained nonnegative
  source birth/cost as needed; the full RTM/SRM gap budgets may also be
  retained. In the signed case the explicit maximal center floor is
  already included in Q, as in SRM U27--U32.

The physical target equation is the ACTUAL one,

    dH_n= A_n dt+integral d_n(w)[N_n-lambda_0 nu dt],
    A_n=integral [v.grad_x Psi+L_(k_n)Psi](a)dmu_n(a),
    d_n(w)=integral[Psi(a+(0,w))-Psi(a)]dmu_n(a).        (F5)

Every target mark is compensated; the center uses its ordinary large
stable jumps, as in RTM. No first center moment is assumed when sigma<=1.

The finite-stage fields may vary with n and their derivatives may grow.
The construction must choose each original classical source box after
the finite kappa_n contact radius and every cutoff transition, preserving
the actual source/certificate errors. F4 must include those errors and
the true original receiver restoration. No uncontrolled Borel exterior
is passed by weak continuity.

## F3. Honest exhaustion of source legality

Here is a concrete sufficient native diagonal. Choose center bounds
R_n and height bounds M_n tending to infinity. At stage n choose the
classical source box large enough that EVERY active point with
`|Z_n|<=R_n` and `U_n<=M_n` is legal, using RTM R13 or SRM U20 and
the actual cutoff order. Stop at the first center or height exit, or at
T, and freeze Z_n,H_n,mu_n afterward at their TRUE post-jump values.
Write this stop as tau_n. Equations and costs are only used up to tau_n.

The fixed stable center tail and F4 give

    P(tau_n<T)<=C Q/M_n+P(sup_(t<=T)|Z_n(t)|>R_n) ->0. (F6)

Thus no artificial boundary equation will survive. The frozen convention
does not replace the exit optimum by a prejump or bounded surrogate.
All instances of mu_n,H_n below may be read as these frozen processes.
The source equation then has the predictable live indicator, which
tends to one in probability and in time measure by F6.

For a genuinely fixed source domain one instead obtains the stopped
current with its real boundary term. The un-stopped conclusion below
uses the explicitly exhausting native domains in F6.

## F4. Physical target path tightness is uniform in the native fields

From F1--F2 and the row bounds,

    ||A_n||<=C,
    ||d_n(w)||<=C min(|w|,1),
    integral ||d_n(w)||^2nu(dw)<=C.                    (F7)

The coordinate tails obey the same inequalities with constants tending
to zero. These estimates are GLOBAL in the selected source probability;
no uniform compact support of its atoms is needed.

The Hilbert martingale isometry and maximal inequality give

    E sup_(t<=T)||H_n(t)||^2<=C_T,
    E sup_(t<=T)||(I-P_j)H_n(t)||^2
          <=C_T[||(I-P_j)H_n(0)||^2+omega_j^2],        (F8)

with omega_j tending to zero. The initial targets are assumed to converge
to m(mu_0) and have the same compact coordinate-tail property; point
entrances satisfy this automatically. Selecting successive projections
with summably small tail probabilities gives compact containment in E.
A norm bound alone would not give Hilbert compactness.

For bounded stopping times, the same drift and isometry bounds yield

    E||H_n(tau+h)-H_n(tau)||^2<=C_T(h+h^2).             (F9)

Consequently the cadlag H_n are tight in D([0,T];E). Their physical
martingales also have uniform fourth moments: bounded d_n and its
uniform L2(nu) norm give a uniform L4 jump integral, so the fourth-
moment martingale inequality applies. This supplies uniform
integrability for the product-martingale passage in F8 below.

The nonnegative mismatch bound and the stopped maximal inequality give

    sup_(t<=T)||m(mu_n(t))-H_n(t)|| ->0 in probability. (F10)

The true exit values are included: stopping F4 at a first U_n crossing
still bounds the maximum of the frozen process, including overshoots.

## F5. Tightness of the genuine probability paths

On a fixed finite strip the transported matrices and their inverses
are bounded. F3 therefore implies

    integral |a|^p dmu_n(t)
              <=C[1+|Z_n(t)|^p+U_n(t)].                (F11)

Combining the fixed center compact containment with F4 shows that,
with arbitrarily high probability, ALL mu_n(t) belong to one set

    K_L={mu probability: integral(1+|a|^2)^(p/2)dmu<=L}. (F12)

K_L is compact in the weak probability topology. Its moment image
m(K_L) is compact, and the continuous injective map m has a continuous,
hence uniformly continuous, inverse there. This is the legitimate
inverse-moment assertion; no inverse on unrestricted unbounded
probabilities is used.

On the event of containment in K_L, a small Hilbert increment of
m(mu_n) gives a small weak-probability increment of mu_n through that
uniform inverse. F9--F10 thus give the Aldous condition for mu_n in
the bounded-Lipschitz metric. Together with F12 this proves tightness
in D([0,T];P(R^(2d))). The finite-stage optimizer continuity supplied
by SCR/RTM makes the prelimit probability paths cadlag.

Take a joint subsequential limit of the center, H_n and mu_n. At all
continuity times, F10 and continuity of m give `m(mu_t)=H_t`.
Cadlag versions extend this to every time. Thus the limiting target
determines ONE genuine probability path, not an unspecified mixture
of representations sharing finitely many moments. If the entrance
target is m(delta_(a_0)), then mu_0=delta_(a_0).

## F6. Compact source-row occupations identify the actual limiting row

Let K be the weak-star compact set of even L-infinity(nu) rows between
lambda and Lambda. L1(nu) is separable, so K is compact metrizable in
that topology. Define the ACTUAL predictable source-row occupation

    Xi_n(dt,da,dk)
       =1_(t<tau_n) dt mu_n(t,da) delta_(k_n(t,a,.))(dk). (F13)

If a finite-stage experiment already has relaxed rows, retain its
actual row control probability in place of the last delta. The same
argument applies. F11--F12 and compactness of K make these random
finite measures tight jointly with the paths. Retain a subsequential
limit Xi. The time/phase marginal is exactly

    Xi(dt,da,K)=dt mu_t(da).                             (F14)

Indeed weak probability-path convergence gives convergence of bounded
continuous time integrals at almost every time, and the missing stopped
time mass tends to zero by F6. Weak-star control convergence is used
only in the row variable, never to evaluate k_n at a moved atom.

For a fixed smooth compact test psi, put

    f_psi(a,k)=v.grad_x psi(a)
                    +(1/2)integral delta_w^2 psi(a)k(w)nu(dw). (F15)

This is bounded and jointly continuous on phase times K. In fact
`a -> delta_w^2 psi(a)` is continuous into L1(nu): its small marks
have the uniform second-derivative majorant and its large marks have
the bounded integrable tail. Pairing with a weak-star row is then
jointly continuous. Therefore the genuine drift integrals
`integral f_psi dXi_n` converge to `integral f_psi dXi`.

Disintegrate Xi over dt mu_t(da), retaining its control history. Its
barycentric row, denoted kbar_t(a,w), remains even and between lambda
and Lambda. One can define it first by its pairings with the countable
dense L1(nu) tests; equivalently use the Radon--Nikodym derivative of
the induced source/mark measure. No point evaluation of an abstract
L-infinity equivalence class is required.

The canonical filtration includes the cumulative control occupation
up to the present time, not its future. The martingale passage below
gives the predictable version of this disintegration. kbar may depend
on that history. It is not asserted to equal a prescribed pointwise
limit of the original coefficients.

## F7. The synchronous jump coefficient really converges

For a probability mu define

    d(mu,w)=integral[Psi(a+(0,w))-Psi(a)]dmu(a).

The map `mu -> d(mu,.)` is continuous from weak probabilities into
`L2(nu;E)`. For each fixed nonzero w, continuity follows from bounded
continuous receiving tests and the uniform Hilbert feature tails.
The common majorant `C min(|w|,1)` then gives the full L2 convergence:
first restrict to a fixed annulus, then remove its small and large
complements. This uses sigma<2 at zero and finite stable mass at
infinity. It uses no density of mu.

Thus the integrated covariance and cross-covariance expressions built
from d_n converge to those of d(mu_t,.). Jumps use the predictable
left version mu_(t-). The almost-everywhere time statement is enough
for their compensators; isolated receiving events are identified by
the joint Poisson martingales in the next section.

## F8. Joint Poisson and product martingales exclude a hidden remainder

Retain N_n jointly on every fixed annulus separated from zero. Those
marginal point-process laws are the same finite Poisson laws, so a
diagonal subsequence retains a consistent full N. The prelimit
compensated counting martingales and bounded exponential counting
martingales pass against bounded continuous functions of past state
and cumulative-control coordinates. Boundary times can first be
chosen from a common dense set of continuity times. F7 and bounded
source tests pay their integrals. Therefore N has the same deterministic
intensity relative to the LIMIT joint filtration, not just in its
unconditional marginal law.

For a physical coordinate psi, let M^psi be the limit target moment
minus its initial value and the drift integral identified in F6.
Passing the coordinate and product martingale identities gives

    <M^psi,M^phi>_t
       =lambda_0 integral_0^t integral
                    d_psi(mu_s,w)d_phi(mu_s,w)nu(dw)ds,

    <M^psi,N^f>_t
       =lambda_0 integral_0^t integral
                    d_psi(mu_s,w)f(w)nu(dw)ds,         (F16)

for every bounded annular mark test f. Here
`N^f=integral f(w)[N-lambda_0 nu dt]`.
The uniform physical fourth moments from F4 and finite Poisson moments
give uniform integrability of the products. Live indicators disappear
by F6. These identities extend to predictable simple multiples of f
by the same past-test argument.

Construct `I^psi=integral d_psi(mu_(s-),w)[N-lambda_0 nu dt]`.
Approximation by predictable annular simple functions and F16 gives
the same bracket for M^psi, I^psi, and their cross bracket. Hence
the square-integrable martingale `M^psi-I^psi` has zero bracket and
is identically zero. In particular there is no unrecorded continuous
martingale or independent jump remainder. Hilbert coordinate-tail
bounds give the corresponding vector statement.

This method identifies the ACTUAL common stochastic integral. It
does not replace a nonlinear jump generator by the generator of an
averaged finite-feature increment.

## F9. Complete current, full original marks, and native label passage

For every physical test in the fixed family, the preceding steps give

    d<mu_t,psi>
       =<mu_t,(v.grad_x+L_(kbar_t))psi>dt
          +integral <mu_(t-),Delta_w psi>
                                  [N-lambda_0 nu dt]. (F17)

Density in the graph norm F1 extends this simultaneously to every
compact smooth phase test: the drift error is uniformly bounded by
that norm, and the stochastic error tends to zero by the full L2
increment bound. Deterministic smooth time dependence follows by
integration by parts. This is the complete genuine kinetic measure
current requested in RTM R7/SRM U36.

At every shared mark, the complete family identifies

    mu_t=(a -> a+(0,w))_#mu_(t-).                       (F18)

After this common translation is removed, the residual source row is
`kbar-lambda_0>=lambda/2` on EVERY mark. No finite full-stable moment
or phase barycenter is inferred from the relative p tightness.

For completeness, on each fixed mark annulus the actual source/receiving
measures converge to

    dt mu_t(da) kbar_t(a,w)nu(dw).                       (F19)

Test this assertion against functions continuous in source and mark;
their L1(nu) row pairings are continuous just as in F15. Exhaustion
gives the consistent full sigma-finite receiving measure. F19 is a
receiving measure, not a replacement for the ordinary occupation.

Suppose the separate native label certificates satisfy

    |G_(k_n)ell_n|<=a_n+epsilon_n B_n,
    Gamma_(k_n)ell_n<=epsilon_n B_n+e_n,
    a_n,epsilon_n,e_n ->0,                             (F20)

including all actual compatible-row/cutoff errors. The same F4 birth
budget gives a vanishing total variation drift and vanishing martingale
supremum for its target. Together with F3 this yields
`sup_t |<mu_n,ell_n>-i| ->0` in probability from entrance i.
The marked source probability
`mu_n(da) delta_(ell_n(t,a))` therefore converges to
`mu_t(da) delta_i`; the label field need not converge as a fixed
function of phase.

On every finite original mark annulus, the actual receiving label is
also i in this marked limit. Indeed its squared error is bounded by
twice the original label jump energy plus twice the finite channel
rate times the source label error. F4 and F20 make both vanish.
This preserves a genuine receiving trace without assigning an
ordinary representative to a singular receiving law.

Any further identification with a common extended native height field
uses the separately proved joint lower-trace/epigraph statements.
Neither a pointwise limiting label function nor overlapping colour
images is manufactured by F17--F20.

## F10. What has been completed

For actual RTM/SRM compatible experiments with fixed physical tests,
uniform stopped budgets, and the explicit exhausting source diagonal,
complete-current compactness is now a consequence of those estimates.
The probability path, source-row occupation, common Poisson noise,
every physical generator, and finite-annulus receiving traces are
identified together. Separate native label coordinates may vary with
the classical stage and still retain their source/receiving purity.

The theorem does not prove feedback existence for an arbitrary original
Borel row, preserve a deterministic Markov coefficient through an
arbitrary native limit, or establish spatial density/communication.
Its limiting row is an actual predictable compatible source row in
the same ellipticity class. The next mathematical obligation is to
use this genuine current and its paid native birth/height structure
to obtain common same-time spatial information; that obligation is
no longer an unproved complete-moment compactness step.

## F11. Recovered version-2 clarifications

### Predictability of the actual source-row disintegration

For every bounded continuous source/control test f, the cumulative process

    X_f(t)=integral_([0,t] x phase x K) f(a,k) Xi(ds,da,dk)

is adapted to the canonical past filtration and Lipschitz in t with
constant at most `||f||_infinity`, because Xi has time marginal dt and
mu_t is a probability. The analogous prelimit cumulatives have the same
bound, so their joint weak limits retain these continuous cumulative
versions. A countable separating family of f identifies Xi. Consequently
Xi is a predictable random measure, rather than an occupation revealed
with its future at time zero.

Use the predictable version mu_(t-) in its time/phase marginal; this
changes no dt integral. For each bounded control test g(k), the signed
measure `integral g(k)Xi(dt,da,dk)` is dominated by
`||g||_infinity dt mu_(t-)(da)`. Its Radon--Nikodym derivative can be
chosen on the predictable sigma field. A countable separating algebra
on the compact metrizable control space K then gives a predictable
conditional probability kernel on K. Its barycentric row is the kbar
used in F15--F20. This argument justifies the predictable disintegration
stated at the end of F6 without evaluating a weak-star row at a moved
source or making the full future occupation part of the filtration.

### The true exit jump is included

At the finite-stage source stop tau_n, the frozen stochastic equation
in F5 is read with

    1_(s<=tau_n) d_n(s,w) [N_n-lambda_0 nu ds].

The process `1_(s<=tau_n)` is predictable: it is adapted and left
continuous as a function of s. Thus the physical jump that FIRST exits
the legal region is included with its actual pre-jump source and true
receiving/updated target value. The drift/source occupation may use
`1_(s<tau_n)` since the two indicators differ on one dt-null time.
All post-exit quantities are then frozen at that true value.

This is the convention already required by F3--F4. It prevents replacing
a genuine jump overshoot by a pre-jump or projected value. Under the
exhaustion F6, these live indicators tend to one in probability and in
ordinary time; their true-exit cost remains in the stopped estimates
before that passage. No optional boundary or row assertion is added.
