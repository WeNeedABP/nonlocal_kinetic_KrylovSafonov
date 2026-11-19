# Audit: the spatial projection keeps the actual phase source

Date: 2026-11-19 UTC. Auditor: `/root`.

Candidate: `../notes/duality_source_paid_projected_krylov_estimate.md`,
blob `70ad0bc556b6cc7a1e25472488fcf9438e8fa359`.
Input read in full: `../notes/duality_source_paid_finite_activity_krylov_estimate.md`,
blob `8496f62ba3df9bcec168bef774eea1199727b2ae`.

Verdict: **NO_GAP_FOUND in the stated finite-expected-activity corollary.**
This is a space-time occupation estimate, not a terminal overlap result.

## Independent reconstruction

For the additive reference velocity process, stochastic Fubini gives
the centered position increment as `int_0^t (t-s)dL_s`. Its exponent
is `c_u |xi|^sigma t^(1+sigma)/(1+sigma)`. Hence its spatial density
has dilation exponent `Q_X=d(1+1/sigma)`, mass one, maximum bounded
by `C t^(-Q_X)`, and gradient L1 norm bounded by
`C t^(-1-1/sigma)`. The latter follows either by scaling and the
time-one stable derivative bound, or by Gaussian subordination with
the required negative half moment.

The candidate's source is the signed PHASE measure from the actual
forward equation. Projection retains the exact shift
`x-xs-(t-s)vs`. For each fixed `(s,xs,vs)`, this affine transformation
of `(t,x)` has Jacobian one, irrespective of the size of `vs`.
Thus a moment of the initial or source velocity is not required.

For `G(t,x)=1_(0<t<H) k_t(x)`, mass and maximum give

    |{G>lambda}| <=lambda^(-1) min(H,(C/lambda)^(1/Q_X))
                   <=C lambda^(-1-1/Q_X).

Layer cake gives the indicator estimate with power `1/(Q_X+1)`.
Integrating this positive-kernel bound against the variation of
`delta_0 mu_0+xi` proves the asserted factor `M+2A_H`. In particular,
the signed source is not incorrectly treated as positive: only its
variation is used for the upper bound and the actual occupation is
already a positive measure by construction.

For `1<=p<1+1/Q_X`, integrating
`||k_t||_p^p<=C t^(-Q_X(p-1))` and then using Minkowski for the finite
source proves P5. Hölder with `p=r/(r-1)` proves P6, including the
displayed horizon exponent `1-(Q_X+1)/r`.

Finally, the translation bound is the integral over actual age of
`C min(1,|a| tau^(-1-1/sigma))`. Splitting at
`tau=|a|^(sigma/(1+sigma))` proves P7. This calculation does not
change the physical source-time measure.

## Source and limit checks

P8 uses the SAME selected law and its actual logarithmic source
budget. Its preterminal floor is needed for the inverse height;
this audit does not extend that estimate through an endpoint where
the floor vanishes. Tagged subpopulations keep their own mass and
own activity. Conditioning and then renormalizing requires the
corresponding conditional activity.

An upper bound on occupation of small sets does not by itself force
two populations to overlap. No such inference appears in the
candidate. The unrestricted original theorem remains open.
