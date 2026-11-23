# Local Aleksandrov source check and the saved Riesz-flux interface

Date checked: 2026-11-18 UTC. Author: `/root`.
Identifier: **ASC28**, version 1.
Status: primary-source applicability check and reconciliation with an
existing checked auxiliary representation. No new regularity theorem.

## Primary source inspected

Amélie Loher, Connor Mooney, Clément Mouhot, Lukas Niebel, Luis Silvestre,
and Yuzhe Zhu, *An Aleksandrov estimate for kinetic equations with rough
coefficients*, arXiv:2610.13921v1, 9 October 2026:

<https://arxiv.org/html/2610.13921v1>

Theorem 1.1 concerns the local operator
`partial_t+v.grad_x-tr(A D_v^2)` with a measurable uniformly elliptic
finite matrix A. Section 7, equations (31)--(41), regularizes the
adjoint and uses `B^h=(A rho)_h/rho_h`. Its auxiliary diffusion matrix
has blocks `a h^2 I`, `b h I`, `c I`; the inequalities
`ac>b^2` and `-lambda b>c^2` yield the required coercivity. The bad
coefficient derivative is paid by a two-solution heat entropy before
integrating in the auxiliary time. Section 8 then gives higher
integrability. This source supplies no theorem for the unrestricted
stable-comparable, increment-even kernels of the authoritative target.

The check was specifically for a possible direct kinetic contact-set
or auxiliary-flow bypass of the live-current gate. The actual proof
uses a local finite-matrix adjoint structure. No such replacement for
the full nonlocal generator is inferred here.

## Recovered exact supporting repository files

The following two existing files were retrieved at commit
`e9f7edc13787865f51b37dfd2151f1edf819f512` and read completely:

- `research/2026-10-30-window/root_positive_riesz_flux_representation.md`,
  exact blob `25c02c2cf7231b903ba6a001ce7b90b949aace81`.
- `research/2026-10-30-window/current_audit_positive_riesz_flux.md`,
  exact blob `3a220acea82d3b14b46c6d6c6a08a360ad7c6057`.

For 1<sigma<2 they already prove a finite positive matrix flux for
the velocity potential `rho=I_(2-sigma)^v mu`:

    (partial_t+v.grad_x) mu=partial_(v_i v_j)(A_ij rho).

The bounded elliptic matrix acts on rho, while physical time and
transport still act on mu. This is not the adjoint equation in the
primary source. Conjugation introduces the retained principal-order
term `(2-sigma) grad_v(-Delta_v)^(-1).grad_x`, and the right-hand side
also remains nonlocal. The matching audit additionally shows that
positivity of this constrained matrix flux does not ensure a positive
conjugated angular jump kernel in dimension at least two.

Consequently the representation cannot be inserted into the local
Aleksandrov theorem by changing the dependent measure. Its genuine
remaining question is a spatial estimate for the positive pair
`(mu,I_(2-sigma)^v mu)` while retaining the fractional mass and
transport commutator. That question is not solved in this check.

The local source is useful for the exact auxiliary-flow mechanism;
it does not discharge NFS28's low-amplitude current or the original
nonlocal theorem. The independently established phase-singular
occupation examples also remain consistent with the Riesz formula.

Fixed active research deadline: 2026-11-18 04:39:15 UTC.
