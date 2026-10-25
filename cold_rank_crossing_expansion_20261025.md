# Cold rank crossings create outward separated labelled groups

Author: `/root/compactness_rigidity`, 2026-10-25. Author-checked local
algebra and conditional upper-noise estimate. This is a restricted
positive consequence for the unpaid rank-face problem; it does not
bound the total rank-face flux.

## CRC1. Exact crossing algebra

Work in one spatial dimension. Two adjacent spatially ordered groups
have K particles each. At the common rank boundary the incoming
left particle has velocity a, the incoming right particle has velocity b,
and A=a-b>0. Their positions agree at the crossing. Denote the other
left velocities by L and the other right velocities by R. Before and
after the crossing the ordered lists are

    before: (L,a) | (b,R),
    after:  (L,b) | (a,R).

Let u_L,u_R be group mean velocities before the crossing and let
u_L',u_R' be the post-crossing means. Then exactly

\[
 u_L'=u_L-A/K,\qquad u_R'=u_R+A/K,\qquad
 (u_R'-u_L')-(u_R-u_L)=2A/K.                     \tag{CRC1.1}
\]

The group mean positions are continuous at this exchange, since the
exchanged positions coincide. Their velocity separation therefore has
the outward increment 2A/K. This holds without a coldness assumption.

For a group of K velocities let R_group be its centered Euclidean
spread, the square root of the sum of squared deviations from its mean.
Replacing one member b by a=b+A gives the exact relation

\[
 R_{\rm old}^2=R_{\rm new}^2
       +2A(b-u_{\rm new})+(1-1/K)A^2.             \tag{CRC1.2}
\]

This is the relevant replacement formula for the left group; the
right-group version follows with the opposite replacement.

Suppose BOTH post-crossing spreads obey

\[
 R_L',R_R'\le\eta A,\qquad0<\eta\le1/12.
 \tag{CRC1.3}
\]

The anchors b and a belong to their respective post-crossing groups,
so `|u_L'-b|<=eta A` and `|u_R'-a|<=eta A`. Hence

\[
 u_R'-u_L'\ge(1-2\eta)A.                         \tag{CRC1.4}
\]

Every velocity in the left group is within 2eta A of b, and every
velocity in the right group is within 2eta A of a. Thus these two
newly cold groups have outward ordered velocities. Formula CRC1.2
also shows that each incoming spread was at least
`sqrt(1-1/K-2eta) A` whenever that coefficient is positive. The
large spread drop is accompanied by this outward ordering.

## CRC2. Actual noise preserves the separation for a kinetic interval

Assume the crossing is an admissible stopping time of globally defined
actual kinetic paths, with increment-even velocity kernels bounded
above by Lambda |w|^(-1-sigma). Condition on the complete state at the
crossing, including A>0 and CRC1.3. Keep the two post-crossing groups
as FIXED LABELS for this paragraph; do not reselect them by later rank.

For one velocity path, the standard large/small jump decomposition
gives, conditionally at this stopping time,

\[
 P\left(\sup_{0\le t\le h}|V_t-V_0|>z\right)
                   \le C_\sigma\Lambda h z^{-\sigma}.
 \tag{CRC2.1}
\]

For completeness, jumps larger than a fixed fraction of z have
conditional probability at most C Lambda h z^(-sigma). On their
complement, the remaining even compensated jump martingale has
quadratic variation bounded by C Lambda h z^(2-sigma). Doob's
inequality gives the same bound for its maximal excursion. Evenness
removes the truncation drift. The proof applies for every sigma in
(0,2), requires no large-jump first moment, and uses no coefficient
regularity. Apply it to all 2K paths and use a union bound.

With a sufficiently small structural c_sigma, take

\[
 h={c_\sigma\eta^\sigma\over K\Lambda}\,A^\sigma.
 \tag{CRC2.2}
\]

Then, with conditional probability at least 3/4, every labelled
velocity stays within eta A of its initial value throughout [0,h].
On that event every right velocity exceeds every left velocity by
at least `(1-6eta)A>=A/2`. Every right initial position is at least
every left initial position. Consequently for every right label j,
every left label i, and every t in [0,h],

\[
 X_j(t)-X_i(t)\ge X_j(0)-X_i(0)+At/2\ge At/2.
 \tag{CRC2.3}
\]

In particular the separation at time h is a positive structural
multiple of A^(1+sigma), with the displayed K,Lambda,eta dependence.
The same event bound holds for arbitrary predictable coefficients
satisfying the upper assumptions; independence is not needed for the
union bound. A physical-domain application must stop before exit
or separately pay its exit probability. No such boundary localization
is silently included here.

## CRC3. What this does and does not charge

CRC1--2 give a positive dynamical meaning to crossings that make BOTH
adjacent groups cold: they produce two labelled groups that separate
on a kinetic length scale with a fixed conditional probability. This
is more information than a signed log-spread jump alone.

It does not cover every negative total log-spread jump. A single group
can become very cold while the other remains broad. Nor is the region
between the two labelled groups necessarily empty of other particles:
outside labels can enter it. Thus the expansion is not yet a density
drop for the full law, and the resulting events have not been counted
without overlap. No rank-face compensation formula, projected
occupation estimate, or Holder bound follows from this note alone.
