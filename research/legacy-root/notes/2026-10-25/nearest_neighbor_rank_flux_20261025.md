# Exact nearest-neighbor rank fluxes

Written 2026-10-25 by `compactness_rigidity`, following the parent's
suggestion to localize auxiliary copies by spatial rank. These are
finite-configuration identities and sign tests. They do not provide a
uniform-in-particle-number kinetic entropy estimate.

## NRF1 — An adjacent crossing mixes an initially coherent local block

At an isolated transverse spatial crossing, suppose the two neighboring
particles have velocities `a>b`, in that spatial order just before crossing.
Let their outer neighbors have velocities `ell` and `r`. With no simultaneous
velocity jump, the spatially ordered local list changes from

\[
 (\ell,a,b,r)\quad\hbox{to}\quad(\ell,b,a,r).
\]

For the sum of squared neighboring velocity gaps, the middle gap is
unchanged and the exact increment is

\[
 \begin{split}
 \Delta E_2
 &=(b-\ell)^2+(r-a)^2-(a-\ell)^2-(r-b)^2\\
 &=2(a-b)(\ell-r). \tag{NRF1.1}
 \end{split}
\]

Thus a locally coherent incoming pair of blocks, `ell` close to a and r
close to b, gives a positive roughness increment of order `(a-b)^2`.
The sign can be negative when the surrounding order reverses.

For every fixed `p>0`, the same calculation with p powers and the
elementary power triangle inequality gives constants `c_p,C_p>0` such that

\[
 \Delta E_p\ge c_p|a-b|^p
                -C_p\{|a-\ell|^p+|b-r|^p\}. \tag{NRF1.2}
\]

For `0<p<=1`, one may take `c_p=2,C_p=2`, using
`|a-b|^p<=|b-ell|^p+|a-ell|^p` and its right-hand analogue. For p above
one, the usual fixed power-triangle constant suffices. Therefore an
unfavorable rearrangement requires pre-existing neighboring velocity
diversity. This is a precise local statement, not a bound on how often
that diversity can be reused in later crossings.

## NRF2 — Logarithmic sliding-block spread has an explicit unsigned face flux

For a block of m consecutive spatial ranks, let its squared velocity
spread be the sum of squared deviations from its mean. Away from the ends
of the rank list, swapping two adjacent ranks changes only two length-m
sliding blocks: one containing a but not b, and the other containing b
but not a. At an end, omit any missing block. Let the fixed `m-1`
velocities in these two blocks have means `mu_L,mu_R` and squared spreads
`S_L^2,S_R^2`. Including one velocity z gives exactly

\[
 B_L(z)^2=S_L^2+\frac{m-1}{m}(z-\mu_L)^2,
 \qquad
 B_R(z)^2=S_R^2+\frac{m-1}{m}(z-\mu_R)^2.
\]

For a regularization epsilon, the sum of block log-spreads changes by

\[
 \begin{split}
 \Delta\mathcal E={}&\log(\epsilon^2+B_L(b)^2)
                 +\log(\epsilon^2+B_R(a)^2)\\
                  &-\log(\epsilon^2+B_L(a)^2)
                 -\log(\epsilon^2+B_R(b)^2). \tag{NRF2.1}
 \end{split}
\]

Both signs occur. For m=2, taking the left outer velocity equal to a and
the right outer velocity equal to b gives a positive increment; reversing
those outer values gives a negative increment. A monotonicity claim for
this raw local-block entropy would therefore be false.

Between rank switches and velocity jumps, a block's velocities are constant
under kinetic transport, so its velocity-only spread has no transport
derivative. The entire transport contribution to this rank-selected
quantity is its rearrangement flux (NRF2.1). Velocity-jump generators act
on the currently selected blocks. Endpoint inverse-spread bounds for such
blocks do not follow from unconditional terminal velocity Frostman bounds:
their selection by spatial rank is correlated with the velocities.

## NRF3 — A level-set interpretation identifies creation and annihilation

For a fixed velocity level z, mark each spatial rank by the bit
`1_{v>z}`. When a>b and z lies strictly between b and a, the adjacent
crossing is exactly the binary exchange `10 -> 01`; otherwise those two
bits do not change. The outer bits determine its interface-count change:

* `1100 -> 1010` creates two interfaces.
* `0101 -> 0011` annihilates two interfaces.
* Equal outer bits give zero net change.

Integrating these binary counts over z reproduces the exact neighboring
total-variation increment

\[
 \Delta E_1
 =2\operatorname{sgn}(\ell-r)
       |(b,a)\cap(\min\{\ell,r\},\max\{\ell,r\})|. \tag{NRF3.1}
\]

In particular, annihilation requires a pre-existing alternating pattern.
This is consistent with the proposed mechanism that outgoing velocity
branches create local mixing while later rank sorting can remove it.
The formula itself does not bound the cumulative annihilation count,
which may reuse many short-scale interfaces.

The pathwise statements above are asserted at isolated transverse crossings
without simultaneous velocity jumps, or for a finite regularized list of
such events. Passing to infinite-activity paths and a particle-number limit
requires a justified trace/entropy argument. No such limit is claimed here.

## Remaining positive target

A useful continuation would bound the unfavorable local rearrangements by
actual collision-created diversity or by a decrease of a spatial-spacing
entropy, with a constant sublinear in the number of rank samples. The
unconditional multi-copy budget in `normalized_multicopy_rank_20261025.md`
does not supply this: its auxiliary copies are not selected at nearby
positions. Conversely, selecting nearest spatial neighbors loses the
independent inverse-moment estimate used in that note. These two exact
interfaces make the missing conditional localization explicit.

Status: author-checked finite-configuration identities and sign diagnostics.
No target resolution or multiscale entropy closure is asserted.
