# Independent audit of GAP34's native pair barrier and current-core clock gain

Date: 20 November 2026. Auditor: `/root/duality_bridge`.
Audited candidate: `notes/mollification_global_arithmetic_height_pair_barrier.md`,
exact blob **1d0b18639888913d2b5d41dc89ba2df8a4af8664**.
Verdict: **NO_GAP_FOUND in G1--23 within their stated finite-stage and
conditional-current-core scope.** The complementary terms explicitly retained
in G8 remain obligations; this audit does not remove them.

## Exact sources checked

I read the complete candidate and the complete frozen ZBU32 source
`research/2026-11-19-morning-continuation/notes/native_zero_birth_union_source_budget.md`,
blob **13364903477669cc33c67f721b252a011b191c57**, through the repository connector.
The literal ZDH source is **5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78**.
The PMG34 input **28ecbbb53a0fecdf012b5ba90d9ef59907bf3587** is my proved
posterior-mean bridge note, independently audited in
**526efea6ae6565d0272042cfd52b012b9bbfb41f**. The scalar MSG34 input
**616a33b81a313985455bd5f4588a0ac6f3de2456** was independently audited in
my **4d3e3031f734ab0632bfa5e605ff0b26a540d677**.

## Algebra and original-carrier checks

1. ZBU3--6 give the separate lower bounds
   `G_i>=exp(-c0 alpha)-1`, the full-box approximation error delta_j,
   and the literal exterior correction
   `E_j=delta_j+2M_j[chi(v/R_j)+chi(x/R_j)]`.
   Inside the full approximation box the two delta_j losses really
   cancel the two constant corrections. Outside it, either colour's
   own height is at least `[M_j+exp(-c0 alpha)-1]/alpha`, which exceeds
   the maximum positive pair barrier. Thus G4 is global for these
   complete classical heights. No receiving cutoff is silently imposed.

2. The cap inequality follows from subadditivity of the increasing
   concave function `rho_M(h)=Mh/(M+h)` with rho_M(0)=0. The finite-M
   floor is kept, and the argument never exchanges the prescribed cap
   and native limits.

3. In PMG5 the transported variance theta lies in a fixed multiple of
   the ORIGINAL Q. Comparing centered Gaussian densities lets every
   row dominate one common Gaussian of variance `c_q Q(1-s)` with a
   structural coefficient. The simultaneous common velocity shift
   leaves the actual same-time metric invariant. Consequently G8 is
   valid even when the two rows and full auxiliary histories differ.
   It uses a genuine lower bound for each conditional endpoint kernel,
   rather than pretending that the two endpoint laws coincide.

4. To get G10, first choose a strictly smaller common Gaussian
   covariance and move its center to the midpoint. Completing the
   square costs at most `C exp(C|V0-V1|^2/q)` uniformly in the receiving
   variable. Its total mass is one. Hence the displayed lower bound
   with `c exp(-C|V0-V1|^2/q)` is justified with constants independent
   of all fractions and marks. This is a spatial-only barrier on a
   velocity-matched pair, not an unconditional spatial separation.

5. The exact posterior pair has mass `N_event(y)/sqrt(n0 n1)` on an
   event. Both `N_event<=n0 n1` and the feature-product estimate hold.
   Therefore `N_event/e<=sqrt(N_event)` proves G13 after raw-output
   Cauchy--Schwarz. The argument never invokes a raw or mixed-posterior
   logarithmic Sobolev inequality.

## Gaussian geometry and Palm normalization

The full observation covariance is twice the heat matrix. With
`beta=S1/(S0+q)`, the spatial residual `N_x+beta N_v` has variance
`2bD_q`; its covariance with N_v is zero. If both ACTUAL current
velocities are in the radius-V ball and `2rV<=delta/2`, a spatial
separation larger than delta gives deterministic regressed separation
at least delta/2. One of the two Gaussian residuals is then at least
delta/4. Cauchy--Schwarz restricted to each core population gives the
square root of the TWO actual core masses, times the Gaussian tail.
This verifies G16 without replacing a posterior event by independent
colour samples.

PMG's current density has supremum `C(theta s)^(-d/2)`. Integrating any
translated radius-V ball proves G17 with `Qs`, not Q and not the
remaining variance q. The incoming velocity need not be bounded.

For `eta=Qs` and `q=Q-eta`, the fraction measure `Q ds` is exactly
`deta`. The scalar Palm carrier is thus

    c_a (q+eta)^(-1-a) d eta d q.

For every `0<gamma<min(1,d/2)`, the inequality
`min(1,V^d eta^(-d/2))<=V^(2gamma)eta^(-gamma)` and the beta integral
produce the power `q^(-a-gamma)` in G19. The restriction gamma<1 is
necessary at eta=0 and has not been dropped.

Finally `D_q-K<=r^2 min(q,S0)` implies that its h-superlevel set has
both q and S0 above h/r^2. The q integral then costs
`C V^(2gamma)(h/r^2)^(-a-gamma)`, and the future stable tail costs
`Cr(h/r^2)^(-a)`. This is G20. For K, discarding the core improvement
and using `c0>=K/r^2` gives G21 from the trimmed-clock two-contribution
tail. Layer cake applied to the conditional Gaussian exponential
therefore gives exactly the b and r powers in G22. The observer factor
1/b is retained throughout.

## Remaining premises and boundaries of this audit

The bound G22 is a bound on the actual current-core, spatial-far part.
The unbounded-current-velocity complement is exactly G23 with the
actual output first variations. A fixed small raw tail probability
cannot simply be integrated against the singular score. The
future-dominant remainder of G15 is likewise not absent. No claim that
these two remainders are controlled by the available source, or that
the complete history is a strict fraction of coarse communication,
follows from the audited estimates.

PMG's global conditional receiving bound and stationary SDR's bounded-
Gaussian-tilt posterior estimate are different properties of different
valid auxiliary bridges. GAP34 uses the former only. It does not
transplant PSR34's posterior entropy estimate into PMG without proof.
