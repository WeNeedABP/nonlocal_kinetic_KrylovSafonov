# Independent cutoff and capped-receiver interface audit

Date: 2026-10-30. Reviewer: `/root`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent reconstruction of the written
interfaces at their exact scopes; not formal verification.
VERDICT: NO_GAP_FOUND for CPS, CPR and SGM as scoped below.

## Frozen sources

- CPS, `cutoff_phase_singularity_scalar_large_marks.md`,
  9ff47d879575aed340d2d5f99a3eac50adc1a100.
- CPR, `scalar_capped_receiver_primitive_source.md`,
  5bb019cf614504c6ecfbdb63de269161c4d89593.
- SGM, `cutoff_kinetic_scale_gaussian_comparison.md`,
  6980ce4e8cde88f6e69b307609f688544cbc0020.

All three were read completely. The full HPS source was also read:
`../2026-10-28-continuation/row_shell_resonance_pure_phase_singularity.md`,
8f244906d70a0c2a365decf155a6e44f2c2261c4. Its previously audited actual-law
construction is retained. SGM also has the separate independent review
`current_audit_kinetic_scale_gaussian_comparison.md`.

## CPS: the common phase carrier survives exact finite scalarization

HPS supplies a genuine smooth-started actual law with full phase occupation
on one fixed null Borel set S and locally bounded preterminal spatial
density. Downward scalarization on |w|>delta is a finite-rate positive
likelihood with jump ratios at most one. It has conditional initial mean
one, a pathwise exponential upper bound and strictly positive terminal
value. Therefore the initial law, stable characteristics and null path
events have exactly the stated properties. The SAME S carries every
scalarized occupation, and the upper likelihood transfers the spatial
density bound separately for each fixed cutoff.

A scalar finite channel has a phase-AC receiver measure because the
spatial occupation has a density and its receiving velocity is convolved
with J. The time-phase occupation after those receiver times nevertheless
remains on S by the original pathwise full-occupation statement. This is
not a trace-continuity contradiction: S is only Borel. The free comparison
law has phase AC from the smooth initial density under each affine noise
translation, so normalized phase occupation TV is exactly one. Projection
to spacetime removes that singularity in this example. No immutable
spatial bit or classical counterexample is asserted.

## CPR: the receiving value and the signed source primitive are correct

For K=N wedge n, the product rule has the receiving value D_tau at a count
jump, including the cross-jump term. Hence sum D_tau=K_T D_T-integral K_- dD.
The BV integration by parts for continuous S gives the displayed signed
primitive formula. The martingale term has zero expectation because this
particular K is a finite sum of stopped indicators: its integral is a sum
of at most n optional-sampling differences. Thus the assertion is justified
even without invoking a false general L1 bounded-transform theorem for
arbitrary predictable bounded integrands.

The two source terms are each bounded by n sup|S|. Together with the
assumed terminal near-bit deficit and original overshoot/channel budgets,
this pays the same capped receiver estimate used in OLU. The assumptions
are on the SAME new law. The RSG application follows from its actual
O(alpha^2) bracket and the global [0,alpha] range by Doob L2. Neither that
global range nor the primitive bound is silently imported to the full
two-anchor soft-control family.

## SGM: the scalar flight gives the natural observation wavelength

The integrated scalar noise has characteristic
exp(-c*c_sigma*tau^(1+sigma)*|xi|^sigma/(1+sigma)). Its spatial Hessian
L1 bound is C*tau^(-2-2/sigma), whereas the Gaussian gives C*h^(-2).
The exact backward test at (s,x,v) is their convolution evaluated at
x+(T-s)v, whose velocity Hessian has the additional factor tau^2.
Pairing the original marks and cancelling the scalar backward equation
before expectation gives only the small-mark C2 error, without a velocity
first-moment assumption. Its time integral is

    delta^(2-sigma) integral_0^infinity
       min(tau^2*h^(-2), tau^(-2/sigma)) d tau
      = C delta^(2-sigma) h^(-(2-sigma)/(1+sigma)).

The integral at infinity converges for every sigma<2. The bound is uniform
in the initial law, actual feedback and terminal horizon. Initial tag
disintegration, then integration against any prescribed terminal-time
distribution, proves the joint tagged spatial/occupation assertions.

The one-shell positive burst has k>=c and total extra proposal count
O(epsilon). In its exact terminal Fourier identity the constant resonant
term is negative of order epsilon; all other terms are bounded by the
free high-frequency characteristic plus O(epsilon), and are therefore
O(epsilon^2)+o(epsilon). Gaussian noise contributes exactly the factor
exp(-(h/delta^(1+sigma))^2/2). Thus a bounded noise-to-kinetic-cutoff ratio
does not guarantee endpoint convergence, even for a downward change to c.

## Unpaid target interfaces

SGM requires tag robustness at h much larger than delta^(1+sigma) to
contradict the positive scalar Bayes risk. The currently explicit DLS
classifier cost cannot meet that scale. Its endpoint sharpness example
does not refute a stronger spacetime-occupation estimate. CPS refutes
only a phase-density shortcut. CPR isolates a weaker source premise but
does not establish it for the complete sharp family. The unrestricted
target remains unresolved.
