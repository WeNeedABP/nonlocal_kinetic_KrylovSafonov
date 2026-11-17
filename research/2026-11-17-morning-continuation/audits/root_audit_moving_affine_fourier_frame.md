# Independent audit of MAF27

Date: 2026-11-17 UTC. Reviewer: `/root`.
Source: `notes/audit_pressure_moving_affine_frame_positive_fourier_bound.md`,
Git blob `300a2163a09c6b73057efd9ebd28e7048861f064`.

**Verdict: NO_GAP_FOUND at the stated positive Fourier-measure scope.**
The full source was read and the moving-frame identities reconstructed.

With W=V-BX its combined transport is `-BW-(B'+B^2)X`.
The covector satisfying `ell'=B^T ell` therefore cancels the linear
W drift in the positive-age spread calculation. Its length stays in
the claimed compact range. The fixed-annulus lower jump production
and bounded-test remainder are uniform over that range and all centers.
The Cauchy--Schwarz/Young step yields precisely the acceleration and
spatial-second-moment debit displayed in MAF6.

For `xi'=-B^T xi`, the transported phase is
`N(e.W-phi'/N)`. The derivative of `f(e.W-d0)` is
`f'(e.W-d0)((e'-B^T e).W-e.CX)`. The first of these terms is an
integrable real function of W under the stated first-moment hypotheses,
so its sine expectation is zero under the FULL relative-velocity
measure identity MAF3. The time-cutoff term vanishes for the same
reason. This checks the rotation and dilation signs; neither term has
been discarded merely because it is inconvenient.

Using only fixed rational centers before taking a common time-null
set permits the subsequent same-time choice `d0=phi'/N`. The terms
are continuous in that center. The generator term is uniformly
bounded because the velocity test has uniformly bounded first two
derivatives, the original row is paired, and the full natural tail
rate is bounded. The physical sender and ground ratio are not shifted
to a different prior. The surviving geometric term is bounded by
`||C|| E|X|`, giving MAF11 and, with the additional measure lower
comparison, MAF12.

In the scalar affine-in-time dilation case, `C=0`, e is fixed, and the
remaining derivative is a bounded multiple of
`(e.W) f'(e.W-d0)`. After the exact transport cancellations the complete
test drift and jump integrals are bounded on compact time intervals.
Localization along finite cadlag paths can consequently be removed
without either spatial or velocity moments. The moment-free conclusion
has the narrower scalar-dilation scope stated in Section 5.

The decisive premise is positivity, with the displayed lower comparison,
of the phase-rotated Fourier measure in the ACTUAL W. A positive scalar
Fourier coefficient, a native color graph, or positivity in the unmoved
velocity variable does not imply it. The general moment assumptions are
also not supplied by mere small-order spatial tightness. The proof
correctly keeps both restrictions explicit and yields no unrestricted
communication or density theorem.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
