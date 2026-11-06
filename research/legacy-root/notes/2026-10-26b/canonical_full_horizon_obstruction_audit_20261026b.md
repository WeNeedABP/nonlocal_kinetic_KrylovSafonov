# Audit of the full-horizon and canonical-tail-map strengthenings

Date: 2026-10-26. Auditor: `/root/clock_hessian`.
Frozen files read in full:

- `many_scale_full_horizon_passive_obstruction_20261026b.md`,
  653720384456ed3692ba3bc63b8c25e5154eb595 (FHP).
- `canonical_tailmap_many_scale_obstruction_20261026b.md`,
  60db8d55d1130f89e1b971bfd696d85e0158b2f1 (CTM).

Verdict: NO_GAP_FOUND in the selected-current-band/all-copied-horizon
signed lower bound, and in the resulting global positive-part/absolute
obstruction. No full signed-current-quadrant or PDE conclusion follows.

Provenance: I supplied FHP's universal Gaussian translation estimate to
its author. Thus this is a line-by-line mathematical verification of FHP,
not a claim that its central idea was independently discovered. The root
supplied CTM's annular-map proposal. I independently reconstructed CTM's
annular normalization, kernel comparison and canonical-tail identification.

For FHP, the translated Gaussian expansion is valid in L1 for every
finite displacement. Its first-order term cancels conditionally because
E J_z=0. The L1 norm of its directional second derivative is bounded by
a constant times the inverse covariance in that direction, independently
of the translation. Averaging E J_z^2<=L^2q gives
|T_q|<=C min(1,q/A_h) uniformly in the prior and bounded attached color.
The stable scaling and the first negative Schur moment then imply
E|T_q|<=C min(1,q h^(-1/alpha)). Its full h integral is finite precisely
because alpha<1. On a normalized selected q band, the remote-h tails are
C epsilon and C R^(1-1/alpha), uniformly in the hierarchical separation.
This justifies the full-h dominated-convergence argument. The linear
hidden-color coefficient is positive at every h, and its own integrability
follows by the same L1 estimate applied to its bounded test function.
The signed coefficient of delta-squared is integrable too. Summing finitely
many band limits is therefore legitimate.

For CTM, adjacent geometric-mean radial boundaries coincide, so the N
annuli have disjoint interiors and define one slope function. Their
normalized inner endpoints tend to zero and outer endpoints to infinity.
For every fixed normalized Brownian input, the displacement differs from
the intended nth linear map only by the integral over radii below the
nth inner endpoint, bounded by (c_+-c_-) times that endpoint. This proves
local uniform normalized convergence, with Gaussian domination provided
by the global upper Lipschitz bound. FHP applies to the nonlinear maps
without change, since oddness centers every Gaussian input. Thus the
all-h signed selected-band lower bound survives with one q-independent
map per state.

The pushforward density is K_0(T^{-1}(w))/T'(T^{-1}(w)) almost everywhere.
The stated ellipticity constants follow directly from c_-<=T'<=c_+
and c_-|b|<=|T(b)|<=c_+|b|. Values at finitely many transported breakpoints
can be assigned within those constants. Oddness makes the density even.
The positive-tail integral equals (c_sigma/sigma)(T^{-1}(w))^{-sigma},
which uniquely identifies T as the canonical increasing positive-tail
transport; odd extension gives the other half-line. Hence the construction
cannot be dismissed as using a q-dependent noncanonical representation.

The omitted current sizes in CTM do not carry common additive maps.
Neither their sign nor their total magnitude has been proved. The notes
state this distinction correctly. Their kernels and priors are frozen;
no controlled-source physical solution has been constructed.
