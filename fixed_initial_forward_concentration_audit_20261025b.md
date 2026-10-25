# Audit: fixed smooth initial data and forward receiving concentration

CANDIDATE_VERSION: `fixed_initial_forward_concentration_20261025b.md`, Git blob `911a7235853c9db0af76ad7f115d1c3bafa243b9`, SHA-256 `b8776ac71ddb0cf61a040f80a51298edab5aaef0e5d8e1b6d7e6ba734965f58d`.

DEPENDENCIES_READ: `invariant_measure_probe.md`, blob `bd1463920a21a6f245ddf3c9b167cb5a94b6b4b1`, especially Section 2, IM2 and IM3; and `invariant_audit.md`, blob `831350201df8020520eabdd56eb2f9544b69dccb`. Their current bytes match the candidate's references. IM2 permits a fresh finite frequency list for each final (N); this quantifier is retained. The older audit expressly did not establish a fixed-initial-density result.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate mathematical reconstruction by `/root/extremal_profiles/audit_profile_numerics`, after reading the entire frozen candidate and the indicated source material. Only this audit file was written. This is additional review, not formal verification.

VERDICT: **NO_GAP_FOUND** in FIC1–FIC4 and the stated fixed-initial, forward receiving/occupation conclusion. The extension beyond IM3 is valid: invariant measures are used only as comparison laws in the mixing estimate; the actual initial density is the same fixed smooth function throughout.

## Exact theorem and order of choices

Fix (0<\sigma<2), (0<\lambda<\Lambda), the two probability densities (g,\varphi\in C_c^\infty((-1,1))), and (0<\tau<T<\infty). There is one integer (M), fixed in (N), and a sequence of admissible real-velocity kernels with this exact ellipticity tuple such that their laws, started from \(\varphi(x)g(v)\), put at least (1/2) mass on sets (B_N) of vanishing area inside one fixed bounded phase domain, at every (t\in[\tau,T]), even after killing at that domain's boundary. The resulting receiving densities and occupation densities are not uniformly integrable. The sequence may depend on the time window through (M); uniformity down to (t=0) is not asserted.

The proof chooses (M) after \(\tau\), then a radius (R) using only (T,\sigma,\Lambda\) and the fixed support bound, and finally takes (N) sufficiently large. No initial density, ellipticity constant, or radius changes with (N).

## 1. Uniform reset mixing for arbitrary initial laws

All increment shells lie in \(|z|<2\). The kernel on \([2\pi,4\pi)\) is therefore exactly \(a_0|z|^{-1-\sigma}\) and dominates the constant \(c=a_0(4\pi)^{-1-\sigma}\). Integrating this constant over an interval of one circle period gives

\[
c\int_{2\pi}^{4\pi}[f(y+z)-f(y)]\,dz
=\gamma(Hf-f(y)),\qquad \gamma=2\pi c.
\]

The remainder is a nonnegative finite-rate large-jump kernel together with the additive small-jump process. Subtracting this component need not preserve increment evenness of the remainder, but this causes no problem: it is subtracted only from the uncompensated finite-rate part, and the sum still has the original generator.

Use a common reset clock and common Haar **destination**, not a common increment. Before the first reset, couple the copies arbitrarily; afterward, common small-jump noise and common proposal/acceptance randomness keep them identical. The mismatch probability is at most (e^{-\gamma t}). The coupling inequality with the candidate's total-variation convention gives (3) for every initial law, including the pushforward of the fixed (g). Neither the frequency count nor the distribution of the initial phase enters \(\gamma\). Taking the second initial law to be invariant is legitimate and introduces no invariant-law assumption on the first copy.

## 2. Fixed microscopic acceleration and unchanged coefficients

The scaled coefficient is exactly

\[
b_N(Mv,Mw)=a_0+\varepsilon\sum_{j=1}^N
 1_{\{1/(Mn_j)\le|w|<2/(Mn_j)\}}\cos(Mn_jv).
\]

The shells remain disjoint, the coefficient remains increment-even and in \([\lambda,\Lambda]\), and the process exists for every finite (N) by the same interlacing construction. Its additive small-jump cutoff is now \(\min_j1/(Mn_j)>0\); the dominating proposal rate can depend on (N,M), but is finite. No uniform proposal-count bound is used.

The substitution (z=Mw) in the symmetric principal-value integral gives the exact multiplier (M^\sigma). It creates no extra drift: symmetric finite-annulus compensators vanish. Periodicity makes (Mv\bmod2\pi\) a Markov projection, and the explicit construction/core characterization identifies its semigroup with (P^N_{M^\sigma t}\). Thus one (M) with \(\gamma M^\sigma\tau\ge\log8\) suffices for the entire (N)-sequence. Combining uniform mixing with IM2 yields (7), without requiring the projected initial density to be Haar.

## 3. Compact real lift, absolute continuity and density consequences

For the real process, split accepted jumps at (R/2\). The large-jump probability is bounded by
\(T\Lambda\int_{|w|>R/2}|w|^{-1-\sigma}\,dw\).
The compensated smaller-jump martingale has expected quadratic variation bounded by
\(T\Lambda\int_{|w|\le R/2}w^2|w|^{-1-\sigma}\,dw\).
Both bounds use only the original upper kernel bound. Increment evenness cancels the truncation drift on every finite symmetric annulus. On no large jump, (V_t=V_0+M_t\), with \(|V_0|<1\). Doob's inequality, using (R-1\ge3R/4\) for (R>4\), proves (8) uniformly in both (N) and the scaling integer (M\).

The period \(\ell=2\pi/M\) is fixed. Counting intersecting cells gives precisely
\(|A_N|\le(2R+2\ell)H(E_N)\to0\).
At every (t\in[\tau,T]\), intersecting the modulo-concentration event with (G_N\) loses at most another (1/8\), giving
\(P(V_t\in A_N,G_N)\ge3/4-36/(m^2N)\).
For example (N\ge144/m^2\) ensures the claimed (1/2\) lower bound. This is a uniform bound for each time, not a claim that every path remains in (A_N\) throughout the window.

Absolute continuity follows directly from finite interlacing. Given a proposed increment (w\), the density update is the sum of its rejected part \((1-p(v,w))f(v)\) and its translated accepted part \(p(v-w,w)f(v-w)\). Additive evolution between proposals is convolution. Integrating over proposal histories preserves absolute continuity. This argument does not require a uniform bound on the densities or their derivatives.

Hölder's inequality gives \(\|f_{N,t}\|_p\ge\tfrac12|A_N|^{-(1-1/p)}\) for every fixed (p>1\). Jensen gives (12), since \(f\log_+f\ge f\log f\); for small \(|A_N|\), its right side is at least \(\tfrac12\log(1/(2|A_N|))\). Both divergences are uniform over the fixed window.

## 4. Literal kinetic transport and killing

Taking independent (X_0\sim\varphi\) and defining \(X_t=X_0+\int_0^tV_r\,dr\) uses genuine real velocity. The generator is \(v\partial_x+\mathscr L_N^{(M)}\). On (G_N\), the entire path through time (T\) lies in the strictly smaller rectangle \([-1-TR,1+TR]\times[-R,R]\), hence remains inside the fixed open domain (D\). Therefore the event used in (11) is contained in the killed event in (14). Tonelli then proves (15).

For full-phase absolute continuity, condition on each additive small-jump path between proposals. The phase evolution over duration (a\) is
\((x,v)\mapsto(x+av+c_1,v+c_2)\), an affine map of determinant one. Proposal acceptance/rejection multiplies densities and translates velocity. Finite compositions and mixtures preserve absolute continuity. The killed law is dominated by the unrestricted law at each time, so it is also absolutely continuous. Fubini gives the same conclusion for spacetime occupation measures.

Since \(|[\tau,T]\times B_N|\to0\) while the killed occupation mass there is at least \((T-\tau)/2\), uniform integrability on this fixed bounded cylinder fails. This conclusion is stronger than merely unbounded entropy and has the same fixed smooth initial phase density for every (N\).

SCOPE_LIMITS: this is a receiving-law obstruction in velocity/full phase. It neither produces irregular dependence on the starting point for bounded backward solutions nor proves concentration of the projected position law. Dropping the small velocity factor from (B_N\) destroys the small-area argument. No position-only occupation result, single sequence uniform down to time zero, or resolution of the target follows from this audit.

MOST_FRAGILE_STEP_RECONSTRUCTED: arbitrary-initial reset coupling plus fixed (M^\sigma\) acceleration, followed by a real-velocity tail estimate that remains independent of (M,N\). No circular use of initially concentrated data remains.

ISSUES: no material gap or required repair found in the frozen candidate.

## Freshness revalidation: provenance/scope-only revision

Revalidated candidate: Git blob `250b9711a583fab99f4065d3afe7f30d28383f69`, SHA-256 `6ca120971e82299722b30eac131fb44cd57e1251dd4b656701c10134ad3cbcf8`.

The author revised only the final scope section to acknowledge the earlier FT1–FT2 fixed-bounded-seed, time-averaged obstruction in `finite_time_nonconcentration.md`, and to identify the present distinctions: a smooth compact seed, concentration at every time in a window bounded away from zero, and explicit killing. The reviewer inspected the revised section and verified the edit exactly: replacing that section with its originally reviewed wording recovers candidate Git blob `911a7235853c9db0af76ad7f115d1c3bafa243b9`. Thus all theorem statements and proof bytes preceding the scope section are unchanged. The prior FT file itself was not independently reviewed here; this audit makes no novelty claim.

The revised scope preserves all exclusions and quantifiers. **NO_GAP_FOUND** remains the verdict for the revalidated candidate.
