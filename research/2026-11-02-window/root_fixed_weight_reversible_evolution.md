# Actual weighted reversible evolution, smoothing, and local extension

Date: 2026-11-02. Author: `/root`.
Status: new candidate, independent audit requested. This supplies the
evolution interface for RWS/WRP in a proper detailed-balance class.
It does not impose that extra hypothesis on the unrestricted target.

## RWE1. Precise proper class and normalization

Let `K(t,x,v,v')` have the target's stable bounds and increment evenness.
Assume in addition that ONE positive Borel function `omega(v)`,
independent of time and position, satisfies

    omega(v)K(t,x,v,v')=omega(v')K(t,x,v',v).          (RWE1)

In a local equation this identity is initially required when both
velocity bases are in the equation ball. Its conductance is
`J(t,x,v,v')=omega(v)K(t,x,v,v')`. Fixing one typical reference velocity
and dividing the weight by its value there gives, on that ball,

    lambda/Lambda<=omega(v)<=Lambda/lambda

almost everywhere. This follows by taking the ratio in RWE1 and using
the two original stable bounds. Null representatives are immaterial
to the weak construction; classical equation exceptions are paid by
the absolutely continuous laws described below. The global construction
first assumes a global weight between two fixed positive bounds.

Write `dmu=omega(v)dx dv`. The collision operator is symmetric in
`L2(dmu)`, and transport is antisymmetric there because the weight is
independent of `t,x`. More explicitly,

    int omega f L_K g dx dv
      =-1/2 int J(t,x,v,v')[f(v')-f(v)][g(v')-g(v)] dx dv dv'.

Its quadratic form is uniformly comparable to the usual homogeneous
`H^s_v` seminorm, `sigma=2s`. The source in the weighted equation
`T(omega f)=L_J f` is consequently in `L2_(t,x)H^(-s)_v` whenever
the energy is finite. RWS therefore applies to this full reversible
class, including `K=B(v)J0(t,x,w)` with arbitrary joint dependence of
the even profile `J0` on `(t,x,w)`. Factorization into `A(t,x)j(w)`
is unnecessary.

## RWE2. Finite-jump evolutions are actual and preserve the weighted measure

For `epsilon>0` retain exactly the original increments `|w|>epsilon`.
The total proposal rate is finite and uniformly bounded in phase by
`C epsilon^(-sigma)`. Uniformization with that fixed proposal density
and Borel acceptance constructs an actual time-inhomogeneous piecewise
deterministic process: free transport between proposals, and the original
accepted velocity mark at each proposal. No regularity of the row is
needed for this finite recursion.

The truncated conductance remains symmetric; the truncated row remains
increment even. Its bounded collision operator is dissipative in every
`Lq(dmu)`, preserves constants and preserves `mu`. Combined with the
free-transport isometries, its bounded-perturbation evolution is positive,
conservative and contractive in `Lq(dmu)`, `1<=q<=infinity`. It agrees
with the actual finite-jump transition evolution and its forward dual.
Time-dependent coefficients may be approximated in their bounded
integral equation, so no differentiability in time is involved.

For an initial `u0 in L2(dmu)`, the forward density evolution satisfies
the exact energy identity (with either transport sign)

    ||u_epsilon(t)||_(L2mu)^2
       +int_s^t int J 1_(|v'-v|>epsilon)
                         |u_epsilon(v')-u_epsilon(v)|^2
                      dx dv dv' dr
        =||u0||_(L2mu)^2.                            (RWE2)

The velocity first moment need not be finite. One can justify the
transport cancellation with a fixed velocity cutoff, then remove a
spatial cutoff, then remove the velocity cutoff in the collision
quadratic form. Equivalently use the exact transport isometries in
the bounded-perturbation equation.

## RWE3. Passage to the full energy equation

Extract a weak `L2` limit of `u_epsilon` on finite time intervals.
For every fixed `delta>0`, the truncated energy with `|w|>delta` is
bounded by RWE2 once `epsilon<delta`. Weak lower semicontinuity and
then monotone convergence as `delta` decreases to zero put the limit
`u` in `L2_(t,x)H^s_v`, with the full energy inequality.

To pass the equation, split its bilinear collision form at `delta`.
On `|w|>delta`, its fixed-coefficient operator is bounded in `L2mu`,
so weak convergence suffices. On `epsilon<|w|<delta`, Cauchy--Schwarz
with RWE2 and the smooth test's difference gives an error at most

    C delta^(1-s) ||u0||_2 ||test||_(fixed smooth norm),

which tends to zero. This proves the original full weak equation and
its initial distributional trace. It does not assert a full `H^s`
bound on each truncated solution: such a bound would be false for
the finite-jump process. Only the limit and each fixed larger band
are used here.

The time traces used in this passage are not supplied by weak space-time
convergence alone. For each compact smooth phase test, the transport
term has a uniform integral bound and the collision term has a uniform
square-integrable dual bound. Its scalar pairing with `u_epsilon(t)`
is therefore equicontinuous. A countable dense family of tests and the
uniform `L2` bound give pointwise weak `L2` traces along a common
subsequence, including the initial trace. This also passes each
per-time energy upper bound used to obtain strong initial continuity.

Positivity and all `Lq` contractions pass by weak lower semicontinuity
and duality, first for bounded finite-mass initial data and then by
density. Conservativity follows either by the actual-law passage in
RWE6 or by transport/collision cutoffs with the stable upper tails;
there is no explosion on a finite horizon. For estimates below,
sub-Markov contraction alone would already suffice.

## RWE4. Energy uniqueness and renormalization at rough coefficients

The full weak energy equation has an exact energy identity and is
unique among solutions with the strong initial `L2mu` trace. Here
is the regularization argument including the rough weight.

Mollify in time and position ONLY. This commutes with
`T(omega f)` because the weight depends only on velocity. If
`F=L_J f`, the mollified equation can be written

    T(omega f_delta)=L_J f_delta+R_delta,
    ||R_delta||_(L2 H(-s))-->0.                     (RWE3)

Indeed `F_delta->F` in that space, `f_delta->f` in `L2 H^s`, and
the measurable family `L_J` is uniformly bounded from `H^s` to
`H^(-s)`. No coefficient commutator estimate requiring continuity
is used. Multiplication by a fixed compact smooth phase test and
then the cutoff order from RWE2 justifies testing with `f_delta`.
The error tends to zero by duality. Passing to the limit gives
the energy identity locally in time. The energy inequality from
RWE2 plus the weak initial trace gives the strong initial trace;
the identity then gives strong `L2` continuity and uniqueness.

Uniqueness also holds for a bounded-energy solution with only a WEAK
initial `L2` trace, which is useful when initial densities vary along
the cutoff sequence. Pair it with the already constructed backward
adjoint energy solution with a fixed smooth terminal datum. Mollifying
both in time and position as above gives the bilinear identity; the
two collision forms cancel by symmetry and the transport terms cancel
by antisymmetry. At the initial endpoint the adjoint has a strong
`L2` trace, so the candidate's weak trace suffices to pass their pairing.
At the final endpoint the fixed terminal datum identifies the solution.
Density of terminal tests proves uniqueness. This argument does not
infer strong initial convergence from an upper bound on the norms of
varying initial densities.

The same procedure proves the renormalized identity for a bounded
solution and a fixed `C2` function `beta` with bounded first and
second derivatives. Its exact defect is

    omega T beta(f)=L_J beta(f)+D_beta(f),

    D_beta(f)(v)=int J(v,v')
       {beta'(f(v))[f(v')-f(v)]
                          -[beta(f(v'))-beta(f(v))]}dv'.       (RWE4)

For concave `beta` this defect is nonnegative. Its absolute value
is bounded by a fixed multiple of the energy integrand. Strong
`H^s` convergence of the mollifications and the difference-quotient
formula justify the passage in that integrand. The error term is
tested against `beta'(f_delta)` times a compact phase test; its
`H^s` norm is bounded for this FIXED beta. Thus this argument also
applies to each fixed logarithmic renormalization used in WRP before
its separate parameter limit.

The construction, uniqueness and strong continuity give the composition
law for the full evolution. The time-reversed adjoint has the reversed
transport sign, the same time-independent weight, and the same energy
structure. All the hypotheses used conditionally in RWS5 are now paid
for this full global reversible class.

## RWE5. Quantitative kernel bounds

Apply RWS2 to a time cutoff of the full weak solution. The form bound
in RWE1 supplies its `H^(-s)` source. The energy and `Lq` contraction
then give the RWS interpolation iteration. For some finite structural
`Gamma` and `C`, and `0<t-s<=1`,

    ||U(t,s)||_(L2mu->Linf)<=C(t-s)^(-Gamma),
    ||U(t,s)||_(L1mu->Linf)<=C(t-s)^(-2 Gamma).       (RWE5)

These powers are not claimed sharp. Positivity gives measurable
transition densities relative to `mu`, bounded by the second estimate
for almost every starting point. The adjoint density evolution obeys
the same estimates. One may use absolutely continuous initial laws
throughout; pointwise starting values of a classical solution can
subsequently be obtained by its continuity. No exceptional-point
strong Markov assertion is needed for that use.

## RWE6. The limiting evolution has an actual original-row path law

Start with a bounded compactly supported initial density relative to
`mu`. The finite-jump laws in RWE2 have the original increment-even
stable upper estimates, uniformly in their cutoff. The velocity
maximal and Aldous bounds, together with `X'=+/-V`, give tightness
of the actual path laws. Limits retain continuous integrated position
and cadlag velocity. The first position moment is unnecessary; a
fixed moment exponent below `sigma` pays tails on finite horizons.

There is a real measurable-coefficient interface here. For each
finite cutoff, every deterministic-time density is at most the initial
`Linf(mu)` bound, by RWE2. Thus all occupation measures on compact
time/phase regions are uniformly dominated by `dt dmu`. The same
domination passes to a path-law limit. For a smooth compact phase
test, its original generator is a bounded measurable function after
localization, and the cutoff generator converges uniformly by the
even-row `O(epsilon^(2-sigma))` second-difference estimate. Approximate
that bounded measurable generator in `L1(dt dmu)` by continuous
functions. The uniform occupation domination pays the approximation
for both the approximants and the limit, also with bounded past tests.
The continuous approximations pass under path convergence. This
identifies the ORIGINAL measurable-row martingale problem.

The one-time densities solve the weak forward equation, so uniqueness
in RWE4 identifies them with the evolution already constructed. Mixtures
and approximation extend the actual realization to integrable initial
densities. This is a proof for the chosen actual evolution; it does
not infer a conditional receiving trace from an abstract measure
solution or replace a source-Palm continuation by a different law.

If deterministic-time Markov consistency is desired, retain a bounded
continuous past cylinder test in the finite-cutoff construction. At
the last time of that test its weighted initial density is bounded by
a constant times the full density and has a uniform `L2` bound. The
finite-cutoff future has the same energy bound from that deterministic
time. Passing it exactly as in RWE3 puts the weighted future in the
energy class with its weak initial trace. The preceding adjoint-duality
uniqueness identifies it with `U` applied to that weighted initial
density, even if the cutoff initial densities converge only weakly.
Induction over cylinder times gives
the usual conditional transitions for the limit. This argument pays
the energy-class requirement for the weighted future; it does not
appeal merely to uniqueness among arbitrary distributional measures.
It is a deterministic-time assertion and makes no source-Palm strong
Markov claim on exceptional phase states.

## RWE7. Killing and classical local comparison

Finite-cutoff paths may be killed on leaving a buffered space/velocity
domain. Their killed laws are dominated by their full laws, are
sub-Markov, and satisfy the energy inequality with an additional
nonnegative outgoing boundary loss. A weak killed-law limit therefore
has the original local equation, the local energy bound, and density
domination by the full evolution. In particular it inherits RWE5.
Generic buffered radii, or retention of the actual exit variable in
the stopped path limit, avoid an assertion that every exit functional
is continuous under Skorokhod convergence.

The overlap argument need not assume boundary-trace uniqueness or a
global energy restart theorem for the killed problem. Use bounded
absolutely continuous initial probability laws throughout. Each killed
limit has finite energy from its own initial `L2` datum, and domination
by RWE5 gives a UNIFORM bound after any positive age, independent of
that initial norm. A time-buffered local `p^2` energy test then gives
uniform interior energy: the collision cutoff identity is

    (p'-p)(p' chi'^2-p chi^2)
        =(p'chi'-p chi)^2-p'p(chi'-chi)^2.

The error is bounded by the squared density bound times the smooth
cutoff's stable energy; the transport and time-cutoff errors have the
same finite local budget. This supplies precisely the interior energy
and compactness used by WRP, without a killed semigroup boundary theorem.

For a bounded classical local solution use absolutely continuous
initial laws supported in a small interior box. Their finite-cutoff
laws pay all joint Lebesgue-null equation/source sets by the density
domination. On each compact stopped equation region, removal of
`|w|<epsilon` costs at most the solution's OWN finite Hessian bound
times `C epsilon^(2-sigma)`, which tends to zero. Optional comparison
therefore passes to the original stopped equation with its actual
bounded source and exterior values. Exit contributions may be bounded
by those exterior values; no limiting continuity of an arbitrary
exterior datum is necessary. Shrinking the initial density support
then recovers the interior classical value by continuity.

This also explains why the quantitative smoothing need not hold for
the finite-jump approximants themselves. It is proved for their full
energy limit, while the original classical identity is passed using
its individual compact Hessian and the actual occupation bounds.

## RWE8. A global even reversible extension of local rows

This pays a local-to-global coefficient issue for the target's convex
velocity ball. Fix `(t,x)` in the equation base and write

    kappa(v,w)=omega(v)K(v,v+w),  v in B1.

Increment evenness and detailed balance imply

    kappa(v,w)=kappa(v+w,w)

whenever both bases are in `B1`. For each `w!=0` consider the countable
orbit `v+Z w`. If it meets `B1`, define the extension at `(v,w)` by
the original value at any orbit point in `B1`. These values agree:
between two integer orbit points in the convex ball every intervening
integer point is also in that ball, and the displayed identity can
be iterated. A least-absolute-integer selector, with a fixed tie rule,
makes this extension measurable. If the orbit misses `B1`, use one
fixed even stable baseline conductance.

The orbits for `w` and `-w` are identical. Their selected inside
representatives may differ, but the agreed orbit value and original
evenness show that the extension is even. The orbit of `v+w` is also
the same, so the extended conductance is symmetric in the two velocity
endpoints. It preserves EVERY original row whose base lies in `B1`.

Extend the normalized weight by one outside the ball. The conductance
bounds inside were `lambda omega(v)nu(w)` and
`Lambda omega(v)nu(w)`, so the extension and the new row obtained by
division by the extended weight retain stable comparability, with
constants depending only on the original `lambda,Lambda`. Outside
the needed time/position region use the fixed baseline conductance.
It is still symmetric and row-even for the same fixed weight.

For almost-everywhere coefficient formulations, impose the orbit
identities on their common full-measure countable-shift invariant
set and use the baseline on its invariant complement. Fubini and
translation invariance preserve the null nature of this repair.
This changes no stopped weak equation. For the target's pointwise
classical coefficients, the original inside rows are simply retained.

## RWE9. Remaining proof duties and exact scope

RWE supplies the actual weighted evolution and the assumptions of
RWS5; WRP still requires independent scrutiny of its killed-density
compactness, positivity and uniform-overlap argument. The final
interior Holder conclusion also uses the already separately audited
ASH exterior-tail iteration, with this proper class preserved by
the target's Galilean translations and kinetic dilations.

A fixed reversible velocity weight is an ADDITIONAL structural
hypothesis. It does not follow from increment evenness. Neither this
note nor the broader symmetric-conductance energy method settles
the arbitrary-row target.
