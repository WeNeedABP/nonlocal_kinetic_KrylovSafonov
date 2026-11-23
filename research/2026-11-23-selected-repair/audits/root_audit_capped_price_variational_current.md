# Independent audit of PCM37: capped material price and exact receiving current

Date: 2026-11-23 UTC. Auditor: `/root`.

**Verdict: PASS for the variational identities, native endpoint comparisons, and conditional current allocation. This is not a complete rough-current theorem.**

## Exact source and scope

Read in full `../notes/potential_capped_material_price_variational_current_and_endpoints.md`, exact Git blob `417c2c8b4157595e6605f38bdbcd1c632be91165`. The root independently reconstructed its source stationarity, receiving identity, covariance envelope, coarse/fine bounds, and L1 comparison. The original VSL source and RCD identities were reread in full as supporting inputs. Existence and continuity for the NEW optimizing law remain a separately stated interface in this source.

## Checks

1. Write `m=2/p`. The joint source/output loss is `p s^m f^(2-m)+(1-p)f^2`. For the monomial, both diagonal Hessian entries are nonnegative for `m>=2`, and its determinant is `m(m-2)s^(2m-2)f^(2-2m)>=0`. Addition of the positive `f^2` term preserves convexity. The conditional L^m norm squared is strictly convex in nonnegative source s; Gaussian positivity gives uniqueness modulo the actual prior. No false joint-convexity claim for an exponential parametrization is used.

2. Native source minimization of `p B s^m+k(v-s)` over `0<=s<=v` gives `s=min(v,(k/(2B))^(1/(m-1)))`, `pi=2s^(m-1)B<=k`, and `(k-pi)(v-s)=0`. The native-v envelope derivative is pi, including the clipped branch. The raw source Euler test is `(1-p)J+pC+k(v-s)` and is globally bounded by `1+kv`; it is not merely the old power Euler test evaluated at a changed source.

3. With `d=v-s`, direct subtraction gives `Delta Psi-pi Delta v = [(1-p)Delta J+p Delta C-pi Delta s]+(k-pi)Delta d`. The last term is nonnegative at EVERY source and oriented true receiver: either d is positive and the coefficient vanishes, or d=0 and its receiving increment is nonnegative. This establishes the same BRH constant-floor reserve with the literal colored measure `s^m mu`. It does not give that sign to the source-dependent rough covariance.

4. All receiving terms remain actual canonical values at the receiver. A clipped s can have a derivative corner. The raw combination `pC+k(v-s)` has matching first derivatives across the free boundary, whereas its separate terms need not have finite stable generators at an interface for order at least one. Thus the source's insistence on the combined raw test / completed receiving identity is necessary. No independent estimate for the isolated current of pC is authorized by this audit.

5. Holding the old minimizing source fixed in the deterministic covariance derivative gives the original power Fisher term; source reoptimization contributes no first variation by the constrained envelope stationarity. The finite covariance inequality has the stated direction: Gaussian data processing increases N for every fixed source, so its infimum increases, and testing with the old source gives the upper comparison. An exact finite-copy identity has not been inferred.

6. The baseline follows from `N(s)>=int s^2` and `s^2+k(v-s)-v^2=(v-s)(k-v-s)>=0` for k>=2. At the two-atom entrance the source derivative is at most `2/w_i`; k>=2/min(w_i) leaves the old objective unchanged. This is a literal entrance calculation, not a claim about an evolved cohort. The existing fine upper bound transfers by testing s=v.

7. For v<=w, testing w with a v-minimizer proves the Lipschitz upper bound. Truncating any w-trial t to min(t,v) decreases N and does not increase the corresponding penalty relative to the w trial. This proves monotonicity and, by min/max decomposition, `|F_k(v)-F_k(w)|<=k int|v-w|`. Passive-tag value transfer is therefore legitimate on the lifted SAME law. Differentiating that value closeness or identifying its optimizer with a native constrained optimizer would be invalid.

## Remaining obligations

A separately justified actual capped selector is needed for applications. Most importantly, the full rough-row covariance is still present. The bound pi<=k pays native source actions, but it does not by itself bound the Lagrange multiplier of the row-selection constraint, make a posterior row feasible at the sending phase, or prove the missing complete-current inequality. The unrestricted target remains open.
