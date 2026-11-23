# Independent audit of the joint-convex gray loss and constrained row program

Date: 22 November 2026. Auditor: `/root/proof_challenge`.
Source: JCL35, intended `notes/contact_joint_convex_gray_loss_and_height_constrained_selector.md`, exact **c3aaaaf860bce0fd447a14af6e8a5dca8e0a2e58**.

**Verdict: NO_GAP_FOUND in the stated loss/source/finite-translation and pointwise finite-annular LP scope.** The optimized propagation estimate and a self-consistent evolution are expressly not proved by this source.

The complete GTD28 source `da3fd1b359c637835e9a0ed875ad77878966ae4f` and UCO34 `c4f8463fba3cdaf25e23a1486ad0afadf7c4086a` were read earlier in this run and reopened for the present comparison. Their unresolved weighted material term has not been removed.

## Joint convexity and signs

Writing the height increments as `s_i=-beta dh_i`, direct differentiation gives exactly J5. The minimum of the first two squares in the decision increment is `h^2(s0+s1)^2/(x+y)`. Weighted Cauchy--Schwarz bounds the remaining possible negative square by

    (h/2)(s0+s1)^2
       <=(1/2)(sqrt(g1/g0)+sqrt(g0/g1))
                              (g0 s0^2+g1 s1^2).

The coefficient is at most cosh(B/2). This proves joint convexity and the stated strict height Schur reserve.

The height gradients have the displayed negative sign once `R>=exp(B/2)`, because `h/g_i<=exp(B/2)`. Their exact sum is `-beta[L_R+R(1+ell)]`. Thus multiplying the ORIGINAL upper height source by these nonpositive gradients gives J8 with the correct inequality direction. Its bracket is nonnegative before averaging. No signed functional is incorrectly used as a positive relative source.

The optimizer `theta=(1/2)log(a1/a0)` follows by differentiating the observed two exponentials. The ratio bound gives `|theta|<=B/2`. At zero gray entrance the negative gray correction vanishes and the square-root Jensen gap is strictly positive. Its zero-observation limit leaves exactly the displayed nonpositive gray term.

## Finite translations and the original row

Joint convexity gives J9. The weighted decision derivative at the old optimizer is exactly `exp(theta)a0-exp(-theta)a1=0`. After a common Gaussian translation, the unweighted decision term therefore cancels. With a source-dependent q it instead equals the PLUS signed term `int Delta theta H_q` in J12; the sign agrees with the Bregman expansion used there.

For the material derivative, the actual expression is `sum_i b_i Yf_i`. Since `A_k f_i<=C` for the ORIGINAL comparison row and `b_i<=0`,

    sum_i b_i Yf_i
       >=C sum_i b_i - sum_i b_i L_k f_i.

Adding the actual q-forward collision gives exactly the paired expression `q A-k d` in J14. In particular the k multiplying d has NOT been replaced by the selected q. The aggregate unweighted inequality `int A>=int d` gives no sign for `int k d`. This remains a real gate.

The source backprojection and the first variation are legitimate because the decision is held at the old actual optimum; its infinitesimal variation cancels by the same stationarity identity. The covariance derivative remains a separate term. Full paired core/tail integrability is invoked only at a fixed classical stage, without separating divergent unpaired terms.

## One active constraint and exact LP

At an inactive cap f_i=H the velocity second differences are nonpositive. For the actual smooth flat DCC cap its material derivative is zero; more generally at a one-sided temporal maximum the upper derivative is nonpositive, which is already enough. Since q>=a>=delta, its entire height-plus-curvature constraint is automatic.

For the active field, subtracting the literal constant-a outside-annulus action yields exactly J16. The q-dependent objective is A, because the material derivative is fixed while q is varied. The annular measure is finite and the two integrands are integrable, so the row interval is weak-star compact and its two moment coordinates form a compact convex set. A strict feasible margin gives finite-dimensional strong duality. The dual has the stated endpoint integrand and the multiplier is attained: comparison with the strict reference forces the dual objective to grow at least linearly in eta.

Complementarity gives the endpoint rule away from the zero set. The zero set cannot be discarded; it supplies the binding constraint when needed. Evenness is preserved by symmetrization. Comparing the optimal Lagrangian with the reference yields `eta epsilon<=V-J_ref`, then the claimed `(b-a)int|A|` bound. The final convex mixture with weight `e/(epsilon+e)` restores an approximate row's constraint exactly.

The LP result is pointwise and finite-stage. No Borel self-consistent feedback or uniform entropy-relative multiplier estimate has been inferred. Those are correctly retained as separate obligations.
