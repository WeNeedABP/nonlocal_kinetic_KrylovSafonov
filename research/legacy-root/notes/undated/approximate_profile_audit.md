# Audit of the approximate-profile counterexample bridge

## Procedure Section 9 record

**CANDIDATE_VERSION:** Complete `approximate_profile_bridge.md`, final frozen Git blob `7aa897ee0f065687cb8370d36c03b614284932e3`. The initial complete proof was read at blob `4600845f383d8ec61d5adf423abfef2e7d382f85`; the final version makes only the two verified precision corrections recorded below. Load-bearing definitions and scaling were read in `extremal_reduction.md`, blob `7e2fd2691c69902a83d580e20c1d26a18b3b8de1`. The profile scaling and barrier dependencies were previously read completely in `temporal_profile_probe.md`, blob `b3f822bbc2b38a37beda157ed6cca444e0ae7c24`, and `evolving_profile_probe.md`, blob `b17369df0bf529857f873a6aa6822b0b2318f08a`; the latter's EP2 estimate was independently reconstructed by this reviewer in `evolving_profile_audit.md`, blob `424c447da050fee9bdbd0c357c239e3df33a1996`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate LLM reviewer `/root/small_contrast_independent_audit`, on 2026-10-24. The reviewer recovered the relevant sources through the summary index and retained the exact target/procedure from the preceding audits. I read this complete candidate, ER1–ER3, and the necessary EP2 formula, using the TP/EP proofs already read in the immediately preceding task. The author described the intended conditional implication and its fragile continuation interface. I did not author or edit the proof. During review I requested the two scope/reference precision corrections identified below. This is written LLM scrutiny with visible project context, not a blinded, expert, or formal verification certificate. No numerical evidence was used.

**SCOPE_CHECKED_AND_NOT_CHECKED:** The full conditional implication AB1–AB4 for the exact target's exponent range `0<alpha<1`, at one fixed tuple `d>=1`, `0<sigma=2s<2`, `0<lambda<=Lambda`. Its premise is a sequence of globally smooth compactly supported profiles, bounded by one, satisfying the entire-space two-sided OU extremal defect inequalities with `e_n->0`, and the stated subpower oscillation condition on one fixed compact K. Supports and derivatives may grow with n. The resulting physical solutions have the original pointwise kernel bounds and increment evenness, are classical on the complete target time domain including the joining time and t=1, have bounded values at every exterior receiving velocity, and have uniformly bounded solution/source norms.

No family satisfying AB1 has been constructed. The audited conclusion is therefore a conditional disproof mechanism and a necessary profile estimate if the target holds, not a disproof of the target. The whole-space defect assumption cannot be replaced by a defect known only on a fixed compact set in this construction.

**VERDICT: NO_GAP_FOUND** for the final frozen conditional target implication. See the version ledger for two nonmaterial precision corrections made and checked during review.

**ISSUES:** The original AB4 first-difference seminorm display used an unqualified `alpha>0`, although standard notation `C^alpha` above order one can mean a derivative norm. The final version now states the exact target range `0<alpha<1`, changing none of the required counterexample quantifiers. The original phrase “a family satisfying AB1–AB2” now correctly refers to (AB1.1)–(AB1.2). Neither correction changes the load-bearing construction. No remaining material mathematical gap was found.

**MOST_FRAGILE_STEP_RECONSTRUCTED:** The extremal selector is approximated uniformly in the entire base space by a coefficient smooth in the base and differing from a constant stable kernel only on one finite increment annulus. This makes the frozen perturbation a bounded operator on every `C_0^j`. The additive kinetic semigroup is strongly continuous on these spaces, and its derivative formulas give finite operator bounds on each finite interval. Duhamel's series constructs consistent smooth spatial/velocity solutions; generator-domain reasoning yields the time derivative and its matching at the join. A separate positive finite-proposal construction supplies the uniform sup norm, independent of the possibly large derivative and annulus constants.

**SOURCE_AND_HYPOTHESIS_CHECKS:** ER1's second-difference normalization and ER2/TP1's kinetic scaling were checked directly. The new smooth selector, finite-annulus operator bounds, additive-semigroup derivative identities, Duhamel convergence, positive Markov representation and matching derivatives are reconstructed below. The only quantitative EP dependency is the already reviewed EP2 local-modulus estimate used for AB4.3; it is not needed for the conditional disproof itself. No rough-coefficient regularity theorem is invoked.

## 1. Uniform smooth realization

For a smooth profile on the fixed finite time interval, all derivatives used below are bounded. In the application AB3, the support is uniformly contained in the fixed compact support of the initial rescaled profile, since the physical support shrinks with time. Thus transport derivatives, including the factor v, are bounded as well.

Choose a smooth even cutoff `0<=chi<=1` supported in a finite annulus and equal to one on a slightly smaller annulus. The omitted inner/outer contributions to the extremal second-difference integral are bounded uniformly in every base variable by

\[
 C\|D_v^2u\|_\infty\rho^{2-\sigma}
       +C\|u\|_\infty R^{-\sigma}.
\]

The transition portions of the cutoff obey the same bound after changing constants. On the retained finite measure annulus,

\[
 0\le |r|-r\tanh(Nr)\le C/N
\]

uniformly in r. Thus the displayed smooth endpoints `m_N,M_N` approximate the true lower and upper extremal values uniformly on the entire base space, after choosing rho, R and N in that order. Differentiation under the finite-annulus integral is legitimate to every order. The constant-coefficient stable term is also smooth with bounded derivatives, using the next two velocity derivatives near zero and bounded derivatives for the tail.

Set `x=Tu-m_N`, `d=M_N-m_N>=0`. The value `m_N+d clamp(x/(d+eta))` differs from the projection of Tu onto `[m_N,M_N]` by at most eta. This follows directly in the four ranges `x<=0`, `0<x<=d`, `d<x<d+eta` and `x>=d+eta`; no division by d is required when the endpoints coincide. A smooth approximation to clamp, with values still in `[0,1]`, changes this operator value by at most its uniform approximation error times the bounded number d. The positive denominator eta makes the resulting base coefficient smooth, with all derivative bounds finite for this individual u.

Linearity of the jump integral in the coefficient then gives the desired value, with source error at most H plus the sum of the selected approximation errors. The coefficient remains even in w and lies in `[lambda,Lambda]`. Outside the finite annulus it is exactly a0. This verifies global approximation in the relevant weighted operator integral; the proof does not claim that a discontinuous extremal selector is uniformly approximated pointwise in coefficient norm. If lambda equals Lambda the fixed kernel already gives the required realization.

## 2. Focusing up to the joining time

For the whole-space approximate profile and `0<=t<=t_n=1-e_n`, put `tau=1-t`. The chain rule gives

\[
 Tu_n=\tau^{-1}BU_n,
 \qquad M^\pm u_n=\tau^{-1}M^\pm U_n
\]

at the rescaled point. Here `a-b=1` and `b sigma=1` are the two required scaling identities. Therefore the physical extremal defect is `e_n/tau<=1` on this whole interval and on the entire phase space. The complete velocity integral is preserved by the change of variables.

For each fixed n, tau is bounded below by e_n>0. The resulting u_n is smooth on a finite time interval with uniformly compact phase support and finite derivative bounds. Applying AB2 with tolerance one gives a smooth finite-annulus coefficient and a source with `|h_n|<=2`. All selection parameters may depend on n, but neither the ellipticity interval nor this source bound does. The solution norm before the join is at most one.

The global defect assumption is used here at every physical phase point. A compact-only profile inequality would not supply the globally bounded source needed for the following continuation and its maximum estimate.

## 3. Continuation by bounded perturbation

Write the frozen backward generator as

\[
 A=A_0+P,
 \qquad A_0=a_0L_0-v\cdot\nabla_x,
\]

where P is the frozen finite-annulus jump perturbation. All base derivatives of its coefficient are bounded, because AB2 constructs them from smooth bounded-derivative functions and a denominator bounded below by eta. For a multiindex of order at most j, differentiating P f gives finitely many integrals of bounded coefficient derivatives times translated derivatives of f of order at most j. The annular Levy measure is finite. Consequently

\[
 \|Pf\|_{C_0^j}\le C_{n,j}\|f\|_{C_0^j}.
\]

The output derivatives vanish at infinity: the increment shifts stay in a bounded annulus and the input derivatives vanish uniformly there. In this specific construction the coefficient perturbation is itself supported in a compact base region, although that stronger fact is unnecessary for the bound.

The semigroup of A0 is expectation along additive stable velocity motion with linear spatial drift `-v`. Its deterministic starting-state dependence is `(x-tv,v)`. Thus spatial derivatives commute with it, and a velocity derivative acts through the combination `partial_v-t partial_x`; higher derivatives give the corresponding finite polynomial combinations. On each finite time interval this bounds the semigroup on `C_0^j`. Strong continuity follows from continuity of the flow and stochastic continuity of the additive noise, uniformly on compact sets, with the vanishing-at-infinity property controlling the complement. The same argument applies to each derivative.

The Duhamel series with bounded P therefore converges in every `C_0^j`: the kth iterated time integral has the usual simplex volume `t^k/k!`, while baseline semigroup norms and `||P||` are bounded on the fixed interval. Uniqueness in `C_0` makes the constructions for different j agree. Hence the continuation is smooth in all phase variables, with the required derivatives continuous in time and on compact sets. The constants may depend on n and j, which is permitted.

The frozen source belongs to every `C_0^j`. Outside a large velocity ball, the finite-annulus perturbation and compact transport term vanish, leaving only the stable tail of the compact smooth datum. This tail and all velocity/spatial derivatives decay at infinity; the spatial variable stays in a compact support. Thus the constant-in-time source enters the same Duhamel construction.

For time differentiability, the initial compact smooth datum belongs to the generator domain of A0: its transport and stable generator values are continuous and vanish at infinity, and the additive jump identity gives the generator limit. A bounded perturbation preserves that domain. If S_t is the perturbed semigroup, then for any frozen source h in `C_0`,

\[
 \int_0^t S_s h\,ds\in D(A),
 \qquad A\int_0^tS_s h\,ds=S_t h-h.
\]

This follows directly by taking the semigroup difference quotient of the integral. Together with the generator-domain initial datum it gives the time derivative of the mild solution and the equation, in particular at the right side of the join. Alternatively the same conclusion follows locally from the distributional equation and the continuous phase derivatives. No missing weighted derivative estimate or rough-kernel smoothing theorem is needed.

## 4. Positivity, uniform bounds and joining

The fixed even baseline coefficient `a0-Delta chi(w)` is at least lambda. The actual frozen coefficient differs from it by a nonnegative finite-annulus quantity bounded by `2Delta chi`. Additive Levy motion for the baseline, interlaced with finite proposals for this remainder and state-dependent acceptance, constructs a positive conservative Markov process. Its semigroup solves the same bounded-perturbation equation; uniqueness of the Duhamel solution identifies the two constructions. This provides the sup-norm estimate

\[
 \|f_n(t)\|_\infty
 \le\|u_n(t_n)\|_\infty+(t-t_n)\|h_n(t_n)\|_\infty
 \le1+2(t-t_n)\le2.
\]

This bound is independent of all coefficient derivatives, support sizes and annulus rates. It is distinct from the nonuniform derivative bounds used only for classical existence.

At t_n the post-join phase derivatives converge to those of the prescribed compact initial datum in every `C_0^j`. The right time derivative is `L_(k_n(t_n))u_n-v dot grad_x u_n+h_n(t_n)`, which equals the left time derivative by AB2's exact realization. The displayed derivatives therefore match. Freezing the coefficient and source is continuous in their values at the join; their higher time derivatives need not match and are not required by the target. The finite-interval construction can extend beyond t=1 if desired, so the equation at the final endpoint has its stated classical meaning.

Restricting to the target D now gives bounded values for all receiving velocities, a classical solution throughout Q, the original pointwise even elliptic kernel, solution norm at most two and source norm at most two. These are pointwise bounds and hence also the required essential bounds. No rescaled profile data outside the original spatial domain are missing, because the intermediate construction was on the entire phase space before restriction.

## 5. Quantifiers and violation of the target estimate

The times `t_n=1-e_n` are in `(1/2,1)`. The fixed compact K supplies points attaining omega_n. Their physical coordinates at t_n have magnitudes tending to zero, so they eventually lie in the required half-balls. Their Euclidean separation is at most `C_K e_n^(1/sigma)`, because the spatial scaling exponent is `a=b+1>b=1/sigma`.

For each fixed target exponent `0<alpha<1`, the first-difference Holder seminorm is therefore at least

\[
 c_{K,\alpha}\omega_n e_n^{-\alpha/\sigma}.
\]

The assumption AB1.2 makes this unbounded along a subsequence, while the two right-hand norms stay bounded independently of n. The subsequence may depend on alpha; that is sufficient to refute the existence of any one uniform exponent and constant at this fixed ellipticity tuple. No single subsequence working simultaneously for all alpha is needed. A fixed positive oscillation or the stated logarithmic subpower condition indeed implies AB1.2.

Conversely, if the target estimate holds for an exponent alpha in its stated range, applying this construction to one profile gives `osc_K U<=C_K e^(alpha/sigma)` for all sufficiently small e. The remaining range `e0(K)<=e<1/4` is covered by boundedness, after enlarging C_K. Thus AB4.2 has the claimed all-e quantifier without a derivative constant.

Finally EP2 gives `omega<=C L^(M/(1+M))e^(1/(1+M))`, with `M=m-sigma>0`. Rearranging yields `L>=c omega^((1+M)/M)e^(-1/M)`, exactly AB4.3. This is a necessary complexity condition for a hypothetical family; it neither constructs that family nor excludes all such families. The conditional bridge is complete in the exact target scope, and the target itself remains unresolved.

## Final version ledger

The proof was initially audited at `4600845f383d8ec61d5adf423abfef2e7d382f85`. The author made the two precision corrections listed in ISSUES, producing final frozen blob `7aa897ee0f065687cb8370d36c03b614284932e3`. I inspected the corrected sentences and reversed both replacements in the final bytes; the resulting Git blob hash is exactly the initial hash. This verifies that no other source change is included in the final verdict. The reviewer made no proof edit.
