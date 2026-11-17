# Independent audit of DPC27

Date: 2026-11-17 UTC. Reviewer: `/root`.
Source: `notes/joint_current_complete_decoder_primitive_coercivity.md`,
Git blob `af378f9bd27c6896fff430b0b6e63b94767a63d9`.

**Verdict: NO_GAP_FOUND at the stated scalar whole-decoder scope.**
The entire source was read. Its coercivity identity, frequency-block
kernel and application limits were reconstructed independently.

Testing the actual immutable sign against `zeta G f_c` produces exactly
`(H-a0) h_c`, the material primitive derivative, the negative c' test
derivative, and the unchanged full natural generator of f_c. The signs
in DPC4 follow directly after moving the latter terms to the other side.
There is no commutation of q with the decoder or a receiving measure.
The combined transport term is bounded since `r f_c=h_c+c f_c` on the
compact time support. Consequently path localization and then bounded
convergence also justify the test without inventing global spatial
moments or a projected natural Markov law.

The complete deficit is nonnegative pointwise: `1-s_I H>=0`.
Multiplying it by `0<=h_c<=1` loses at most its total mass. The constant
spatial mode loses at most `|a0| E h_c`. PFM's uniform, fixed-positive-age
lower bound for E h_c therefore gives DPC5 with its exact coefficient.
Taking the four bounds in DPC4 gives DPC6, including the c' term. An
individual Fourier phase or frequency sign is nowhere required.

For DPC7, the distributional derivative of the odd kernel K0 is
`delta_0-p`, with p the inverse transform of the smooth even cutoff.
Its tail vanishes rapidly because each half-line integral of p is 1/2.
Scaling gives the claimed multiplier and L1 norm C/K. Periodization
with Lebesgue convolution on a period has precisely that multiplier on
integer frequencies. It kills the zero mode and equals inverse spatial
differentiation on every admitted nonzero mode. This verifies a genuine
bounded-function estimate independent of mode count, including dense
blocks. The same fixed multiplier commutes with the time-dependent but
spatially constant material center, giving DPC8.

The high-frequency consequence needs a fixed age, a fixed gap from
|a0|=1, the actual small decoder deficit, and the stated small material
time derivative after division by K. The last premise is not supplied
by the original Brier budget. Cutting off a native decoder can control
its mean with a paid spatial tail, but neither creates a spectral gap
nor preserves its fidelity after an arbitrary low-mode removal. An
arbitrary multidimensional bit is not a decoder of one scalar position
coordinate. A renewed recent population would also have a source term.
The source states all of these limits and makes no general communication,
occupation-density, or exact-target claim.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
