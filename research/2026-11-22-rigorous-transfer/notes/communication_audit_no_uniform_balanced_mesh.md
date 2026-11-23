# Independent audit: no uniform balanced mesh from one height and source

Date: 22 November 2026. Reviewer: `/root/original_communication`.
Identifier: **AUD-UBM35**.
Verdict: **NO_GAP_FOUND in the stated auxiliary countertest**.

## Frozen source and scope

Reviewed the complete UBM35 source
`challenge_no_uniform_balanced_mesh_from_height_source_bounds.md`, exact
**217e6327303cdd328836f703beb5e1cd83690dcd**, and its STR35 dependency,
exact **e60a37826454c2715f6f10ff2be2db6ca0f694d0**. The latter was already
independently reconstructed in
`communication_audit_scalar_terminal_riesz_cascade.md`, exact
**eb91b87116917e795442db34baa32b76cecf9b23**.

The source proves a limitation of a mesh chosen from structural bounds,
one bounded height, and its original source bound alone. It does not
contradict BPC/IPB's order of fixing the complete classical stage before
refining the mesh. It supplies neither a native anchored pair nor a
counterexample to the unrestricted kinetic Holder target.

The first reviewed predecessor, **c0e8dafd61d3445c8d1c9cfc6ee0994c02e4beca**,
allowed arbitrary c>0 while naming literal BPC/IPB laws. The reviewer
requested the scope restriction 0<c<lambda. The author preserved that
predecessor at `versions/challenge_uniform_mesh_c0e8dafd.md` and made
only this restriction. It matches the actual balanced construction.

## Independent checks

1. **Actual finite cascade.** STR's scalar rows gamma/[1+beta cos(2pi n v)]
   remain in the fixed strict ellipticity interval. The next frequency
   can be restricted to multiples of any preassigned n0 because its
   one-stage estimate is obtained along arbitrarily large n. Arbitrarily
   short finite stages can be packed to end at T, with the constant row
   before the cascade; no final smoothing stage is inadvertently added.

2. **Payoff separation.** The superlacunary Fourier identities give
   Lebesgue mean zero and variance N/2 for Q_N, and mean beta N/2 and
   variance N(1/2-beta^2/4) under the positive Riesz product. Chebyshev
   yields the stated 32/(beta^2 N) and 8/(beta^2 N) bounds for the smooth
   threshold payoff. All nonconstant Fourier frequencies of that payoff
   are multiples of n0, even though it is not a finite Fourier polynomial.
   Its Fourier coefficients are bounded by one. The absolutely summable
   stable damping series therefore gives a uniform-in-velocity reference
   expectation at least 1/2 when h n0^sigma is large enough.

3. **Classical regularity.** For each finite smooth periodic coefficient,
   differentiating the regularized equation and using the positive weight
   1/a leaves the principal fractional energy with its negative sign.
   Every coefficient commutator has order at most m+sigma-1, strictly below
   m+sigma/2 for sigma<2, and is absorbed by interpolation. The second-order
   regularizer retains a negative derivative square; derivatives of its
   weight contribute only a bounded lower-order term, uniformly as the
   regularizer vanishes. Arbitrarily high Sobolev estimates and the
   equation give the asserted spatial smoothness and continuous time
   derivative. No bound uniform in the cascade frequencies is used.

4. **Smooth temporal replacement.** The piecewise backward height is
   continuous at each switch, smooth in velocity, and has bounded full
   stable generator for the fixed finite cascade. Applying Dynkin to it
   under the smoothly interpolated scalar law produces exactly the
   coefficient difference times L u_old integrated over the short switch
   neighborhoods. There is no time-jump atom. The displayed total-length
   error is valid for every common initial distribution. Convex time
   interpolation preserves ellipticity and the fine common period.

5. **Deterministic start.** Averaging the new backward height over the
   torus gives the small mean in U16, so some v_* has the same upper bound.
   Translating all coefficients, heights, and the payoff puts this start
   at zero. The uniform constant-reference payoff bound is translation
   invariant. Periodic lifting retains every full real-line receiver.

6. **Literal balanced-law event.** With no guards, the physical calendar
   observations remain a Poisson process of rate 1/h under either matched
   or independent auxiliary durations. A deterministic calendar time T-h
   is almost surely not an observation, so it belongs to a physical
   interval (or is the initial birth if h=T). The residual physical wait
   is exponential and independent of the next constant-reference noise.
   On its survival for h, there are no auxiliary intervals in that final
   calendar window. Thus U18 follows from the constant-reference semigroup
   bound, regardless of the past or residual selectors. The event has
   conditional probability exp(-1), and the payoff is nonnegative on its
   complement.

## Conclusion

For every prescribed h, the complete classical source-zero height can
have arbitrarily small initial value at the fixed start while either
balanced experiment has terminal expectation at least exp(-1)/3.
Taking h to zero along a prescribed sequence rules out a structural
uniform splitting-error function based only on the listed one-height
data. The native two-field sharp modulus is explicitly outside this
countertest, as are the geometric concentration rates required by THC35.
No further source modification was requested.
