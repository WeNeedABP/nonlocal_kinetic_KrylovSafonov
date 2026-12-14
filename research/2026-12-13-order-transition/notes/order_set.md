# What changes with the order?

**13 December 2026.** Write $\sigma=2s$ and $R=\Lambda/\lambda$.
Let $\mathcal B(d,\lambda,\Lambda)$ be the set of $s\in(0,1)$
where the original uniform estimate fails. Each $s$ gets its own
permitted exponent and constant. Failure at an order means every
positive exponent fails for that same fixed tuple.

## A fixed example straddling one half

[Theorem 1](../proof/order_transition.pdf) applied to $I=[1/4,2/3]$
gives one $d_0$ and one finite $R_0$ with

$$
 [1/4,2/3]\subset\mathcal B(d,\lambda,\Lambda)
 \quad(d\ge d_0,\ R\ge R_0).
$$

The dimension, lower and upper bounds may all be kept fixed. In
particular $s=1/2$ is an interior point of the failure set for these
choices. A proposed universal positive regime $s>1/2$ is false.
Different orders can use different sequences of kernels and solutions.
All intervals here are inside the open order range in the original
problem.

There is also a useful monotonicity in contrast for these examples.
A counterexample built on the whole space with ratio $R_0$ works for
every ratio at least $R_0$, by the simultaneous space and velocity
rescaling in §7.4 of the proof. This observation uses the global
domain of the examples. It supplies no monotonicity in the order.

## Two distinct boundaries for some fixed parameters

Two earlier restricted theorems of the repository bear on this
interpretation. Neither is a premise of the new counterexamples.

* Near zero, [PPD39](../../2026-12-11-kinetic-continuation/notes/positive_pair_duhamel_linear_sector.md)
  with KOC39 and BFO39 gives the estimate for $0<2s\le c_d/R$.
  See the [written review](../../2026-12-11-kinetic-continuation/audits/positive_pair_review.md).
* Near one, [NTC1–3](../../legacy-root/notes/2026-10-26b/near_local_exact_target_corollary_20261026b.md)
  gives $\bar s(d,\lambda,\Lambda)<1$ with the estimate for
  $\bar s<s<1$. See the
  [near-local chain review](../../legacy-root/notes/2026-10-27a/near_local_chain_fresh_audit_20261027a.md).
  That chain uses a local kinetic regularity result and a separate
  viscosity argument. The threshold is existential.

Combining these recorded results with the example above gives
two distinct boundary points of the failure set. In fact if
$u=\inf\mathcal B$ and $v=\sup\mathcal B$ for any of the displayed
tuples, then

$$
 0< c_d/(2R)\le u\le 1/4 < 1/2 < 2/3\le v\le\bar s<1 .
$$

By definition, failure occurs arbitrarily close to each extremum,
allowing the extremum itself. There are good orders immediately to
the outside of each. This does not assert that the intervening
failure set is connected or decide membership at either extremum.
The numerical endpoints $1/4,2/3$ simply exhibit one choice. The
dimension and contrast thresholds may depend on the chosen interval.
In particular one cannot let the left endpoint of the interval go to
zero keeping the same tuple. At a given interior order, the
[small-contrast result](../../legacy-root/notes/undated/small_contrast_holder.md)
is another reason the ellipticity parameters matter.

## What happens at the endpoints?

The literal problem excludes both $s=0$ and $s=1$. At $s=0$ a
bounded exterior value need not make the tail integrable, since
the radial majorant at infinity becomes $dr/r$. At $s=1$ the
second difference of a generic smooth function has a quadratic
term, and the radial integral near zero can likewise diverge
logarithmically. For instance use a smooth radial function equal
to zero near the origin and one at infinity in the first case,
and a smooth compactly supported function equal to $|v|^2$ near
zero in the second. Evaluate at zero with constant multiplier.
The positive local diffusion theory uses a different operator or
a normalized limit. None of these observations assigns a truth
value to the original estimate at excluded orders.

## What remains

The proof requires $P=1/(2s)$ and a tolerance exponent $a$ with
$P/2<a<\min(P,2P-1)$. The lower constraint pays for long-jump
corrections. The upper one comes from fluctuations due to finer
pulses. They meet at $s=3/4$. This only locates a limitation of
these bounds. A useful next test is whether the correction list
for the perturbed moving lattices can be replaced by a smaller
family of tests, or whether the cost of repeatedly restoring
the targets can be reduced. The current arguments give neither
a high-contrast positive theorem throughout $3/4\le s<1$ nor a
counterexample in that range.

## Source scope

The 13 December deduction about boundary points uses the prior
theorems as recorded at commit `dd8a69443827e8eb0429bc1eb9a0fbe3cad1bb8a`.
The statement and written review of each sector were checked for
scope here. This is not a new audit of their underlying external
sources. The Git blobs are listed for version matching.

| Item | Git blob |
|---|---|
| PPD39 | 8bc9f0da47fb4b849a7bfe3dbdf44d73bc7526cc |
| PPD39 review | 548e7b3a561bf3d7d87edede00e3d15cfa0b3060 |
| NTC | bb2b49a6f8421da2b1f8f40affb84e95fa748009 |
| Near-local review | cbe11c4e743ce0feb0936271858df6a4984d5fdd |
| SH1–6 status version | 7aef75dccbcd68275be69ba320bcf6bf25f04c4b |
