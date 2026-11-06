# Finite-time-freezing reduction of the full one-dimensional problem

Written by root, 2026-10-24. Complete auxiliary/conditional candidate submitted for whole review. TFR1–TFR3 are unconditional fixed-cutoff facts. TFR4 assumes a uniform estimate that is NOT proved. Neither a solution nor a counterexample to the unrestricted target is claimed.

Write sigma=2s in (0,2), d=1, and fix 0<lambda<=Lambda. The increment coefficient k(t,x,v,w) is arbitrary Borel, even in w, between lambda and Lambda on a global extension. Fix a bounded horizon and comparison position/velocity box. Statements hold from every deterministic start, with stopping at that box where indicated.

## TFR1 — Autonomous baseline with joint occupation AC

Fix u in [0,1). For v nonzero set

\[
 a_0(v)=\lambda |v|2^{-\lfloor\log_2|v|-u\rfloor-u-1},
 \qquad a_0(0)=\lambda/2. \tag{TFR1.1}
\]

Then lambda/2<=a0<=lambda. The time-homogeneous baseline with generator a0(v)L_sigma and dX=V dt is constructed by starting a symmetric stable velocity path in operational time and using dt/dq=1/a0(V_q), dX/dq=V_q/a0(V_q). This strictly positive bounded clock constructs a Borel strong Markov law from every state.

Its JOINT SPACETIME OCCUPATION is absolutely continuous. On an open dyadic velocity band J, sign v is fixed and a0(v)=c_J|v|. Use the increasing clock q=sign(v)(X-X_start). The transverse coordinate z=-t has drift -1/|v|, and the velocity jump coefficient is the CONSTANT c_J at ALL increments. Affine continuation at the band endpoints extends that drift globally to a monotone bi-Lipschitz function. APO1 in affine_phase_occupation.md, frozen Git blob 71593f11664fcca8abe8ee32dc977b33d26ca108, gives joint (z,V) endpoint AC at each positive band-clock time. The band and operational clocks have constant ratio 1/c_J until exit, so these are the actual killed band laws, without an unproved uniqueness inference.

TVB's scalar slab bound applies to the baseline's actual bounds (lambda/2,lambda), giving zero occupation of the countably many band endpoints and v=0. Exhaust each remaining band by closed cores and countably many entrance-to-exit intervals as in APO4/APO6. Physical time is dq/|v|, bounded by a band-dependent constant. Rotation (t,x)->(x,-t) preserves area. Fubini and joint endpoint AC give joint dt dx dv occupation AC up to any bounded comparison stop. No uniform density bound or physical endpoint AC is asserted.

## TFR2 — Actual full-coefficient cutoffs and qualitative AC

For delta>0 define

\[
 k_\delta=a_0(v)\quad(|w|<\delta),\qquad
 k_\delta=k(t,x,v,w)\quad(|w|\ge\delta). \tag{TFR2.1}
\]

Interlace the baseline with independent physical-time Poisson proposals of density Lambda 1_(|w|>=delta)|w|^(-1-sigma)dw dt and independent uniform marks. Accept with probability (k-a0)/Lambda at the current state. This lies in [0,1], and only finitely many proposals occur on bounded horizons. At each proposed time restart the baseline from the resulting state, whether the proposal is accepted or rejected. The strong Markov property justifies restarting after rejection. The construction is a Borel strong Markov law with exact generator k_delta, dX=V dt and bounds lambda/2,Lambda. Evenness removes all finite-annulus compensation drifts.

Joint spacetime occupation AC survives this interlacing. Conditional on the independent finite proposal configuration, each new baseline segment starts from the actual past state and is restricted at the next proposed time. TFR1 gives zero expected occupation of any fixed spacetime null set, before and hence after any additional killing. Sum over the finitely many segments and average. Alternatively use conditional restart and Tonelli over the proposal-indexed intervals. The proposal instants have zero Lebesgue time. This does not assert an unproved physical endpoint density after the last proposal.

## TFR3 — Fixed-cutoff path total variation under time freezing

Divide a fixed bounded physical time interval into dyadic intervals I_n,j and set

\[
 k_n(t,x,v,w)=|I_{n,j}|^{-1}\int_{I_{n,j}}k(r,x,v,w)\,dr
 \quad(t\in I_{n,j}). \tag{TFR3.1}
\]

These are Borel, even and between lambda and Lambda. On each time interval the coefficient is autonomous and arbitrary in x,v,w: a finite concatenation of affine phases with direction (0,1). The baseline a0 is the SAME for every piece and every n. Dyadic Lebesgue differentiation and Fubini give k_n->k almost everywhere jointly in (t,x,v,w).

Couple the actual k_delta and (k_n)_delta laws by the same baseline segments and marked proposals until their first differing acceptance decision. Before it the entire states agree. The disagreement rate is

\[
 r_n(t,x,v)=\int_{|w|\ge\delta}|k_n(t,x,v,w)-k(t,x,v,w)|
                       |w|^{-1-\sigma}dw. \tag{TFR3.2}
\]

For the original actual law P and its comparison stop tau, the compensator formula gives

\[
 \mathbb P(\hbox{mismatch at or before }T\wedge\tau)
 \le\mathbb E_P\int_0^{T\wedge\tau}r_n(t_0+s,X_s,V_s)ds.
 \tag{TFR3.3}
\]

The event includes a proposal that itself triggers the original exit. The compensator uses the predictable indicator 1_(s<=tau); its Lebesgue-time integral equals the one displayed. Thus no exit-triggering mismatch is omitted.

For fixed delta the stable measure of |w|>=delta is finite. By TFR2 the occupation measure has a density in its base variables. Fubini and dominated convergence make the right side tend to zero; a dominating constant is 2 Lambda T integral_(|w|>=delta)|w|^(-1-sigma)dw. The stopped path laws therefore converge in total variation. In the convention testing bounded functions of norm at most one, their distance is at most twice the mismatch probability. Their stopped projected occupation measures converge in total variation too, since the time integral on each path is bounded by T.

Only fixed delta convergence is claimed. This uses actual accepted proposal coupling, not small quadratic variation as a substitute for total variation. No interchange of n and delta limits is made.

## TFR4 — Exact unproved uniform premise and conditional full conclusion

Define UTA as follows. At fixed (sigma,lambda,Lambda) there is a modulus Omega(m)->0 depending only on that tuple and fixed normalized comparison geometry such that ALL TFR2 laws for finite time-step autonomous coefficients satisfy

\[
 \mathbb E\int_0^{T\wedge\tau}1_E(t_0+s,X_s)ds\le\Omega(|E|).
 \tag{UTA}
\]

Uniformity is over the UNBOUNDED number of pieces, their lengths and coefficient values, delta, offset u, receiving Borel set E, and deterministic starting state. APS proves only a number-dependent modulus. A fixed temporal packing budget also does not establish UTA for arbitrary partitions.

If UTA holds, fix any full coefficient k and delta, apply UTA to k_n, and use TFR3. The stopped occupation functional is bounded, so the limit has the SAME modulus Omega, independent of delta and k. Thus UTA implies uniform projected occupation for all measurable k using TFR2's custom baseline. This is a proved logical reduction with an explicitly unproved premise.

It also suffices for the full d=1 target in the local C1 t,x/C2 v classical domain. The following normalization detail is necessary: TFR1's particular a0 is not claimed invariant under Galilean shifts. For each fixed comparison cylinder, first normalize the ORIGINAL supersolution and its ORIGINAL full coefficient. Construct TFR2 in those normalized variables. UTA gives the identical occupation modulus there because that coefficient is still arbitrary within the same bounds. CB2's finite-big-jump support argument applies to each such law. TFR2 gives null-set avoidance, and the small-jump replacement has test error C Lambda ||G_vv|| delta^(2-sigma), uniformly for all a0 values in [lambda/2,lambda].

Run CB3's support/hitting proof for the nonnegative cutoff test G+e_delta(t+1) in this fixed normalized cylinder. All connections WITHIN that argument use its one chosen law. Send delta to zero for the fixed test and cylinder. The resulting stack-positivity implication is a deterministic statement for the ORIGINAL supersolution, with the same constants in every cylinder. The same fixed-cylinder support/Dynkin argument, followed by its test-dependent delta limit, first proves the deterministic open-box connection inequality for the ORIGINAL supersolution. CB4's doubling is then a finite composition of these connection inequalities and stack positivity; CB5's covering uses the resulting deterministic implications. Neither requires a single stochastic law to serve every cylinder. Thus fresh normalized baseline choices are legitimate, without an exchange of a test-dependent approximation limit and an infinite covering. Essential norms use the same exterior clipping and joint occupation argument as AHP3.

This supplies OS for arbitrary original full coefficients, conditional on UTA. NB2's tail iteration and Euclidean conversion then give the exact d=1 interior estimate, with constants only s,lambda,Lambda. Every coefficient in that deterministic iteration remains in the full class; no one-phase assumption is added to the conditional conclusion. The remaining obligation has been narrowed to a uniform-in-number occupation estimate for FINITELY many autonomous time pieces. Neither UTA nor its negation has been proved. Terminal spatial UI is not the missing premise: arbitrary switching of that stronger statement is already incompatible with the focusing examples elsewhere in the repo.
