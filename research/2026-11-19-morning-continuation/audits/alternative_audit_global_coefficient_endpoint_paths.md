# Independent audit of global coefficient coercivity and endpoint paths

Date: 2026-11-19 UTC. Auditor: `/root/alternative`.
Frozen source: GCE32 version 1,
`../notes/receiving_global_coefficient_coercivity_and_endpoint_paths.md`,
Git blob `d1f127a5dba55df27e3a6bbef390a25aa3a5551b`.
Verdict: **NO_GAP_FOUND in the stated coefficient-only auxiliary scope.**
The infinite physical-mark diagonal and actual native signed covariance
current are not controlled by these inequalities.

## What was independently checked

I read the complete frozen note. Before seeing its proof, I independently
derived the uniform global symmetric coefficient lower bound using RPI32's
one-sided remainder and the density part of CPE32's Hessian. The written
GCE32 proof gives a direct quantitative version of the same mechanism.
I also read the complete HFA and HHC sources, blobs
`c925537ab77f4b2a0c4c42ca44f89dcf37324e93` and
`91d0e17d7e2a61655f7f81243d59059d028f830a`. The bounded-factor theorem
is established prior work, as the note states.

The Hessian matrix in GCE5 has determinant `2(2-gamma)>=1` and trace at
most `7/2`; its smallest eigenvalue is therefore at least `2/7`. The
segment coefficient stays in the convex set K. Integration of the density
term gives exactly `(1-r)(1-r^(gamma-1))`, with no lost gamma-1 factor.
Integration of the coefficient term gives exactly I_(gamma,r) in GCE6.
Its lower bound `r^(gamma-1)/2` follows from `3-gamma in [3/2,2)`.
The two cases r<=1/2 and r>=1/2 yield the written constant
`lambda_B^2/(28 Lambda_B^2)` after normalization. Taking half to replace
the maximum power by the sum proves GCE3 with
`c_B=lambda_B^2/(56 Lambda_B^2)`. These constants remain uniform as
gamma decreases to one.

The crucial endpoint weighting is valid pointwise: the common minimum
of the two original densities is bounded separately by either original
density. Thus each segment of the two-step path can retain its OWN
original endpoint as source. In the second segment the change of variable
is z to z'=z+D_0w; it is not a change to the intermediate y with an
uncontrolled prior. Stable scaling gives the factors `|c_i|^sigma`.
If a c_i vanishes, that segment has zero increment and can simply be
omitted; the nonzero remaining coefficient equals one. Symmetry and
translation then give GCE13 with its exact one-half convention.

For the triangular observer, the two intervals each have length h/8,
their slopes are separated by at least 3h/8, and both path coefficients
have absolute value at most two. The slope density of `(m/h)M_h` is at
least `(am/h)4^(-m)` there. These facts give the displayed factor
`16*2^sigma*4^m/(c_B a m)` in GCE14. The analogous A_h comparison also
has a strictly positive interval lower bound. All these energies are
nonnegative extended integrals, so their full-tail passage uses Tonelli
without an integrability or density-ratio premise.

The Shannon scalar decomposition and constant in GCE17 are correct. Its
signed current is, as usual, understood when that current exists or first
with symmetric mark cutoffs and a justified limiting passage, as in TAF32.
Unlike the power estimate, it has no small gamma-1 factor. The note keeps
these two estimates distinct.

## Scope of the improvement

This supplies a full-tail, coefficient-only interface without a density
moderation assumption. It does not make CPE32's full Bregman triangle
global: the density component of that larger assertion is a different
quantity. Nor does it erase the physical-mark label after a path-leg
change of variables. For a general row, the observed feature at the
new jump mark remains the original `B_(newmark/c_i)`. There is still no
single finite auxiliary potential obtained by integrating over all
physical labels with infinite Levy mass.

A constant coordinate embeds an arbitrary bounded Hilbert feature in the
allowed positive cone, exactly as claimed. Its factor norm remains an
extra parameter when the original row is represented by that feature.
The note therefore correctly avoids both an unrestricted target claim
and a first-proof claim for the older bounded-factor class.
