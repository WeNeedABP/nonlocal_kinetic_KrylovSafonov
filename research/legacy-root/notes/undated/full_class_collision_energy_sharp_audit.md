# Review of the uniform collision entropy identity

Reviewer: theorem-interface worker, 2026-10-24. Verdict:
**NO_GAP_FOUND for FCES1--FCES4 in their stated auxiliary scope.**
Frozen candidate `full_class_collision_energy_sharp.md` has blob
`7de25582fa6ef63ce0ed889070de2a310fd1fa2a`.

The reviewer read the complete candidate and the complete frozen
`full_class_collision_energy.md` (blob
`02c95dd7ddbbaaedb310969c7f58ccecd2d21f72`) and reconstructed the
changed proof. Provenance: the root worker proposed the exact
annular entropy algebra, this reviewer relayed it to the author, and
the author supplied the detailed cutoff proof. The review is separate
worker reconstruction with shared discussion, not an independent
discovery or formal verification.

The quotient derivatives use only derivatives of the fixed J_4
convolution. They correctly give `|a_v|<=2Lambda` and
`|a_vv|<=6Lambda`, uniformly in the increment label, prior, and
auxiliary scale. In particular the shifted coefficients in the
adjoint cancellation all retain the same w label; no base-point
symmetry or derivative of the original kernel is inserted.

For `q=1+p`, `ell=log q`, and `F=p-ell`, the finite-annulus identity is
exactly

    p L_a ell = L_a F-D_a(q),
    D_a(q)=int a_w[q'-q-q log(q'/q)]nu(dw)>=0.

At this stage the annular rate is finite and F is L1 with
`0<=F<=p`. Therefore Fubini and translation of F prove
`int L_a F=int F c_A`. Equivalently the candidate's compact phase
cutoffs converge by domination by F at fixed annulus. Neither
argument integrates the constant part of q on infinite phase space.

Evenness in w gives the centered coefficient formula for c_A.
The derivative bound contributes
`6Lambda/(2-sigma)` to its uniform absolute bound; the bound
`|a_w(v+w)+a_w(v-w)-2a_w(v)|<=2Lambda` contributes
`2Lambda/sigma` outside the unit increment ball. Thus c_A converges
uniformly to c with the displayed omitted-tail estimates.

The entropy collision pairing converges independently: its small
increments are bounded using `|ell_vv|<=2`, its large increments by
the finite fixed-scale bound on ell. The nonnegative defect increases
along nested annuli. Passing to the limit in the exact equality
therefore proves both the full identity and finiteness of its
integrated defect, without presupposing finiteness of dissipation.

Finally

    r-1-log r-(sqrt(r)-1)^2
      =2[sqrt(r)-1-log(sqrt(r))]>=0

gives the full fractional square-root energy with coefficient lambda,
under the candidate's convention that this energy has no prefactor
1/2. The resulting right side is `C_(sigma,Lambda) M`, without an
auxiliary logarithmic loss or dependence on lower ellipticity in its
constant. It is valid for every `0<sigma<2` at each frozen physical
time, including a singular original phase-space prior.

The note correctly distinguishes the improvement from spatial
regularization. Fixed J_4 smoothing already bounds these velocity
energies for arbitrary priors, so their retained coercivity by itself
does not control spatial concentration. The spatial mixed term,
projected occupation estimate, and unrestricted Holder target remain
unproved by this calculation.
