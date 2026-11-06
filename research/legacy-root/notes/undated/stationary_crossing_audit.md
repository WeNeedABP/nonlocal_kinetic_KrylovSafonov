# Independent review of the stationary one-dimensional crossing gap

CANDIDATE_VERSION: `stationary_crossing_gap.md`, Git blob `4523fa2d2bf794d24f2cad23e3cc98fc4ff97ac4`, complete SCG1–SCG6.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate worker `/root/theorem_interface` read the complete frozen candidate and reconstructed the proof. The reviewer received the proposed mechanism and scope from the root worker and author before reading, and had prior repository context; this was not a blinded or formal review. The reviewer did not write the candidate. ER1 was read at blob `7e2fd2691c69902a83d580e20c1d26a18b3b8de1`, and the exact AB1 implication hypothesis was read in `approximate_profile_bridge.md` at blob `7aa897ee0f065687cb8370d36c03b614284932e3`.

SCOPE_CHECKED_AND_NOT_CHECKED: Checked the complete derivative-free stationary profile gap in spatial dimension one, for every fixed `0<sigma<2` and finite ellipticity ratio, under the global compact-smooth profile assumptions of SCG1. Checked the exclusion of AB1.1–AB1.2 in that dimension. Not checked or claimed: the original time-dependent Holder estimate, a time-dependent profile gap, fixed-time density minorization, arbitrary spacetime-set occupation, or higher spatial dimension.

VERDICT: **NO_GAP_FOUND** in that precise scope.

ISSUES: No material repair requested. The restriction to fixed phase-space sets is load-bearing, not cosmetic. In particular the proof must not be read as replacing a measurable spacetime set by its time projection.

## Reconstruction of the fragile steps

### 1. The cutoff removes an existence issue without altering ellipticity

The ER1 selection is Borel for the smooth profile: the second differences, extremal integrals and clamped transport value are measurable, and interpolation produces an even coefficient in the same interval. Replacing the coefficient by lambda for `|w|<=zeta` changes its action on this one U by at most `C||U_VV|| infinity zeta^(2-sigma)`. Choosing zeta after U and e therefore gives the global defect `|A_zeta U|<=2e`; no uniform Hessian bound is being claimed.

For each positive cutoff the process is an additive symmetric stable OU motion interlaced with finitely many independent residual proposals. The linear drift is globally Lipschitz. Finite proposals on every bounded time interval give a literal construction even for Borel base dependence. Its full jump intensity still has the lower lambda-stable bound at every increment.

### 2. The Lyapunov contact set is uniform in the profile

Writing Y=X+V diagonalizes B: `BY=aY`, `BV=bV`, with a>b>0. Hence for `Phi=(1+Y^2+V^2)^(p/2)`,

\[
 B\Phi\ge bp\Phi-bp.
\]

The collision bound is uniform in the base. For increments smaller than a sufficiently small fixed multiple of `1+|(Y,V)|`, use the Hessian bound of size `C(1+|(Y,V)|)^(p-2)`. For larger increments use p-Hölder growth. Both contributions are at most `C(1+|(Y,V)|)^(p-sigma)<=C`, since p<sigma. This proves `A Phi<=C0-c0 Phi` with structural constants.

At a global maximum of `W=±U-e Phi`, the drift term vanishes and the jump term is nonpositive. On the other hand `A W>=-(2+C0)e+ec0 Phi`. Thus the maximum lies in the fixed set `Phi<=(2+C0)/c0`, regardless of the support or derivative size of U. A larger moment exponent q with p<q<min(1,sigma) makes the stopped Phi terms uniformly integrable and justifies localization in Dynkin's formula.

### 3. The controlled crossing is uniform in the microscopic cutoff

The response to a velocity jump w, after elapsed time u, is

\[
 (\Delta X,\Delta V)
 =((e^{-au}-e^{-bu})w,e^{-bu}w),
\]

because a-b=1. A sufficiently large positive jump in the first prescribed window therefore drives X below -3 at time 2/3, uniformly over the compact starting set. A sufficiently large negative second jump drives X above 3 at time one. The strict inequalities persist under small perturbations of both times and marks.

The large-jump event is imposed on an independent **upper-intensity proposal process**, not on state-dependent accepted jumps. A uniform mark at most lambda/Lambda guarantees acceptance at every state. Conditional on the entire finite proposal configuration, the small-noise driving measures remain independent; their state dependence is still predictable and their compensator remains even. Thus their martingale quadratic variation is bounded by `C Lambda r^(2-sigma)`, and Doob's inequality applies conditionally. This is sufficient to keep the full path close to the two-jump skeleton with a fixed positive probability, independent of zeta<r.

This conditioning distinction is essential. Conditioning on the absence of future accepted jumps instead would not give the stated martingale argument.

### 4. Fixed-set crossing gives an occupation lower bound without a density claim

For a closed set A in `[-1,1]^2`, its fiber-length function h_A is Borel and belongs to [0,2]. Its primitive H_A is Lipschitz. Along each successful path, X is absolutely continuous with `|X'|<=D` and crosses from below -1 to above 1. The one-dimensional chain rule gives

\[
 |A|=H_A(X_{t_R})-H_A(X_{t_L})
 \le D\int_0^T h_A(X_t)dt.
\]

An exceptional spatial null set in a derivative representative causes no error: after composition it is multiplied by `|X'|`, and the one-dimensional area formula gives zero for that contribution. No monotonicity of X is required.

For `tau=tau_A wedge tau_D wedge T`, the successful crossing event has no domain exit. The part removed after a hit is at most 2T per hit path. Thus

\[
 \mathbb E\int_0^\tau h_A(X_t)dt
 \ge p_{cross}|A|/D-2T P_A.
\]

This argument does not condition the jump compensator on the crossing event.

### 5. The stopped landing count supplies the actual hit probability

Before tau, the velocity lies in (-R,R), whereas every target velocity lies in [-1,1]. Thus the full elliptic jump density gives landing intensity at least `q0 h_A(X_t)`, with `q0=lambda(2R)^(-1-sigma)` after R>2 is fixed.

Count jumps landing in A up to and including tau, first with marks restricted to `epsilon<|w|<1/epsilon`. The count is at most one. A landing in A cannot simultaneously be a domain exit because A is strictly interior to D_R. Its expectation is at most P_A. The predictable stopped indicator and the compensation identity therefore give the corresponding truncated intensity bound. Monotone convergence removes the mark truncation, including for singular fibers. The deterministic horizon has no jump atom. Closedness and right continuity make the first finite hitting debut attained.

Consequently

\[
 P_A\ge q_0(p_{cross}|A|/D-2T P_A),
\]

which is exactly SCG4.1. The proof supplies a hitting probability at a variable time. It supplies neither a transition-density lower bound at a prescribed time nor a spacetime occupation density.

### 6. The maximum comparison has the required sign and no lost boundary term

The two global penalized contacts satisfy

\[
 d_0=U(z_+)-U(z_-)\ge osc_K U-2e\sup_K\Phi.
\]

One of the two closed midpoint level sets in `[-1,1]^2` has measure at least two. Choose the corresponding penalized maximum. Its stopped loss is nonnegative on **every** outcome because the start is a global maximum, including outcomes that exit the crossing box. On the opposite-level hit it is at least `d0/2-e C_Phi`. The global lower bound `A W>=-(2+C0)e` gives the upper expected-loss bound `(2+C0)eT` by Dynkin. Combining the fixed positive hit probability with this loss bound proves `d0<=C e`, and then SCG1.2 follows.

The optional stopping argument does not need a boundary comparison for U outside the crossing box. The globally defined penalty and its integrable overshoots are precisely what make the exit branch harmless.

## Source and implication check

No delicate external theorem is imported beyond elementary jump compensation, martingale maximal inequalities, the one-dimensional area/chain rule and standard localization, whose roles are reconstructed above. ER1's exact extremal realization matches the stated global smooth domain. The actual cutoff is sent small only after the profile is fixed; no process limit is used.

Finally, `osc_K U_n<=C_K e_n` contradicts AB1.2 already at any fixed exponent theta in (0,1), for example theta=1/2. This rules out that proposed stationary counterexample family in dimension one. It does not give a converse reduction from every failure of the original Holder estimate to such a family.

## Addendum — Localized gap and integrated shape variation

CANDIDATE_VERSION: SCG7–SCG8 in `stationary_crossing_gap.md`, whole-file blob `fc8c32f0e09710a61a838c2486fe350408dd276f`. The preceding SCG1–SCG6 prefix was reconstructed by removing the appended sections and its Git blob was verified to equal the original `4523fa2d2bf794d24f2cad23e3cc98fc4ff97ac4`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: The same reviewer read the complete new sections after completing the initial review. The author supplied the intended localized statement in advance. No mathematical candidate text was written by the reviewer. The earlier evolving-profile proof was also read at blob `b17369df0bf529857f873a6aa6822b0b2318f08a` to check the exact strengthening and unchanged limitations.

SCOPE_CHECKED_AND_NOT_CHECKED: Checked SCG7's local gap with arbitrary constant offset and essential defect; checked SCG8's differential inequality and integrated shape-variation consequence in d=1. These results retain the explicit bounded full-velocity-strip representation, fixed positive normalized oscillation, fixed rescaled domain and integrable shape-variation hypotheses. They do not bound that shape variation for arbitrary target solutions.

VERDICT: **NO_GAP_FOUND** for SCG7–SCG8 at the frozen version.

ISSUES: No material repair requested. The statements about essential source bounds are justified at almost every fixed log time by Fubini and continuity of the compactly cut-off contact expressions; no pointwise bound on an arbitrary representative of h is needed.

### SCG7 reconstruction

The velocity cutoff is supported strictly within the classical base-velocity region. Consequently the resulting global G has the required continuous compactly supported derivatives even though the original receiving-velocity values outside that region may be merely measurable. At bases in the radius-R/2 box, every changed receiving value is separated by at least R/2, and the tail error is at most `C R^(-sigma)`. The extremal expressions for G are continuous by dominated second differences, so the a.e inequality extends pointwise there.

The first penalty `epsilon_R=C1 R^(-p)` localizes the **maximum** of `G-epsilon_R Phi` and the **minimum** of `G+epsilon_R Phi` before the equation is evaluated. At these contacts, respectively,

\[
 M^+G-BG\le\epsilon_R(M^+\Phi-B\Phi)\le C\epsilon_R,
\]

\[
 M^-G-BG\ge\epsilon_R(B\Phi-M^+\Phi)\ge-C\epsilon_R.
\]

The second inequality uses the exact identity `M^-(-Phi)=-M^+Phi`. Keeping the favorable sign of B Phi proves `|c0|<=D_R+C epsilon_R`; estimating its absolute size at the distant contacts would not be justified and is not done.

Removing this bounded offset yields local realizable defect H. The second penalty E=H+epsilon_R is at least the first one, so its contacts still lie inside the radius-R/2 box. Only then is the local generator bound used to place them in the fixed structural compact from SCG5. This ordering avoids circular localization. The actual small-jump cutoff may be chosen after this one G and E, with error at most E. The resulting process retains the same full ellipticity and the same cutoff-uniform crossing estimate.

The fixed crossing domain and K lie in the equation region once R is chosen large enough. Generator inequalities are used only before exit from that fixed domain. Global maximality of the penalized G keeps exit losses nonnegative, including velocity overshoots, so no unproved inequality outside the local equation box is needed. This proves the stated bound with constants independent of R, F and its derivatives.

In particular, choose R_* so that `C_K R_*^(-p)<=nu/2`. Then the threshold D_* can be a fixed positive multiple of nu/C_K. Further increasing R_* does not degrade this positive threshold, which is needed in SCG8's sign argument.

### SCG8 reconstruction

At a fixed log time write `alpha=A'/A`, `beta=c'/A` and `J=H e^(-q)/A`. The exact rescaling gives `BF+F_q+alpha F+beta` between the extremals with error J. Hence SCG7 applies with defect `|alpha|+eta+J`, giving SCG8.2 and absorbing the arbitrary beta offset.

For the sign, use the same first penalized maximum and minimum. Their F-values differ by at least `nu-2 epsilon_R sup_K Phi`, hence by at least nu/2 after enlarging R_*. At the upper contact the rescaled inequality gives

\[
 \alpha F_++\beta\le C\epsilon_R+\eta+J;
\]

at the lower contact it gives

\[
 \alpha F_-+\beta\ge-C\epsilon_R-\eta-J.
\]

Subtracting yields SCG8.3 for alpha>=0; for alpha<0 its positive part is zero. Thus there is a sufficiently small structural s0>0 such that, when `eta+J<=s0`, SCG8.2 forces |alpha| bounded below while SCG8.3 prevents alpha from being positive. It follows that alpha is at most a fixed negative constant. When `eta+J>s0`, SCG8.3 bounds alpha above by a structural multiple of eta+J. Combining the alternatives and choosing c_*<1 proves SCG8.1, without assuming monotonicity of A.

For the essential source convention, at almost every q the rescaled a.e phase-space inequality holds with the constant bound J. After the velocity cutoff, its other contact expressions, including F_q at that q, are continuous in phase space. The inequalities and the phase-space essential bound eta therefore hold at the chosen contacts. The final differential inequality is required only almost everywhere in q, exactly as stated.

Finally, the integrating factor is `exp(c_*(q-q0)-E(q))`, with E nondecreasing. The source convolution is bounded by

\[
 e^{-c_*(q-q_0)+E(q)}
 H e^{-q_0}\int_0^{q-q_0}e^{-(1-c_*)u}\,du.
\]

This proves SCG8.4 with the displayed dependence. A common linear bound on E gives uniform power decay; an individual sublinear E gives only eventual decay with a potentially family-dependent onset. The proof correctly keeps that distinction.
