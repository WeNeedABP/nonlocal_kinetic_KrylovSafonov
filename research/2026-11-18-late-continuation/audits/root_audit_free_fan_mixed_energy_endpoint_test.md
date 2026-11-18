# Root audit of the free-fan mixed-energy diagnostic

Date: 18 November 2026 UTC. Reviewer: `/root`.
Source: FME31 v1, `../notes/alternative_free_fan_mixed_energy_endpoint_test.md`,
Git blob `a66ec39fdd00a5f29787c77a9bf0fa2d916d2a0b`.
Verdict: **NO_GAP_FOUND** for the stated operator diagnostic and scaling test.
The source is not a law of the full increment-even stable equation.

## Reconstruction

1. For the coordinates `y=x-tv` and `z=(1+t)v-x`, the Jacobian from
   `(x,v)` is one and both coordinates are constant under free transport.
   Thus the source in FME1 has mass one at each time and exactly solves
   the free transport equation. Translating the compact support of rho
   by an integer multiple of `2 pi` preserves the previously audited
   integer-frequency cosine test while placing all velocities and
   positions in fixed positive compact bands.

2. At exact spatial x the substitution `v=(x+z)/(1+t)` gives FME3.
   The center difference is `x(s-t)/((1+t)(1+s))`. On the positive
   compact spatial support it is comparable to `|t-s|`. For lags
   exceeding a fixed multiple of delta, the two bounded thickness
   errors cannot cancel it. For shorter lags the affine difference of
   the two thickness variables has density at most `C/delta` on an
   interval of length `C delta`. Its translated Riesz potential is at
   most `C delta^(-b)` for `b<1`. Integrating
   `h^(-a)(h+delta)^(-b)` proves the uniform energy whenever `a+b<1`.
   At zero thickness the same center identity gives divergence at and
   above `a+b=1` on a positive plateau.

3. The time-erased density is at most `||rho||_infinity/v`: set
   `z=(1+t)v-x` at fixed `(x,v)`. Together with bounded spatial
   support this proves the graph-tube bound `C min(h,r)` uniformly
   for every Borel graph. For sigma at most one and kappa below sigma,
   the inequality `min(h,r)<=r^kappa h^(1-kappa/sigma)` follows by
   splitting at `r=h`; the negative exponent `kappa-1` in the second
   case has the correct direction. The ordinary time fibers also have
   bounded densities, directly from FME3 after integration in z.

4. If sigma is greater than one, choose a positive interior interval,
   freeze the center at its midpoint, take `r=C h`, and choose delta
   smaller than h. The source lies wholly in that tube, of mass h.
   The proposed SCV upper power is strictly above one, so this family
   violates that stronger interval bound. The note correctly limits
   its counterdiagnostic to norms and exponent ranges which the fan
   actually satisfies.

5. The vector weak-endpoint failure is the exact previously checked
   FVK31 construction, blob `9682b58c2b28279eb5a478b70cda357ca2b556e7`.
   Its fixed positive source, disjoint mark shells, and bounded even
   cosine multipliers are unchanged. Total-variation domination
   transfers the mixed energies to each bounded weighted source. The
   claim concerns bounds for this specified class of inputs, and does
   not assign the original stable generator to the fan.

6. The final lag calculation is an algebraic test of a proposed
   insertion. At additive kinetic damping `exp(-c N^sigma h^(1+sigma))`,
   the critical lag is `h_N=N^(-sigma/(1+sigma))`. The associated
   reciprocal velocity-frequency width `(N h_N)^(-1)` equals
   `h_N^(1/sigma)`. Therefore SCV's relative mass factor is one there
   and at shorter lags. It improves only the longer lags, where the
   original damping already has exponential decay. This calculation
   does not prove that a Fourier integral is actually confined to
   that velocity tube. The source correctly treats such confinement,
   and any cancellation from the actual source equation, as further
   obligations. No derivative of a merely measurable q is taken.

## Retained scope

OTF31's new mixed energies alone do not repair the generic FVK vector
endpoint. For sigma at most one the complete stated SCV tube family
also passes this calibration. For sigma greater than one its
uncompressed short-interval information is strictly stronger. None of
these conclusions resolves NPR27 or provides a classical counterexample
to the saved target.
