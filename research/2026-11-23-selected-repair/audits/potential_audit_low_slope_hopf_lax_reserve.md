# Independent audit of the nonlinear low-slope Hopf--Lax reserve

Date: 23 November 2026 UTC. Auditor: `/root/repository_history`.
Candidate: HLC37,
`notes/challenge_low_slope_hopf_lax_fractional_reserve.md`.
Exact candidate blob: `fbe5ad7ecd862b228d257bdae10d96aec1f4f9f3`.
Verdict: **NO_GAP_FOUND** in the stated fixed-data periodic critical-limit
scope. This audit does not certify a uniform finite-p or native-history
comparison.

## Source and independence

I read the complete candidate and its GBF37 current source, exact
`5dbd13c471136738fe1439a6da5b4061959399d9`, together with GTE37,
exact `e6613c15b622ab91e86414378525c3866bfd84d5`. My parallel
CBM/CSV/CAP work studies fixed finite critical mixtures by a different
pair translation argument. I did not supply HLC's periodic Jacobian,
integration-by-parts identity, or low-slope quadratic estimate.
The candidate author supplied shared GBF identities earlier; that
shared foundation is not presented as an independent discovery here.

## Reconstructed checks

1. The assumption `1+b''>=eta>0` makes `x=c+b'(c)` a global
   increasing diffeomorphism of the periodic lift. It is the unique
   minimum of `b(c)+(x-c)^2/2`, including all lifts. The forward
   minimum has Hessian `1+b''`, while the inverse maximum has
   `1-q''=1/(1+b'')`. Thus both Laplace expansions are uniformly
   nondegenerate for the fixed candidate data.

2. I reconstructed the amplified source limit rather than replacing
   it by the original uniform measure. The first convolution gives
   `A_p=e^(-q/p)(1+b'')^(-1/2)(1+O(p))`. In the second convolution,
   the old power supplies one factor `(1+b'')^(1/2)` and the outer
   stationary point supplies the other. After multiplying by
   `g_p=e^(-b/p)`, the exact limit is
   `W=e^(-b-b'^2/2)(1+b'')`. This verifies H9 and the mass/Fisher
   limits H10. The differentiated first Laplace expansion follows
   from the same unique stationary point at the stated C^4 fixed
   regularity.

3. With `alpha=e^(-b/2)`, `v=b'`, and
   `Theta(v)=int_0^v e^(-s^2/2)ds`, I independently integrated
   `alpha alpha_h (Theta(v))'` by parts. Its derivative contribution
   is `(v+v_h)Theta(v)/2`. Adding the shifted reverse mark yields
   exactly H12, including the coefficient one half and the sign of
   `(v-v_h)(Theta(v)-Theta(v_h))`. Periodicity removes every boundary
   term; no finite stable mark has been discarded.

4. The low-slope bound is quantitative. On `|v|<=1/4`,
   `Phi''>=exp(-1/32)` and `|(sqrt(Phi))'|<=1/8`, so the difference
   in H14 is at least
   `[exp(-1/32)/2-1/64](v-v_h)^2`, which exceeds the stated
   `7(v-v_h)^2/16`. To check H15 explicitly, write its square as
   `sqrt(Phi(v))(alpha-alpha_h)+alpha_h Delta sqrt(Phi)` and use
   `(x+y)^2>=x^2/2-y^2` and
   `alpha_h^2<=2alpha alpha_h+(alpha-alpha_h)^2`.
   The resulting coefficients exceed one quarter. Finally
   `alpha'=-alpha v/2` gives the stated one-eighth simultaneous
   control of the function and its derivative increments.

5. Under the stated stable normalization, the integrated squared
   increment has Fourier multiplier `2|xi|^sigma`. Therefore H15
   gives one quarter of
   `(|xi|^sigma+|xi|^(sigma+2))|alpha_hat|^2`, which dominates
   one quarter of `|xi|^2|alpha_hat|^2` at every frequency and for
   every period. This verifies the full-mark step H16 for every
   `0<sigma<2`.

6. The final Fisher comparison keeps the Jacobian once more.
   For `Psi(v)=int_0^v s^2 exp(-s^2/2)ds`, periodic integration by
   parts gives the positive term `v Psi(v)`. Since
   `|Psi(v)|<=|v|^3/3`, the candidate bound
   `V<=(49/48)int e^(-b)v^2=(49/12)int|alpha'|^2` is valid.
   Together with H16 this gives the stronger numerical ratio
   `J>=3V/49`, so the displayed safe `J>=V/32` holds.

7. The prelimit relaxed current is nonnegative by GBF at every
   mark. Fatou can therefore pass to the full stable measure using
   the fixed-mark limit, without an unjustified uniform small-mark
   estimate. The Fisher scaling is also correct: with `Gamma=p`
   and `L=1`, `p^(sigma/2)kappa^(sigma-2)V_p=p V_p`.

## Limits of the verdict

The proof is for one periodic uniform-base slot, a fixed smooth
nonconstant feature cost, the explicit low-slope and nondegeneracy
conditions, and the critical limit p tending to zero. Its constants
in the limiting reserve do not depend on the period or common cost
offset, but the Laplace error may depend on the fixed profile and
nondegeneracy. No uniform varying-prior passage, Euclidean finite
source approximation, rough selected row, source-feasible native
history, or completed physical-minus-copy inequality is certified.
The candidate states each of these restrictions accurately.
