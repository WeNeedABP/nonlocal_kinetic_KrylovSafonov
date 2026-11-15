# Independent audit: sparse C1 full-band candidate search

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.

**Verdict: NO_GAP_FOUND in the stated floating candidate-search algebra and scope.**
This is not a continuum residual certificate, an optimality certificate, or
a target counterexample. No source code was edited in this audit.

## Exact version

The complete code read was
`../code/piecewise_c1_full_band_inverse_search.py`, Git blob
`8571bcf7e7041160a628b9ee63d0102e42ed5bfc`.
The full Cauchy symbol and support conventions were checked against the
already audited FRC/IRC/SCM formulas, not inferred from the sampled search
output. The code's saved calibration
`../results/piecewise_c1_search_algebra_calibration.json` reports the
independent mixed cubic profile test by its author; its status remains
floating arithmetic.

## Algebra checked

1. For uniform physical interval length h=1/K, the unknown arrays are
   U_j and W_j=h V_j/3. The four Bernstein controls are exactly
   U_j, U_j+W_j, U_(j+1)-W_(j+1), U_(j+1). The implemented local weights
   `(B0+B1, B1, B2+B3, -B2)` and their K-scaled derivatives therefore give
   the correct physical f and f_t. Shared nodal W gives the same physical
   derivative 3K W at both sides of every knot.
2. The phase is n theta + pi m v/R, with theta=2 pi frequency x.
   `dx` is the physical x derivative. The matrix transport is f_t+v f_x,
   including the actual v coordinate, rather than a periodic surrogate
   for v on the target interval.
3. Each complete mark band has J_b(m)=-S_b(m)>=0, where
   J_b=(m Delta theta+2 sum_(k=1)^(m-1)(m-k) Delta sin(k theta)/k)/R.
   The bands partition the entire periodized Cauchy mark interval and
   sum to pi |m|/R. Thus no small-jump cutoff or tail quadrature occurs
   in this finite-band algebra. Their evaluation here is floating.
4. With P_b=sum_modes J_b(|m|) f_mode and
   B=f_t+v f_x-cL_0f, the exact finite-band pointwise residual is
   (|B|-d sum_b |P_b|)_+. A sign array frozen from the preceding iterate
   supplies the valid support minorant sum_b sign(P_b_old) P_b_new.
   Both implemented LP rows are precisely
   B_new-d support<=H and -B_new-d support<=H. They majorize the actual
   finite-band residual at the selected points. The initial zero
   support is also a valid minorant.
5. The norm LP checks every shared endpoint and each interior Bernstein
   control on a complete tensor phase grid. Its factor is the reciprocal
   of the audited exact Fejer reconstruction factor
   N_x/(N_x-2M_x) times N_v/(N_v-2M_v). Positivity of Bernstein weights
   then bounds the whole time profile in exact arithmetic. The reported
   value is appropriately called an estimate because this LP and its
   trigonometric evaluations are floating.
6. Coarse source constraints and the independently evaluated finer
   source grid include every time piece and every knot, as well as the
   full velocity chart [-1,1]. Adding violated fine-grid points does
   not turn that finite set into a continuum estimate. The saved output
   explicitly retains this limitation and does not call stagnation a
   proof of global optimality.
7. Export rationalizes each shared U_j,W_j once and forms its four
   controls by exact rational additions/subtractions. This preserves
   exact physical C1 matching. Independently rounding four controls
   would not have done so. The exported exact profile and its actual
   oscillation/source/norm are subsequently checked by the separate
   exact wrapper; the LP target equation itself is not promoted to an
   exact rational oscillation claim.

## Independent numerical and exact checks

I recomputed the Hermite transport directly from the four elementary
cubic Hermite polynomials, independently of `time_data`, on 100 random
points and all six knots of a five-piece profile. The largest absolute
floating discrepancy was 4.55e-13. I separately recomputed both signed
support branches from the grouped full-band sums; the largest discrepancy
with the sparse LP rows was 5.69e-13. Exact exported Fourier controls
passed all four rational value and physical-derivative knot checks.

`Space.matrix` constructs a CSR array from a view and calls
`eliminate_zeros`; this may mutate that supplied array while compacting
zeros. Production calls consume each such array only once, and the
audit found no resulting production dependency. Independent checks that
reuse an input array must copy it first. An initial audit scratch check
that reused a consumed transport array was corrected for this reason;
it was not a source-algebra failure.

## Precise limitations

The ansatz is a real cosine span cos(n theta+m phi), so it is invariant
under simultaneous (x,v)->(-x,-v); it is not a complete real Fourier
ansatz. More than one spatial harmonic and the included spatial mean
are allowed, so the one-mode reduction OSM does not automatically apply.
The fixed finite band library remains inside the HHC proper class.
A proposed asymptotic target refutation would need growing effective
complexity, one fixed structural tuple, and independently certified
complete source/norm/oscillation estimates beating every exponent.

The exact C1 wrapper is audited separately in
`alternate_audit_piecewise_c1_complete_source_wrapper.md`.
