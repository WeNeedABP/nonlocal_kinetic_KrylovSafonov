# Audit of the actual short-interval Legendre flux

Date: 2026-10-26. Reviewer: `/root/independent_route`.
Frozen source reviewed in full: `legendre_interval_flux_20261026.md`,
blob `7aa7ad468b50e64ecf99d827156fd034a5369926`, with ASL dependency
`6573661bcf8d80b1d696c9c53fa9f27a97c617c2`.
Verdict: **NO_GAP_FOUND at the stated smooth conditional scope.**
The reviewer suggested the two-position primitive before the author
derived its detailed identity; this shared provenance is disclosed.
The calculation and source interfaces were then checked independently.

## LIFA1. Moving boundaries and original marginal generator

For I=integral_(X0)^(X1) E(t,y,V1)dy and W=V1-V0,

    D I=integral E_t dy-V0 E(t,X0,V1)+V1 E(t,X1,V1),
    integral T_(V1)E dy=D I-W E(t,X0,V1).

These give the displayed boundary sign in LIF1.3. Ordered positions
0<=X1-X0<=l imply I>=0, I<=Cl, and I_VV>=0. The ordering is an explicit
stopped-geometry premise. Absolute proximity alone does not imply it.

I ignores V0, so coordinate-0 added jumps change the test by zero.
Simultaneous original common jumps act on it exactly through the
original coordinate-1 marginal kernel. This needs the marginal
generator premise in the source, but does not need independence or
conditioning on the complete second path.

## LIFA2. Both time conventions and the microscopic factor

With the nonnegative bounded extension performed on E before spatial
integration, every height and second-velocity-derivative bound for I
has factor |X1-X0|. In particular the stable upper bound gives
|L_(K1)I|<=Cl. The weaker lower bound also suffices in the forward
conditional version. The terminal extended value is retained.

For forward paths, E integral D I=E I_tau-I_0-E integral LI; for the
actual backward physical-time paths, it is

    E integral D I=I_0-E I_tau+E integral LI.

Both yield an upper bound Cl(1+T), using the upper and lower curvature
control in the backward case. The source contribution is O(Q0 l T).
The remaining moving-boundary contribution is bounded by
C E integral |W|. This proves LIF2.1 with the stated signs, and without
any count of coordinate-0 added resets. It is a stopped identity under
the actual joint law; restriction to a favorable future record does
not preserve it automatically.

## LIFA3. Flux formula and exact limitation

On the smooth dual part, substitute q=-v and p=Gamma_v into C.
Integrating (V-v)^3 Gamma_vv/6 twice, then adding the upper affine
dual branch, cancels the Gamma_v(-R) term. The assumed Gamma(-R)=0
removes the other boundary value. The result is exactly

    C=(R+V)^3 P_+/6-integral_(-R)^V(V-v)Gamma(v)dv.

Thus an upper-envelope increase lowers C. LFD receiving L1 control
does not identify the upper envelope with the original function.
The source correctly leaves the needed signed flux contrast, dual
faces, dual endpoint conditions, and sufficient ordered-tube time
mass unresolved. The O(l) balance is useful conditional progress;
it is not yet a proof of the target spatial comparison or Holder bound.
