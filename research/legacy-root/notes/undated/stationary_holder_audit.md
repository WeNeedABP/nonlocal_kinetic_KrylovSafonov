# Independent audit of the stationary one-dimensional Holder theorem

## Procedure Section 9 record

**CANDIDATE_VERSION:** Complete ST1–ST6 in `stationary_holder.md`, frozen Git blob `6284deb73f74ef832b40ac7e9d3773ce692776c7`, read completely and hash-verified. The crossing dependencies SCG2–SCG4 were inspected in `stationary_crossing_gap.md`, current blob `fc8c32f0e09710a61a838c2486fe350408dd276f`. The complete tail induction NB2 was inspected in `nonlocal_bridge.md`, blob `98b0ccf67dd52113fa215e4a5e93707b4d44edf3`. The research procedure remains unchanged at `64805277286a091ae28f0cbea6b485e5fb8ce8d3`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate LLM reviewer `/root/small_contrast_independent_audit`, on 2026-10-24. The reviewer recovered the relevant summary entries, retained the exact target and completely read procedure from the preceding tasks, read the complete frozen candidate, and reconstructed the load-bearing crossing, stopping, tail, rescaling and patching steps. Previous project status labels were visible, so this was not a pristine blinded review. I did not author or edit the candidate and requested no repair. I independently retrieved the cited primary paper, checked its displayed version, read the theorem and operator definitions, and inspected PDF images of the relevant pages. No formal proof assistant, outside expert, or numerical certificate was used.

**SCOPE_CHECKED_AND_NOT_CHECKED:** The full stationary theorem ST1–ST6 in one spatial and one velocity dimension, for every `0<sigma=2s<2` and arbitrary fixed positive `lambda<=Lambda`. The kernel may depend arbitrarily measurably on the base and increment, subject to increment evenness and the stated pointwise bounds. The function has the explicit local `C1(x)/C2(v)` classical regularity and is bounded on the entire receiving-velocity strip. The hypothesis and source bound may hold almost everywhere, and the conclusion retains the essential solution/source norms. The theorem establishes the stated kinetic-distance power estimate, and hence the Euclidean interior Holder estimate, for stationary solutions.

This is not an audit or proof of the unrestricted physical-time-dependent target, a higher-dimensional stationary theorem, a fixed-terminal transition minorization, or a hitting theorem for moving spacetime sets. No infinite-rate rough-kernel limit is presumed.

**VERDICT: NO_GAP_FOUND** for the complete frozen stationary partial theorem in that scope.

**ISSUES:** No material gap or required correction found. The distinction between a fixed phase-space target set and a time-dependent target set is essential. The nonzero-velocity step correctly treats the original x-coordinate as a signed new time, keeps the multiplier positive, and cuts off before using the external theorem. The proof does not require invariance of stationarity under velocity translation.

**MOST_FRAGILE_STEP_RECONSTRUCTED:** The coarea lower bound for occupation along a controlled spatial crossing is converted into an unconditional fixed-set hitting probability by subtracting only the portion after the first hit. The compensator identity is then applied without conditioning on the crossing event. The resulting oscillation lemma has global receiving-velocity control, allowing the tail-safe induction. Away from zero velocity, the small amplitude supplied by that induction controls the transformed exterior growth; cutting it off preserves a structural source bound and satisfies all hypotheses of the independently inspected parabolic theorem.

**SOURCE_AND_HYPOTHESIS_CHECKS:** The source is Chang Lara–Davila, arXiv:1109.3247v2, dated 16 May 2012. I independently opened [the primary PDF](https://arxiv.org/pdf/1109.3247), which displays that version, and inspected the normalization, Section 2.3 and Theorem 5.1. The versioned PDF URL initially failed in the retrieval tool; the unversioned primary PDF succeeded and supplied the displayed v2. The exact application is checked in Section 6 below. SCG/NB labels were navigation only; their relevant proof steps and their adaptations were reconstructed. No secondary source or search snippet is used to certify the external theorem.

## 1. Scope and essential norms

Clipping f to its essential bound changes no interior value or derivative because f is continuous there. By Fubini, for almost every x it changes no receiving-velocity integral, so the extremal sandwich remains valid almost everywhere. This justifies every subsequent global pointwise bound while preserving the essential norm. The case `M+H=0` is immediate.

A stationary solution of the original equation has `Tf=v f_x`. Its extremal sandwich and constant error bound are independent of physical time. Fubini therefore gives the assumed phase-space inequality even if the original coefficient and source depend on physical time. The auxiliary processes below use an auxiliary duration for the stationary generator; they consume no physical-time margin.

## 2. Controlled crossing with the actual small noise

Under the drift `dX=-V dt`, the two prescribed marks give velocity u after time 1/8 and velocity `-2u` after time 1/2. Thus `X_(3/8)=-u/4`, `X_(1/2)=-3u/8`, and `X_1=5u/8`. These identities confirm the signs and crossing margins. The velocity and spatial paths stay well inside D. Choosing rho small controls both the initial position and the accumulated error from the initial velocity; fixed small time/mark neighborhoods preserve the strict inequalities.

For fixed `r>zeta`, jumps larger than r can be driven by an independent proposal process of intensity `Lambda nu`, with state-dependent acceptance `k/Lambda`. Requiring exactly two proposals in the prescribed windows and forcing both uniforms below `lambda/Lambda` gives a positive probability independent of the coefficient and zeta. Both jumps then occur in the actual process regardless of its prior small-noise path.

Conditional on the entire large-proposal configuration, the smaller independent drivers still generate an adapted accepted small-jump martingale. The additive baseline below zeta and the finite residual above zeta together have even predictable intensity bounded by Lambda. Thus their conditional quadratic variation is at most `C Lambda r^(2-sigma)`, and the maximal inequality gives the displayed conditional second-moment bound. Evenness removes the annular compensator drift. No conditioning on future accepted small jumps is introduced.

The actual velocity error relative to the skeleton is the small martingale, and its spatial error is its time integral. Choosing r sufficiently small makes conditional probability at least one half preserve the skeleton margins. Multiplication by the large-proposal probability proves a structural `p_E>0`. This construction verifies actual path confinement and the speed bound; it is not an approximation of state-dependent continuation by free motion.

## 3. Coarea, first hits and the oscillation lemma

For closed `A` in the smaller rectangle, its fiber measure h_A is Borel, supported in the smaller spatial interval, and bounded by `2rho`. On the crossing event, apply the one-dimensional chain rule to the Lipschitz primitive of h_A between the two crossing times. Equivalently use the area formula. The exceptional set of spatial differentiability has no contribution after multiplication by `|X'|`. Since `|X'|<=1/2`,

\[
 \int_0^1h_A(X_t)\,dt
 \ge2\int_{-\rho^{1+\sigma}}^{\rho^{1+\sigma}}h_A(x)\,dx
 =2|A|.
\]

No monotonicity of the path is needed. On the crossing event there is no domain exit. Stopping at the first hit can remove at most `2rho` of this integral on each hit path. Taking expectations therefore yields `2p_E|A|-2rho P_A` as the lower bound for stopped occupation. This step does not condition a later compensation identity on the crossing event.

Before the stop, the current velocity has magnitude below one half and the target fiber velocities have magnitude at most rho. Their separation is less than one, so the full elliptic jump density bounds the arrival intensity below by `lambda h_A(X)`. The landing count before and including the first-hit/domain/horizon stop is at most one and bounded by the hit indicator. The stopped indicator is predictable; restricting increments away from zero and infinity first makes its compensation formula immediate. Monotone convergence removes these restrictions. A landing in A cannot be a domain exit because A is strictly inside D. Closedness and right continuity make a finite hitting debut attained. Thus

\[
 P_A\ge\lambda\mathbb E\int_0^\tau h_A(X_t)\,dt
 \quad\Longrightarrow\quad
 P_A\ge\frac{2\lambda p_E}{1+2\rho\lambda}|A|.
\]

For the oscillation lemma, one closed sign set in the smaller rectangle has at least half its measure. If it is the lower set, `W=1-u` is nonnegative globally. The compact velocity cutoff satisfies `G<=W` everywhere and equals W at each comparison base. Consequently `L_kG<=L_kW` for every admissible k, and

\[
 vG_x-M^-G\ge-vu_x+M^+u\ge-\varepsilon.
\]

The cutoff removes the nonclassical exterior velocity data. Local second differences and bounded tails make the new extremal expression continuous, so this inequality holds everywhere. Its exact minimizing Borel even coefficient, with the prescribed constant small-jump replacement, has an error tending uniformly to zero on the comparison square for this fixed u.

The resulting actual generator satisfies `AG<=epsilon+e_zeta`. Its own stopped Dynkin identity gives `G(start)>=E G(stop)-(epsilon+e_zeta)`. The stopped value is globally nonnegative and at least one on the hit event. Combining the preceding hitting bound and then sending zeta to zero gives the stated one-sided improvement. The opposite sign case is identical with `1+u`. The numerical choices `epsilon0=p_*/2`, `delta_*=p_*/4` give exactly the displayed oscillation reduction. No derivative-dependent constant survives the cutoff limit.

## 4. Zero-velocity iteration and velocity tails

Stationary scaling centered at `(x0,0)` preserves the kernel class and multiplies the source by `r^sigma`. It is not a Galilean velocity translation. The interval induction is valid with `q=rho/2`: nested intervals of radii `a_k=q^(k beta)` confine the solution on the smaller kinetic rectangles.

For a receiving velocity between successive old scales, its base spatial coordinate already lies in every relevant older spatial projection. Nesting therefore gives `|u-m_k|<=2a_j-a_k`, and hence the full tail envelope

\[
 |u_k(X,V)|\le2q^{-\beta}\max(1,|V|)^\beta-1.
\]

Beyond the original unit velocity scale the same bound follows from the initial global strip bound and `|m_k|<=1-a_k`. Thus this is control of the whole receiving-velocity strip, not only the current comparison rectangle.

Clipping to `[-1,1]` leaves the function unchanged on the open current rectangle, including its classical derivatives. At `|V|<1/2`, altered receiving velocities satisfy `|V'|>1` and `|V'-V|>=|V'|/2`. The collision error is therefore bounded by

\[
 \Lambda2^{\sigma+3}
 \left(\frac{q^{-\beta}}{\sigma-\beta}-\frac1\sigma\right).
\]

This confirms the constant allowance in ST4.1 and the necessity of `beta<sigma`. The expression tends to zero as beta decreases to zero. Source scaling is also favorable because `sigma-beta>0`. Rescaling the radius-one-half rectangle before applying the oscillation lemma gives the next radius `rho/2=q`, with a further source decrease. Since `q^beta>=1-delta_*`, a nested interval of the prescribed next length exists.

The induction consequently proves the zero-velocity oscillation bound. A fixed initial radius fits uniformly for `|x0|<=3/4`; normalization by a structural multiple of `M+H` supplies the needed unit bound and small source. Monotonicity of oscillation handles intermediate radii, and global boundedness handles larger distances. The point-to-zero envelope follows by using a rectangle containing both points, or by taking a decreasing sequence of slightly larger radii at an equality boundary.

## 5. Nonzero-velocity transformation and uniform amplitude

Let `a=|v0|`, `r=a/16` and use ST5.1. The chosen anchor `f(x0,0)` is constant in the new time; differentiating it creates no unknown derivative term. A direct chain rule and change of velocity increment give

\[
 F_\tau=\frac{r^\sigma v_0}{(M+H)a^\beta}f_x,
 \qquad
 F_\tau=\frac{v_0}{v}L_{\widetilde k}F+\widetilde h
\]

with the source factor stated in the candidate. When v0 is negative the x-orientation reverses, but `v0/v` remains positive. On the chosen rectangle it lies between `4/5` and `4/3`, so the transformed kernels lie within the fixed broader bounds `lambda/2,2Lambda`. There is no additional velocity drift: the change in velocity is a fixed affine map, not time-dependent. The transformed source is bounded by `C a^(sigma-beta)`.

For small a, the spatial displacement to x0 has kinetic size at most `C a`. Choose a0 so this never leaves the zero-velocity envelope's range. When the receiving velocity also stays in that range, ST4.5 gives `|F|<=C(1+|y|)^beta`. Otherwise `|v0+ry|>R0`; with `a<=R0/2`, this implies `|y|>=cR0/a`. The global bound `|F|<=2a^(-beta)` is then bounded by the same polynomial. This proves the claimed envelope at every receiving velocity despite merely measurable exterior values.

The new cutoff is supported in `|y|<4`, which corresponds to original velocities between `3a/4` and `5a/4` in magnitude and hence lies in the classical region. It produces a globally bounded function G, continuous in new time in the weighted L1 norm. At comparison bases `|y|<2`, the modified receiving values start beyond three, so the cutoff error is at most a structural multiple of

\[
 \int_{|y'|>3}(1+|y'|)^\beta|y'-y|^{-1-\sigma}\,dy',
\]

which is finite because beta<sigma. Its source bound is uniform in a. The compactly supported classical G and the fixed broadened extremal family have continuous expressions, promoting the almost-everywhere inequalities to everywhere. These steps avoid inserting the divergent global bound `a^(-beta)` into a local regularity theorem.

## 6. Independent primary-source check and application

The retrieved [arXiv PDF](https://arxiv.org/pdf/1109.3247) identifies itself as v2, 16 May 2012. Its operator convention uses half the centered second difference, matching ST1. Section 2.3, printed page 5, permits the full stable-comparable kernel class with bounds `(2-sigma)/L` and `(2-sigma)L`; its extra kernel condition belongs to the higher-regularity class, not the theorem used here. Theorem 5.1, printed page 26, assumes the two viscosity extremal inequalities on `B2 x (-1,0]` and estimates differences on `B_(1/2) x (-1/2,0]`. The data are local supremum, the continuous-in-time weighted L1 tail norm, and the bounded error. Its distance is `|dy|+|dt|^(1/sigma)`. The constants depend on dimension, L and a positive lower order sigma0. These statements were checked in extracted text and the PDF page images, not only a search result.

For the application choose

\[
 L\ge\max\left\{1,\frac{2(2-\sigma)}\lambda,
                        \frac{2\Lambda}{2-\sigma}\right\},
 \qquad \sigma_0=\sigma/2.
\]

Then every transformed coefficient lies in that class. Enlarging the class decreases the lower extremal and increases the upper extremal, preserving both required inequalities. G is continuous and compactly supported in y, so its weighted norm and its local supremum are structurally bounded, with time continuity by dominated convergence. Classical pointwise inequalities imply the viscosity inequalities by the contact derivative and second-difference orderings. No coefficient continuity is required for this application to the fixed extremal envelopes.

A single new-time translate with terminal time, for example, one quarter places the input interval inside `(-2,2)` and its output interval around zero. Choosing a smaller fixed c0 gives the symmetric output rectangle in ST5.5; all spatial comparison bases stay in `|y|<2`. The paper's exponent can be decreased to match the previously chosen beta. For `a>=a0`, the fixed radius r1 gives the same conditions and uniform bounds directly from the original global bound, with no small-amplitude normalization required.

## 7. Patching all pairs

Let `d=|v-w|+|x-y|^(1/(1+sigma))`, and `a=max(|v|,|w|)`. If d is a fixed fraction of a or larger, both points fit in a zero-velocity rectangle centered at one spatial coordinate with radius at most `C d`. For sufficiently small d that rectangle is in the uniform envelope range; for larger d boundedness suffices.

In the remaining case `d<c a`, center the nonzero-velocity chart at the point attaining a. The normalized velocity displacement is at most `16d/a`, and its normalized time displacement to the power `1/sigma` is at most `C(d/a)^(1+1/sigma)`. Thus both points are in the output rectangle for c sufficiently small, and its parabolic distance is at most `C d/a`.

For `a<=a0`, multiply the resulting parabolic estimate by `(M+H)a^beta`. Since `beta<=alpha0` and `d/a<1`,

\[
 a^\beta(d/a)^{\alpha_0}\le d^\beta.
\]

For `a>=a0`, the fixed-radius chart bounds its normalized distance by a structural multiple of d, and its exponent can again be decreased to beta. A single sufficiently small global distance threshold ensures that these fixed charts apply. This proves the stated estimate for every interior pair. The supremum term is bounded by M, and the Euclidean exponent `beta/(1+sigma)` follows immediately. Stationarity removes any additional physical-time difference.

The resulting theorem is therefore verified at the level of this written review for the one-dimensional stationary subclass, with arbitrary ellipticity contrast and arbitrary measurable increment dependence. The fixed-set coarea step supplies no moving-spacetime hitting estimate, so the unrestricted target remains unresolved by this proof.
