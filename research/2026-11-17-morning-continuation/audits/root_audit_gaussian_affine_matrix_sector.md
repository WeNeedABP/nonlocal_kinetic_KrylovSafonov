# Independent audit of the Gaussian affine matrix and weighted clock

Date: 2026-11-17 UTC. Reviewer: `/root`.
Source: `notes/joint_current_gaussian_affine_matrix_sector_and_weighted_clock.md`,
GAC27 version 1, blob `c5ed7b56f27c1e7e12edbe338dce85758e9c38df`.

**Verdict: NO_GAP_FOUND at the stated fixed-width, actual-cohort scope.**
The complete source was read and its matrix, last-reset, regression,
and integrated-current calculations independently reconstructed.

The receiving ball gives the full matrix lower bound
`Gamma>=c s(v)(Id+v tensor v)`: it supplies both the radial rank-one
term and a strictly positive transverse second moment. Splitting at
`|w|=|v|/2` gives the matching upper bound. In the drift calculation
the far radial component costs one factor |v|, whereas the far
transverse component does not. Pairing the near marks uses original
increment evenness at the actual sender. It gives an exponentially
small remainder without differentiating q. The anisotropic inverse
therefore yields `K=m_Q^T Gamma^{-1}m_Q<=C s`, and GSN's stronger
restoring occupation pays the square of K in every dimension.
The constant-row asymptotic also confirms that K is genuinely
unbounded; replacing it by a uniform pointwise sector constant would
be false.

The covariance-floor construction uses an ACTUAL last finite reset.
Its deterministic rate allows compensation and then removal of only
that marked channel on the suffix. No conditional independence of
the entire suffix is asserted. Compact-sender drift and complete
quadratic bracket bounds justify the stopped short-time estimate,
including its exit overshoot. The receiver ball has positive affine
Gram matrix. In passing to its no-exit event, the removed term is
bounded by `C delta(A^2+|b|^2)`; both components are absorbed by the
smaller structural delta chosen in GAC8. Prehistory and suffix
displacements are bounded relative to the SAME actual birth anchor.
The numerator and denominator comparisons are mixed before taking
their quotient. The stated every-output floor `c epsilon^beta` is
therefore justified for either original color, with no new observed
birth information or small-fiber normalization.

At a fixed positive width, that floor and GSN's logarithmic
conditional moments bound the zero-ridge affine coefficients and
their required spatial derivatives. The full velocity and quadratic
velocity generators have absolutely integrable time expectations
by the restoring occupation estimate. Thus localization can be
removed in the copied first/second moment equations. Normal equations
remove the optimizer derivatives, leaving the complete transport
tensor and `2E[e b.m_Q]-J`, with all marks retained. This construction
uses the immutable bit and needs no unproved classical Gaussian
reward adjoint.

The matrix Young inequality leaves exactly `2E[e^2 K]-J/2`.
The binary residual formula gives `|b|^2<=R_y/kappa_epsilon` and
the stated fourth-moment bound; Cauchy--Schwarz is then applied on
the actual spacetime occupation measure. Its result has a
square-root risk factor and the explicitly divergent fixed-width
coefficient. It is not a linear or Osgood risk clock, and the
unweighted square-integrability of K does not by itself improve it.

The pressure/noise combination spends the displayed fraction of J
only once and retains the Student tail term, negative core, and
weighted physical remainder. Along a varying width, the constants
in the fixed-width estimate cannot be pulled outside the integral.
The coarse lower bound keeps the true Brier face and its timing as
additional premises on this same new cohort. No zero-noise
communication theorem or target resolution is claimed.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
