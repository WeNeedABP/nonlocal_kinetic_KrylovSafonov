# Independent audit of the Gaussian negative-kernel score clock

Date: 23 November 2026. Reviewer: `/root/proof_frontier`.
Candidate: [potential_gaussian_negative_kernel_score_clock.md](../notes/potential_gaussian_negative_kernel_score_clock.md), **GSC37**, exact Git blob **ce1767a307c609feac6bdcec4697eb7304b337fa** (13309 bytes).
Verdict: **NO_GAP_FOUND in the full-mark kernel bound, actual fixed-output conditional clock, and stated finite potential moments.** No complete corrected-current or propagation estimate is established by this audit.

## 1. Scope and complete inputs read

I read the full GSC candidate and RGC37 at exact blob `a2f0a7e6c755c3016a639dc9f61ec1aa20dafbeb`, including the frozen-loss representation used in S19. I also read the complete RTO35 source/audit `b892602da21bb595d11a16dc13a3cc885e57455c` / `caab12ddf955da4c6ca0d67e6c979a8bfb7967ba`, CFC35 source `9b4d41fb047eb8281481c3d0de39505b6f4ad87a`, and BRC36 source/audit `616ab8553e696b62425563e66f8bc9717fc017f1` / `18786ce0cf0225a39c3fe1e7847c599dc2d6c717`.

The inherited terminal-ball estimate is used for actual predictable even rows after a deterministic scalar jump/time change, at its stated TPD scope. This audit reconstructs that application rather than independently proving the entire TPD theorem.

## 2. Full Gaussian negative part and score decay

Subtracting the Gaussian exponents at the two physical receivers gives

\[
 \frac{\delta_{Lw}^2K(y-z)}{K(y-z)}
 =2\{e^{-\kappa^2|w|^2/2}\cosh(\kappa\xi\cdot w)-1\}.
\]

The negative part and the paired factor `nu/2` therefore give exactly the declared nonnegative integral S2. Rescaling `u=kappa w` supplies `kappa^sigma`. No signed positive tail is removed from a current in making this definition.

For large `R=|xi|`, the small-radius negative set satisfies `log cosh(R rho omega_1)<rho^2/2`. Since its argument then lies in a fixed bounded range, the quadratic lower bound on log cosh forces the angular band `|omega_1|<=C/R`. Its measure is `O(1/R)` in dimensions at least two; in dimension one the band is empty for sufficiently large R. The remaining integrand is at most `C rho^2`, so the small-radius integral is finite for `sigma<2` and costs `O(1/R)`.

For `rho>=1`, the bound `log cosh s>=|s|-log 2` forces angular measure at most `C min(1,rho/R)`. This is also a valid upper bound in dimension one: any admissible direction then has `rho>=cR`. The intermediate radial integral is `C R^(-1)int_1^R rho^(-sigma)drho`; the full far tail is `O(R^(-sigma))`. These give precisely the three sharper decays stated in the candidate, and hence every strict exponent `r<min(1,sigma)` in S3.

## 3. Exact RTO score geometry

The RTO covariance is a sum of scalar isotropic variance marks times `L_uL_u^T`. After the current physical chart change and intrinsic rescaling it therefore has the scalar-block matrix S4. This is a property of this observer, not of arbitrary positive covariances.

Inverting its two-by-two scalar block gives the velocity block `S_2/Delta=g`. The cross-to-velocity ratio is `S_1/S_2=c`. Since `v>=v^2` on the future normalized interval `(0,1)`, c is at least one. The full positive-definiteness result gives `Delta>0`; the inverse covariance moments supply every fixed positive moment of g uniformly over the fixed intensity interval.

With the physical output reference `(bar x+t bar v,bar v)`, the source displacement is `(Y,W)`. Direct multiplication by the inverse block gives the score, up to sign,

\[
 h^{-1/\sigma}\sqrt g\,[W+cY/h].
\]

The sign is immaterial for the radial negative-part estimate. The reference output is fixed throughout the physical history, so `dY=Wdt` is an actual kinetic identity.

## 4. Conditional physical clock

For a fixed later time t, reveal only the independent observer parameters needed for its score. On `[S,t]`,

\[
 Z_s=(c/h)Y_s+[1+c(t-s)/h]W_s
\]

has zero continuous drift: the two transport derivatives cancel. Its velocity jump multiplier is positive and at least one. The deterministic change of jump scale followed by its deterministic stable time change leaves an actual predictable even row with the same ellipticity ratio and stable clock at least `t-S`.

Thus TPD applies uniformly in c, the starting phase and the fixed output, giving S10. Revealing an independent future observer does not reveal physical future noise or change the already-selected physical feedback.

After multiplying by `kappa^sigma`, the two bounds inside the minimum require moments `E g^(sigma/2)` and `E g^((sigma-b_0)/2)`. Both are finite, since `b_0<r<sigma`. Their minimum gives exactly S11. Its time integral is finite after the normalized substitution `(t-S)/(T-S)`. The bound is conditional at each honest physical starting stop.

The final observer averaging is necessary. The proof supplies no deterministic clock bound after conditioning on every arbitrary full observer realization; the candidate correctly excludes that stronger assertion.

## 5. Ordered-time moments with correlated covariances

Fix p ordered deterministic times and condition on the full independent observer N. Successive physical conditional expectations, starting with the last time, may use S10 with the preceding time as the stopping base. The earlier clock factors are measurable at that base. This bounds the physical expectation of the product by the product of the displayed factors F_j(N).

Hölder over N with exponent p then gives

\[
 \mathbb E_N\prod_{j=1}^p F_j
 \le\prod_{j=1}^p\|F_j\|_{L^p(N)}.
\]

No independence of the different covariance times is required. Applying the two separate bounds in the minimum before taking the Lp norm proves S13 from the corresponding finite g moments.

For each fixed preceding time, the last-time deterministic kernel has the same uniformly finite integral as in section 4. Iterating these integrals over the ordered simplex therefore gives a finite constant for every fixed p; the expansion of the pth power contributes p!. Nonnegative truncation and Tonelli justify this before the finiteness has been obtained.

This proves S12 but gives no uniform control of its growth with p. In particular it does not establish exponential moments of the unaveraged clock.

## 6. Actual potential, with its precise quantifiers

Jensen under the actual fixed-row future law turns S12 into `E_N P_N^p<=C_p` for every deterministic starting state, time and fixed output. For almost every N under each admitted entrance, the total future clock is integrable. Its ordinary conditional future potential has a cadlag class-D version and source minus the clock, with terminal value zero because the clock is a time integral and has no terminal atom.

The null set may be entrance dependent; no simultaneous everywhere differentiable version or uniform bound for every N is claimed. The potential is computed under the same already selected q and does not imply that q optimizes a functional modified with that potential.

## 7. Gaussian-weighted moment estimate

The coordinate change in S16 uses **only the deterministic intrinsic matrix** `D_h`: `y_phys=z+D_h r`. It does not whiten by the random Sigma. Thus for each fixed r the corresponding free-chart output y is deterministic, which is essential when applying the uniform `E_N P_N(t,z;y)^(2p)` estimate.

The Gaussian becomes `K_Sigma(r)`. Its squared density is bounded by

\[
 C(\det\Sigma)^{-1}\exp(-|r|^2/\|\Sigma\|).
\]

Away from zero, the elementary exponential bound yields `C_M|r|^(-2M)` times a product of a determinant inverse and a positive norm power. Cauchy--Schwarz pays that product using the available full inverse covariance and positive covariance moments. Near zero the determinant inverse moment alone suffices. Taking square roots proves S18 with any fixed `M>n`.

Cauchy--Schwarz in N now bounds `E_N[K_Sigma(r)P_N^p]` by the integrable right side of S18 times the uniform `2p` potential moment. Integrating r proves S16, with the covariance/potential correlation fully retained.

The joint measure with density `K_(Gamma_t(N))(y-Z_free)` in `(N,y)` has mass one. Jensen for the convex function `exp(-gamma x)` therefore gives S17 from the p=1 estimate. This is an averaged row-mass lower bound only, as the source states.

## 8. Frozen-current domination and remaining completion

The frozen source loss L_0 is nonnegative. Changing the output variable in its paired decision increments places the physical mark on K, and its negative part is exactly controlled by S2. This proves S19 for the actual source-dependent excess row, with every mark and the same old decision retained. A common height shift multiplies the frozen loss by the same common factor and does not alter this comparison.

Neither S9 nor S17 permits multiplying an unweighted clock estimate by the instantaneous weighted gap. The kernel, old decision and potential share the observer realization, and the output cannot be resampled at each time and then treated as the fixed reference of section 4.

The complete derivative of a corrected observable still needs its physical potential receivers, original cap constraints, covariance dependence, baseline and any spent decision reserve. GSC supplies substantial legal clock/potential resources but does not perform that completion or resolve the native selected-history estimate.
