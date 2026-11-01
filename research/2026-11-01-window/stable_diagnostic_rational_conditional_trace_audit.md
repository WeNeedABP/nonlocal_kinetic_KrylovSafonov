# Independent audit of the observed conditional critical trace

Date: 2026-11-01. Auditor: `/root/stable_diagnostic`.
Candidate: `stable_diagnostic_rational_conditional_trace.md`, Git blob
`f0ceaf0740af87018074c36f143480667c143ec3`.
Verdict: **NO_GAP_FOUND** in RCT1--5, conditional on the separately
proved CVT critical exponential trace and the audited RFE flux bound.

Conditioning the rational noise on its perpendicular coordinate gives
the stated one-dimensional density of scale
`sqrt(R^2+|u_perp|^2)>=R`. Its maximum is bounded by C_d/R. Conditioning
the actual output on x,v_perp and retained labels forms a probability
mixture of translated versions of exactly those conditional densities.
The fresh rational noise must be independent of the earlier latent and
label variables, as stated. Correlated earlier Gaussian observation
does not change this argument.

The scaling in A_R is correct: the L2 part acquires R^(-1), and the
homogeneous half-derivative seminorm is invariant under z=Ry. Adding a
constant is harmless for the exponential trace after reducing its
exponential coefficient. The result does not extend to an arbitrary
uniformly local Sobolev norm without a separate tail argument.

Entropy variation can be applied on each actual observed slice. Its
normalized entropy is paid by the local REG entropy using
`H<=F+N` and `N log(M/N)<=M/e`; the masses are the slice masses in that
calculation. Integrating the resulting inequality against the same
slice marginal gives RCT4. Applying the full-mass RFE flux estimate
then proves RCT5 with its exact factor sqrt(N) B^(1/3).

The mixed critical velocity norm of the spatial logarithmic derivative
is explicitly left on the right. Neither rational smoothing nor an
unconditional physical velocity Frostman estimate pays that spatial
derivative. The note therefore repairs a conditional-trace premise
without asserting the still-unproved current gate.
