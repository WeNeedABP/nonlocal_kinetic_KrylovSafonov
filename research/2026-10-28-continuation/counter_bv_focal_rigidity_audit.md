# Independent audit: BV focal rigidity

Date: 2026-10-28. Auditor: `/root/counterprobe/focal_audit`.

Audited source: `counter_bv_focal_rigidity.md`, Git blob
`775a04e4550b65c10e010bb23cd901c08bf592b7`.

**Verdict: the auxiliary statements FCR-D and FCR-A are valid under the
source's revised, explicit common-filtration hypotheses.** The argument
does not prove unrestricted kinetic Hölder regularity, exclude arbitrary
Borel spatial labels, or establish endpoint densities. The source preserves
these limitations. The reconstruction below verifies the actual
semimartingale characteristics and does not rely on a forward-equation
replacement for the actual law.

An earlier local version left the filtration convention implicit and used
full selected-skeleton conditioning. The author revised the source during
this audit. This verdict concerns the displayed blob, which explicitly
requires zero complete predictable drift in the same filtration and uses
a conditional union bound under the changed law. The filtration convention
is a substantive hypothesis, not merely a cosmetic choice.

## A1. Inputs and hypotheses retained

The process is an existing conservative càdlàg kinetic semimartingale with
`dX=V dt`, no continuous velocity local-martingale part, complete velocity
characteristic `B^h=0` for `h(w)=w 1_{|w|<=1}`, and predictable even density
`K_t(w)` bounded between the stated positive stable densities, with
`0<sigma<2`. The filtration carrying these characteristics also carries
the proposed focal clock. Usual semimartingale filtration conventions are
understood. Initial moment bounds, initial densities, uniqueness and a
Markov property are not added.

For deterministic matrix rigidity, retain deterministic càdlàg BV `C`,
absence of deterministic-time jumps of `Y=X+CV`, and `B_Y^h=0` in this
same filtration. For the adapted scalar result, retain continuous adapted
real BV `c` and same-filtration `B_Y^h=0`. An adapted continuous process is
predictable. Random BV norms and velocity sizes can be localized.

For comparison I read the following files at ancestor commit
`f0facf83758920f6cf2fb3cba366c25200ba59b2` through the GitHub connector:

- `research/2026-10-28-window/label_rigidity_monotone_graph_exclusion.md`,
  especially MGE2--4;
- `research/2026-10-28-window/tagged_full_support_dense_covariance_degeneracy.md`,
  especially TFS2;
- `research/2026-10-28-window/entropy_approximation_original_jump_skeleton.md`,
  especially OJS1.

OJS1's product-martingale proof is compatible with this setting: deterministic
selected intensity gives future-Poisson independence, selected and residual
jumps are disjoint, and the residual martingales have no continuous
martingale part that could contribute cross variation. Nevertheless, the
revised FCR proof needs no full-skeleton enlargement lemma. Its simpler
one-jump argument can be checked directly as follows.

## A2. Independent reconstruction of deterministic hyperplane avoidance

Fix deterministic `t>0`, unit `e`, and scalar `a`. Take `0<delta<t`,
`s=t-delta`, `A=delta^(1/sigma)`, and fix `0<eta<1/8`. Choose the
`F_s`-measurable sign `q` with `q(e.V_s-a)>=0`.

Choose a fixed positive multiple of the stable lower density on
`B(Ae,eta A)` and `B(-Ae,eta A)`, zero elsewhere, as the even finite
channel `J`. Independently marking the actual jumps gives selected and
residual compensators `J(w)dw dr` and `[K_r(w)-J(w)]dw dr`. Work in the
progressively marked filtration. Any resulting bound conditional on that
filtration's time-s information implies the same bound for the original
`F_s` by conditional expectation.

The selected compensator is deterministic on `[s,t]`; the finite-point-
process exponential martingales give the Poisson conditional Laplace
functional and independence of selected future increments from time-s
information. This is stronger than merely a statement about the expected
number of jumps, but it follows from the compensator in the full current
filtration. It does not assert independence of the residual motion.

For `epsilon<eta`, the selected support lies outside `|w|<=epsilon A`.
Let `R` count residual jumps larger than `epsilon A`. Its rate satisfies

    ell_r <= C Lambda (epsilon A)^(-sigma).

The stochastic exponential

    D_u = exp(integral_s^u ell_r dr) 1_{R((s,u])=0}

is a local martingale and is bounded on `[s,t]` by
`L=exp(C Lambda epsilon^(-sigma))`, so it is a true martingale with
`E[D_t|F_s]=1`. Define `Q` by `dQ=D_t dP`. Multiplying compensated
selected and small-residual integrals by `D` introduces no jump cross
variation, because these categories are disjoint from `R`. Thus their
compensators remain unchanged under `Q`; `R` is absent. This argument
uses only absolute continuity `Q<<P`, not equivalence.

The removed compensator is even. Its symmetric-truncation drift correction
is zero: integration is over an annulus separated from zero, and `h`
is bounded and odd. Under `Q` we therefore have the actual decomposition

    V_u - V_s = sum_{selected s<r<=u} w_r + M_u,
    M_s=0,

where `M` is a square-integrable small-residual martingale. The selected
sum has zero compensator because `J` is finite, even, and bounded in mark
size. Conditional on `F_s`,

    E_Q[|M_t|^2 | F_s]
        <= C Lambda delta (epsilon A)^(2-sigma)
        = C Lambda epsilon^(2-sigma) A^2.

This estimate concerns the increments `M`, so no moment of `V_s` is
required. Conditional Doob gives

    Q(sup_{s<=u<=t}|M_u|>A/4 | F_s)
        <= C Lambda epsilon^(2-sigma).

Let `E` require exactly one selected mark, in `B(qAe,eta A)`, and no
other selected mark. Scaling and symmetry give
`Q(E|F_s)=q_E>0`, independent of `epsilon`, `delta`, `V_s` and the
realized predictable kernel. Select `epsilon` so that the preceding
failure probability is at most `q_E/2`. The conditional union bound
under `Q`, with no independence assumption, yields

    Q(E and sup|M|<=A/4 | F_s) >= q_E/2.

On this event,

    q(e.V_t-a) >= (1-eta-1/4)A >= 5A/8.

Since `D_t<=L` and its conditional mean is one,
`P(e.V_t != a | F_s)>=q_E/(2L)=:p>0`, uniformly in `delta`.
The fact that `L` becomes large when `epsilon` is reduced does not
break the argument: `epsilon` is fixed once, and only positivity of `p`
is needed. Crucially the union bound is performed under `Q`, where the
selected-event probability does not deteriorate with `epsilon`.

The time marginal of the original compensator is absolutely continuous.
Counting jumps exceeding `1/n` shows `Delta V_t=0` almost surely at
every fixed `t`; taking the countable union over `n` removes the size
restriction. Thus `V_t=V_{t-}` is `F_{t-}`-measurable up to completion.
For deterministic `delta_n` decreasing to zero, upward conditional
convergence gives

    P(e.V_t=a | F_{t-delta_n}) -> 1_{e.V_t=a}.

The uniform upper bound `1-p` forces `P(e.V_t=a)=0`. In particular
`P(V_t=0)=0` for each deterministic positive time and Fubini gives
`integral_0^T 1_{V_t=0}dt=0` almost surely. These are deterministic-time
and physical-time occupation conclusions. They do not assert avoidance
at arbitrary random times.

## A3. Exact transformed characteristic, including singular matrices

For continuous predictable matrix BV `C`, integration by parts gives

    dY = C dV + V dt + (dC)V.

There is no continuous quadratic-covariation term and no jump product,
because `C` is continuous FV. The last integral may use `V_-`: each
sample path of `V` has only countably many jumps and `dC` has no atoms.
The process

    F_t = integral_0^t V_r dr + integral_0^t (dC_r)V_r

is adapted continuous FV, hence predictable. Its finite variation follows
after localizing the pathwise supremum of `V` and the variation of `C`.

The characteristic transformation contributes

    integral [h(C_t w)-C_t h(w)] K_t(w)dw dt.

For `||C||<=R`, this integrand vanishes on
`|w|<=min(1,1/R)` (interpret `1/R` suitably when `R=0`). On the remaining
bounded annulus it is bounded by `1+R`; for `|w|>1` it is bounded by one.
The stable upper bound therefore makes it absolutely integrable. It is
odd, and `K_t` is even, so the integral is exactly zero. This proof does
not use invertibility of `C` or the generally unavailable first moment
of the large-jump distribution.

Thus `B_Y^h=F` in the given filtration, and `B_Y^h=0` implies `F=0`
indistinguishably. A smaller natural filtration for `Y` is not interchangeable
with this one: predictable characteristics can change upon filtration
reduction, so a projected zero drift would not justify this identity.

Minor precision: the transformed jump compensator should be understood
on the nonzero mark space,

    nu_Y(dt,B) = dt integral 1_{C_t w in B} K_t(w)dw,
    B subset R^d\{0}.

A literal unrestricted push-forward would put spurious mass at zero when
`C_t=0`. The standard nonzero-mark convention removes that issue and
does not alter the characteristic calculation since `h(0)=0`.

## A4. Deterministic matrix rigidity

For any fixed positive jump time of deterministic `C`, the original
velocity has no jump almost surely and
`Delta Y_t=(Delta C_t)V_t`. If `Delta C_t` is nonzero, choose a nonzero
deterministic row and apply A2 with threshold zero. This gives
`P(Delta Y_t=0)=0`, contradicting the assumed absence of deterministic-
time jumps of `Y`. Consequently all positive-time jumps of `C` vanish.

On an arbitrary compact interior interval let
`mu=dt+sum_{j,k}|dC_jk|` and `Id dt+dC=H(t)mu(dt)`. A3 and uniqueness
of finite signed measures give, pathwise,
`H(t)V_t=0` for `mu`-almost every `t`. Fubini applies because `mu` is a
deterministic finite measure. At each deterministic `t` with `H(t)!=0`,
a nonzero row and A2 instead give `P(H(t)V_t=0)=0`. Integrating these
probabilities proves `H=0` `mu`-almost everywhere. Hence

    dC=-Id dt,     C(t)=C(0)-t Id.

No simultaneous almost-sure hyperplane avoidance for all times is used.
Right continuity at zero identifies the integration constant as `C(0)`.
If the no-deterministic-time-jump assumption includes `T`, the same jump
argument excludes a terminal jump, so the affine formula extends to both
endpoints. Otherwise state the formula and root count on `(0,T)` only.
This clarifies the source's sentence that endpoint values are immaterial.

The determinant is a nonzero degree-d polynomial in `t`, with leading
coefficient `(-1)^d`; it has at most `d` distinct real zeros. If
`C(t_1)=C(t_2)=0`, subtracting the affine identities gives `t_1=t_2`.
This proves FCR-D with its retained hypotheses.

## A5. Adapted scalar BV clocks and their zero level set

With `C=c Id`, A3 gives the pathwise vector-measure identity

    V_t(dt+dc_t)=0.

Decompose `dc=c'_ac dt+dc_s`. Its absolutely continuous part is
`V_t(1+c'_ac(t))=0` almost everywhere. The occupation conclusion in A2
implies `c'_ac=-1` almost everywhere, almost surely. Its singular part
is `V_t dc_s(t)=0`. Writing `dc_s=theta |dc_s|` with
`theta in {-1,1}` almost everywhere proves
`V_t=0` for `|dc_s|`-almost every `t`. This is the measure-theoretic
meaning of “carried by the zero set”; no topological support assertion
is required.

A BV real function is differentiable almost everywhere, with derivative
equal almost everywhere to its absolutely continuous derivative. At
almost every point of any fixed level set, that set also has Lebesgue
density one. A nonzero derivative at such a point would prevent other
nearby points from having the same value, contradicting density one.
Thus its derivative is zero almost everywhere on the level set. Apply
this pathwise to `{c=0}` and combine with `c'_ac=-1` to obtain
`Lebesgue{c=0}=0`. This proves FCR-A.

The conclusion does not make adapted `c` affine. Singular variation
carried by the random velocity-zero set remains an allowed possibility;
the proof neither constructs such variation nor excludes it. Scalarity
is essential to this deduction: for an adapted matrix measure,
annihilating the current velocity does not force the matrix to vanish.

## A6. Exact scope and suggested presentation refinements

No fatal gap remains in the revised auxiliary proof. Three small wording
refinements would make its scope maximally explicit:

1. Read every use of “projected law is driftless” as the already stated
   same-filtration characteristic condition. Do not infer it merely from
   a marginal forward equation or a martingale problem in `Y`'s smaller
   natural filtration.
2. Define the pushed-forward jump measure on nonzero marks, including
   when `C=0`.
3. Either include `T` explicitly in the no-deterministic-time-jump
   assumption and extend the affine formula there, or restrict the root
   count to the open time interval. Under the ordinary reading on
   `[0,T]`, the stronger endpoint extension follows as above.

FCR-D rules out deterministic BV repeated focus preserving this exact
driftless mechanism. FCR-A rules out a positive-measure zero set of an
adapted continuous scalar BV clock under the same mechanism. Neither
statement excludes recovery of a spatial label while `C` is nonzero,
arbitrary Borel carriers, non-BV transformations, jump-correlated clock
changes, or constructions paying an additional projected drift.
Accordingly these results provide an audited obstruction to one focal
route, not a solution of the unrestricted Hölder target.
