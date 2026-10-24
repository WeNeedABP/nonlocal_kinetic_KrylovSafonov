# Independent audit of the small transport tracking obstruction

Reviewed by the counterexample-probe worker on 2026-10-24.

**Verdict: NO_GAP_FOUND** in complete QTO1–QTO5 of small_transport_tracking_obstruction.md, frozen blob 4089153b5beccdc2d1e062624ca2bb59535ef7f1. This is an independent reconstruction after the author supplied the frozen file and requested particular attention to adaptation, the differential inclusion, predictability, and the deterministic null set. The proof source was not edited. No additional reviewer result is attributed here; a requested child review could not be launched because the session thread limit had been reached.

The result is auxiliary: the constructed position drift is V+b, with a nonzero predictable perturbation b. It therefore is not an admissible counterexample to the exact-transport target.

## 1. The grid estimate uses only pathwise regulation

For a fixed cadlag path on [0,1], uniform approximation by a step function with finitely many jumps gives the asserted vanishing total length of grid intervals with a fixed oscillation threshold. A grid interval which avoids the step's discontinuities has oscillation at most twice the approximation error. The finitely many remaining intervals contribute at most a fixed finite multiple of 1/n. An endpoint jump at time one, or a jump exactly at a grid point, causes no time-integral issue. The half-open interval convention in QTO2 is consistent with using V_(t_j) at the left endpoint.

For a random cadlag path, the bad length is measurable and bounded by one; right continuity supplies a countable rational supremum. Dominated convergence therefore permits one deterministic n with the expected bad length at most epsilon/2. No expected velocity moment is being used. For the additive stable process this n is selected from its given law before the feedback drift is defined.

## 2. The capture dynamics are well-defined and nonanticipating

Coordinatewise nearest-lattice rounding at mesh beta/(4 sqrt(d)) has Euclidean error at most beta/8, as stated. The position quantizer can likewise have uniform Euclidean error eta on all of R^d, with a countable deterministic range.

On an interval the input a_j(t) depends on V_(t-), the F_(t_j)-measurable quantized velocity, and deterministic clipping. It does not depend on whether the interval will later be good. It is predictable on the open interval and pathwise integrable. The subgradient inclusion

    Y' + c0 partial|.|(Y) contains a

has the claimed unique absolutely continuous solution. A direct detail supplement to the source's regularization argument is as follows. For the approximations, set

    z_delta=Y_delta/sqrt(|Y_delta|^2+delta^2).

They satisfy |z_delta|<=1 and |Y_delta'|<=|a|+c0. Uniform convergence of a subsequence and weak-star compactness of z_delta give a limit z with |z|<=1, Y'=a-c0 z, and z dot Y=|Y| almost everywhere. The last identity follows from uniform convergence and

    z_delta dot Y_delta=|Y_delta|^2/sqrt(|Y_delta|^2+delta^2).

It is exactly the norm-subgradient condition. Monotonicity gives the displayed contraction for any two solutions and hence uniqueness. Thus the whole regularized sequence converges, and its causal dependence on the input passes to the limit. Recursive construction at deterministic grid times is adapted.

The predictable derivative selection is legitimate. Within each open grid interval Y is continuous and adapted, so its backward difference quotients are predictable there. Their pointwise limit exists at almost every time on every absolutely continuous path. At exceptional derivative times choose any predictable bounded selection, for example truncate the resulting candidate z to the unit ball or set it to zero where the derivative limit or the subgradient test fails. These changes are pathwise dt-null and preserve the position equation. Values at the finitely many grid endpoints can also be assigned predictably without affecting any integral. Thus one obtains a predictable b with the asserted uniform norm bound everywhere, and the inclusion identity almost everywhere.

## 3. The algebra and exact line capture check

With d_t=V_(t-)-u_j, the equation gives

    X'=u_j+a_j-c0 z=V_(t-)-pi_R(d_t)-c0 z=V_(t-)+b.

The norm bound is |b|<=R+c0=3beta/4. At a good interval, the oscillation bound and the velocity quantization error imply |d_t|<=beta/4=R for almost every t. Left limits satisfy the same bound away from the left endpoint. Therefore a_j=0 on that interval. The radial shrink formula solves the norm-subgradient equation and reaches zero within |Y_(t_j)|/c0<=2eta/beta. It then stays zero, so X lies exactly on the quantized line for the rest of the interval.

The recursive initial condition Y_(t_j)=X_(t_j)-q_j makes X continuous through the grid endpoints. Since V is pathwise bounded and b is bounded, the resulting X is absolutely continuous with the stated global integral representation. Replacing V_(t-) by V_t changes no dt integral.

## 4. The receiving set is deterministic and truly null

For fixed n and the two lattices, the union in QTO4 is over a finite set of grid indices and countable sets of positions and velocities. Each constituent is a deterministic line segment in time-space. It is Borel and has zero (d+1)-dimensional Lebesgue measure for every d>=1. Randomly selecting which line is followed does not make the union random; all possible quantized lines were included in advance.

The occupation loss is bounded pathwise by the full lengths of bad intervals plus the capture time on every other interval. Its expectation is at most

    epsilon/2 + 2n eta/beta <= epsilon/2+epsilon/4.

This is stronger than the claimed 1-epsilon lower bound. An interval shorter than its upper capture-time estimate does not invalidate the inequality: overestimating the lost time is harmless.

The strengthening to bounded positive-measure supersets is also valid. The finite pathwise supremum of X and bounded occupation imply a vanishing expected tail by dominated convergence. A deterministic large ball therefore retains the desired mass up to an arbitrarily small chosen error. The resulting bounded Borel null set has open supersets of arbitrarily small Lebesgue measure by outer regularity; the supersets may also be restricted to a fixed larger bounded box.

## 5. The advertised obstruction and its scope are exact

For any proposed occupation bound Omega_beta(|A|)+r(beta), with Omega_beta(u) tending to zero for each fixed beta and r(beta) tending to zero, choose beta first so r(beta)<1/4. Then choose the tracking error and spatial tail small enough that the constructed bounded receiving set carries mass strictly above one half, and choose an open superset small enough that Omega_beta(|A|)<1/4. This gives the claimed contradiction. Dependence of Omega on beta does not avoid it because beta is fixed before the receiving set is shrunk.

The conditional-drift weak-law observation is legitimate under the finite occupation measure dt times probability. The variables (t,X_t,V_t) take values in a standard Borel space, so the conditional expectation of the bounded predictable b has a Borel representative B. Its norm is at most beta almost everywhere relative to that occupation law and can be clipped or extended by zero elsewhere. Testing the actual process against compact smooth functions gives the weak forward equation with drift v+B. No expected global velocity moment is required for these compact tests. This observation does not claim a Markov construction, uniqueness, or an exact-transport realization.

The example therefore closes the generic vanishing-error shortcut for arbitrary small spatial drift perturbations. It leaves intact any route using exact dX=Vdt or additional specified structure of a convolution-posterior flux. No implication against the target Holder estimate has been inferred.
