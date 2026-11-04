# Independent audit of the bounded-forcing resonance-tail variation family

Date: 2026-11-04. Auditor: `/root/defect`.
Source: `comm_resonant_tail_variation_calibration.md` (RVB), Git blob
`757cf28ab2fd8b64977b7ea192c2b07a0cba13bf`.
Verdict: **NO_GAP_FOUND in the full stated classical-PDE calibration.**
The source was read in full and the calculation was reconstructed
independently.

## 1. The global equation includes the complete stable tail

With `q=1+sigma` and `delta_N=N^(-1/q)`, write

\[
 A_N(v)=N^{-1}\delta_N^{-1}\psi((v-c)/\delta_N),
 \qquad\psi(y)=(1+y^2)^{-1/2}.
\]

The bound `||psi||_infty<=1`, a bounded second derivative, and the
centered increment remainder give an integrable small-mark bound
`2|w|^2`. The full large-mark bound is 4. The half-integral is
therefore at most `2/(2-sigma)+4/sigma`, with exactly the factors in
RVB4. Neither a first stable-tail moment nor integrability of psi
itself is needed.

Stable scaling gives the factor
`N^(-1)delta_N^(-1-sigma)=1`. Hence the full signed operator and the
absolute centered integral of A_N are uniformly bounded. The sine
factor is independent of v and factors out of the generator.

The transport derivative is exactly

\[
 (\partial_t+v\partial_x)f_N
  =\varepsilon_N\frac{v-c}{\sqrt{(v-c)^2+\delta_N^2}}
                            \cos(N(x-ct)).
\]

It is bounded globally by epsilon_N. Thus the actual forcing
`h_N=Tf_N-Lf_N` has the claimed uniform global bound and tends to
zero when epsilon_N does. The full profile is smooth and globally
bounded between 1/4 and 3/4; there is no exterior extension or kernel
cutoff to audit separately.

## 2. The averaged variation really has a logarithmic divergence

Direct integration gives

\[
 a_N=\frac1{2N}\left[
  \operatorname{arsinh}((1-c)/\delta_N)
  +\operatorname{arsinh}((1+c)/\delta_N)\right].
\]

Both endpoint constants are positive. Consequently
`N a_N=log(1/delta_N)+O(1)=log N/(1+sigma)+O(1)`.
The tail of the resonant velocity profile, not only its central
width delta_N, is essential to that logarithm.

The bounded periodic primitive of `|cos|-2/pi` gives, uniformly in
t, the spatial integral error `O(1/N)` on every fixed nondegenerate
interval. After integrating t, the cosine factor has limit
`(2/pi)|J||B|` with the stated error. The ordinary variations of the
smooth averaged function are exactly the integrals of its absolute
derivatives, producing the factors epsilon_N c N a_N and
epsilon_N N a_N. This verifies both leading constants in RVB14.

Choosing epsilon_N tending to zero with epsilon_N log N tending to
infinity therefore makes both ordinary variations diverge while
the solution tends uniformly to 1/2 and the forcing tends uniformly
to zero. The explicit square-root logarithmic choice has those
properties.

## 3. Holder regularity and the scope of the obstruction

The time/space oscillation has amplitude
`epsilon_N N^(-sigma/(1+sigma))` and frequency of order N. Its eta
seminorm is bounded by `C epsilon_N N^(eta-sigma/(1+sigma))`.
The velocity factor has the same amplitude and spatial scale
delta_N, giving `C epsilon_N N^((eta-sigma)/(1+sigma))`.
Both are uniformly bounded for every
`0<eta<=sigma/(1+sigma)`. Splitting a general Euclidean increment into
the three coordinate increments proves the global seminorm statement.

Thus a positive Holder modulus does not bound these raw total
variations. This does not address opposite-anchor sharp fidelity:
the entire family stays close to the single value 1/2, and its
averaged amplitude is eventually below every fixed positive threshold.
The source correctly excludes a target counterexample and a
contradiction to the fixed-threshold variation debts.
