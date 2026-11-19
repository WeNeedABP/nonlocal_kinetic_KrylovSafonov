# Independent audit of the genuine transverse crossing focus

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.
Target: **FCT31 v1**,
`../notes/communication_transverse_crossing_focus.md`,
frozen blob `8c0a78c7f2c8aadba16beb878be3a01b1be78347`.
Verdict: **NO_GAP_FOUND in the actual crossing-law reduction, its
density-exponent obstruction, and the positive interval bound.**
This is not a counterexample to the repository's exact target.

Read the complete candidate, HFP29 v1
(`2dc370a92b11b428d032105262af5e03e1411552`), its audit
(`62bf1e88c345a2e473750cdf2c2c4a60c18257fb`), HFL29 v1
(`3a2b98e3a872ad0347223c5d0ca1443ca5ed1035`), and BCP30 v1
(`bbb9892c9fa91b8730486da840ca9c2b5a4d92d5`). The focusing law's
actual construction is imported at the scope of those complete sources;
the following reconstruction checks the new crossing reduction.

## 1. One fixed row and one fixed retention event suffice

HFP's successful stage event includes a bound on its entire scaled
phase path, not just its endpoint. Retaining the first `n` such events
therefore gives a fixed velocity bound over their union: the stage
velocity scale is `2^(-k)<=1`. The one terminal maximal event on
`[t_n,T]` gives velocity `O(r_n)` and position `O(r_n^(1+sigma))`
throughout that interval. Its conditional probability is at least
`3/4`. Choosing the stage exponent strictly below the prescribed beta
proves all three stated estimates (3)--(4) with constants independent
of `n`. No infinite sequence of successful stages is required.

A single Galilean boost `B>K_*+3` changes the deterministic row by its
standard change of base variables, retaining the same positive lower
bound and even mark multiplier. It makes every selected prehistory
strictly increasing in position, with a fixed positive speed floor.
Since `X_T=Y_T`, its terminal distance from the fixed plane `x=0` is
`O(r_n^(1+sigma))`.

If the crossing is already before `T`, integrating that speed floor
backward from `T` puts it within `O(r_n^(1+sigma))`. If it is after
`T`, the actual constant-row continuation needs a duration
`d_n=K_2 r_n^(1+sigma)`. The conditional probability that its velocity
changes by more than `r_n` is at most

    C lambda d_n r_n^(-sigma)=C lambda K_2 r_n.

This is at most `1/2` for all large `n`. The same positive speed floor
then ensures an actual crossing before `T+d_n`. That small interval
lies inside the terminal `O(r_n^sigma)` focusing layer, so the actual
velocity at the crossing is `B+O(r_n)`. This proves (2).

The event used to define the retained crossing submeasure is the
single event of hitting before fixed `H` while the velocity has stayed
in `[b_-,b_+]` up to that first hit. It is measurable at the genuine
stop, and every successful event just constructed is a subset of it.
It does not depend on `n`; the displayed small rectangles do. Before
the retained hit, monotonicity confines position to `[-BT,0]` and
velocity to the same fixed compact. No new conditional generator is
assigned to this retention.

## 2. The excluded density exponents are precisely the displayed ones

The time--velocity rectangle has side lengths
`O(r_n^(1+sigma))` and `O(r_n)`, hence area `O(r_n^(2+sigma))`.
A finite local `L^p` norm, or weak `L^p` norm for `1<p<infinity`,
would bound its mass by a constant times that area to the power
`1-1/p`. Comparing with `c r_n^beta` gives exactly (11), with strict
inequality. The time marginal analog gives exactly (12). Taking a
smaller beta and then fixing HFP's lower ellipticity constant excludes
each claimed contrast-independent exponent. It does not exclude an
arbitrarily smaller exponent depending on that fixed tuple, and it
does not establish singularity or an atom.

## 3. The complementary interval estimate is genuine but insufficient

On a bounded-velocity retained crossing with
`tau in [a,a+delta]`, the path identity and an `L`-Lipschitz boundary
give `|X_a-gamma(a)|<=(M+L)delta`. Apply BCP's conditional forecast
bound over the deterministic interval from `a-t_*/2` to `a`.
Its forecast radius has a fixed positive lower bound and its initial
radial factor is at most one, uniformly in the actual earlier phase.
This proves the positive interval power in (13), without a density
assumption or a Markov selection. If `M+L=0`, the same positive-radius
estimate followed by the radius tending to zero proves the asserted
zero probability for the spatial level set.

The interval estimate rules out deterministic interior atoms. It does
not bound the crossing measure on arbitrary small Lebesgue sets; that
distinction is essential for pairing against NLC's integrated native
fiber deficits. The candidate retains this limitation correctly.
