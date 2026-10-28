# Independent audit of nondegenerate vector clocks

Date: 2026-10-28. Auditor: `/root/counter_new`.
Source read in full: `coupling_nondegenerate_vector_clock_fourier.md`,
blob `d2c2767aaffa207150a5a540854c49a80cc118ef` (the current source,
including the explicit `eta<rho` choice, confirmed after the full read).
Verdict: **NO_GAP_FOUND** for the stated auxiliary theorem. This audit
builds on the auditor's independent NDF and PVC/NMC reconstructions.

The nondegeneracy `|DF(v)^T e|>=d0` supplies the exact phase direction
`alpha=DF(v)^T e/|DF(v)^T e|^2`. It has length at most 1/d0 and obeys
`e dot DF(v)alpha=1`. Taylor's theorem therefore gives the same pi
phase difference and O(r) error as NMC, uniformly over every unit Fourier
direction e. The derivative and Hessian operator norms pay all tube
errors without dimension-dependent coordinate summations or derivatives
of the selected direction alpha.

The ball-boundary loss is valid. If v is within Ar of the boundary,
the receiver ball centered at `v+(A+3)r n` and of radius r lies at
radial distance at least `R+2r`, hence wholly outside the killing ball.
Every increment from a prejump r-neighborhood of v into it has length
at most `(A+5)r`, so the constant receiver density is an actual finite
subchannel. The original stable upper maximal estimate and first-jump
compensation give uniform positive killing probability. The remaining
interior proof is NDF's common-terminal-velocity cancellation inside
the ball; its use of a common Markov continuation is explicit.

The resulting Fourier bound is uniform in the unit direction and hence
integrable with every polynomial weight in R^m. It proves the asserted
smooth vector-clock density, without claiming a velocity density.

For VCF3, put s=c/(c+v1). The displayed Jacobian is correct. Its diagonal
block norms are at most 4 and 2 and its lower-left column norm at most
2, giving operator norm at most 6. The inverse's diagonal block norms
are at most 9/4 and 3/2, and its lower-left column has norm at most
`|v_perp|/(|s c|)<=3/4`; the operator norm is therefore at most 3.
The Hessian product rule for `F_c=s diag(-1,1,...,1)v` gives
`16R/c^2+8/|c|<=8/R`. These bounds hold for both signs of c.

The physical spatial clock has strictly positive derivative
`1+V1/c` before killing and yields exactly the stated time-change factor
and vector additive functional. For finite c the inverse map in VCF4
is correct, so a compact velocity ball separated from `c+v1=0` has
the requisite derivative and inverse-derivative bounds. The common
velocity continuation requires that the coefficient depend on position
only through this one scalar affine argument. Dependence on transverse
position would introduce dependence on the accumulated vector clock
and is correctly excluded.

The source explicitly leaves killed-law convergence, limiting support,
and tag transfer to a separate theorem. No unrestricted Holder or
general autonomous coefficient claim follows from VCF alone.
