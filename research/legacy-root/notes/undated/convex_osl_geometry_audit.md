# Audit of the convex/OSL geometry obstruction

**CANDIDATE_VERSION:** Complete convex_osl_geometry_obstruction.md, COG1–COG5, frozen Git blob b96e67ca4df4ae82e2c52bf05431853906b710c0.

**REVIEW_RESULT:** NO_GAP_FOUND for the complete stated geometric counterexample. This does not concern an admissible positive-diffusion counterexample. The example has zero collisions throughout.

**REVIEWER AND PROVENANCE:** The counterexample_probe worker performed this review separately from the author theorem_interface. Before reading the frozen file, the reviewer had discussed the possible OSL decomposition with root and authored the positive DGB graph barriers that motivated that question. The reviewer received the author's outline and frozen hash. This is therefore an independent reconstruction by another worker, not a fresh-context or external-expert review. The entire candidate, MI1–MI3, and the exact CTP6 interface were read. No candidate edits were made.

## 1. Dust measure, curve-nullness, and the primary projection source

At level n the product dust has 4^n squares, side 4^(-n), each mass 4^(-n). Taking 4^(-n)<=r<4^(1-n), the number of such mesh squares meeting a ball of radius r is bounded independently of n. The stated upper mass bound C r follows. It implies mu_0<<H^1 by ball covers. The level covers give H^1(E)<infinity, and the positive total mass plus the mass bound gives H^1(E)>0. The endpoints of cylinder intervals do not create atoms or alter this count.

For a Lipschitz curve gamma and A=gamma^(-1)(E), each coordinate image lies in the null set C. The scalar area formula implies integral_A |gamma_i'|=0 for both coordinates. Hence |gamma'|=0 almost everywhere on A, and the curve area formula gives H^1(gamma(A))=0. Since the measure is supported on E and absolutely continuous relative to H^1, every such curve has zero mu_0 mass. Restricting unbounded parameter intervals to countably many bounded ones preserves the conclusion.

The reviewer independently opened the primary PDF [Tao, arXiv:0706.2646v2](https://arxiv.org/pdf/0706.2646). Theorem 1.6 on printed page 2 supplies zero average projection length for purely unrectifiable finite-length planar sets; Example 1.8 on printed page 3 is exactly the base-four product set used here. The source also records comparability of spherical and Hausdorff length. Thus the theorem hypotheses match the independently verified dust properties. The map t -> arctan(t) is bi-Lipschitz on [0,1], and x+t v differs from the corresponding orthogonal projection only by a positive scalar. Therefore Leb(C+t C)=0 for almost every t in (0,1). No quantitative projection estimate is imported.

## 2. A singular projected occupation on a full time interval

The set F is the continuous image of the compact set [0,1] x C x C under (t,a,b)->(t,a+t b), so it is compact and its sections are measurable. The projection theorem and Fubini give two-dimensional Lebesgue measure zero. The free law assigns its full unit time-occupation mass to F. This is a genuine spacetime singularity, not merely concentration at an exceptional deterministic time.

For V=V_0 and X=X_0+t V_0, the mass and momentum equations hold with zero interior source. Extending by zero in time adds only finite endpoint traces. Bounded velocities justify every moment and test. The function W is jointly convex because it is an expectation of absolute values of affine functions; its global Lipschitz bounds follow from 0<=V_0<=1. Differentiating absolute value distributionally gives exactly the matrix in COG2.2, including the negative off-diagonal sign. Each component is dominated in total variation by 2m, hence is singular.

## 3. The monokinetic assertion is not an unjustified singular-part restriction

The reviewer reconstructed MI's interaction estimate at the frozen dependency moment_interaction.md, eac872ed9584705971170a3f79db6be08550a871. A common positive spacetime convolution preserves the positive moment matrix. The finite endpoint traces and bounded mass/velocity give a uniform integral bound on m_epsilon q_epsilon-j_epsilon^2. Under the positive convolution measure, two applications of Cauchy–Schwarz yield

    ((sqrt(Var) m)*phi_epsilon)^2
       <=m_epsilon q_epsilon-j_epsilon^2.

The weak L2 limit therefore identifies sqrt(Var)m as an absolutely continuous measure. Because m is wholly singular, Var vanishes m-almost everywhere. Conditional velocity is then a point mass, and the rank-one density formula COG3.2 follows. This argument uses the full moment equations before decomposition; it does not discard a transport derivative of an absolutely continuous kinetic component. The KT objection to setwise restriction does not apply.

This monokinetic conclusion holds for the spacetime disintegration, equivalently at almost every time with its projected marginal. It need not be asserted at every exceptional individual time. COG4's curve-null property, by contrast, does hold at every time independently, so these different quantifiers are compatible.

## 4. OSL graphs are rectifiable even on arbitrary graph domains

For a graph with finite upper OSL constant L, w=b-Lx is nonincreasing on its domain. Thus Delta x Delta w<=0. The rotated coordinates satisfy

    |Delta btilde|^2-|Delta a|^2=2 Delta x Delta w<=0.

The a-coordinate is injective, since Delta a=0 would force Delta x=Delta w=0. The transformed graph is therefore contained in the graph of a 1-Lipschitz function on its a-coordinate set. A Lipschitz extension to the whole line exists, and undoing the fixed rotation and shear yields a Lipschitz parametrized curve. Countably many bounded parameter intervals cover the entire graph. Neither a uniform L nor a full spatial-line domain is needed.

The inverse free shear is linear and sends Lipschitz curves to Lipschitz curves. Hence every OSL graph has zero mu_t mass by the initial dust's curve-null property. The same holds for a lower OSL bound by the opposite rotation. For a jointly Borel countable time-dependent graph family, Tonelli proves the zero spacetime mass claim. No measurability of the chosen OSL constants or of the Lipschitz extensions is required; the event itself is jointly Borel and its mass is zero at each fixed time.

Thus even a countable OSL cover with constants depending arbitrarily on the graph and the time cannot cover positive mass of the monokinetic singular slope in this example. The obstruction survives localization to any positive-mass spacetime subset.

## 5. Scope and retained obligation

The complete construction refutes a deduction from joint convexity, exact free mass/momentum equations, bounded velocities, singular projected occupation, and rank-one monokinetic Hessian density alone to countable OSL graph structure. The reviewed CTP6 interface is convex_tomography_potential.md, d1133b95a39f3f5671b69f4883e905dd08d1b34f. The example shares that geometry but not the full-kernel positive collision production CTP2.2.

Adding smooth convex curvature leaves the singular Hessian unchanged, as stated, but is not asserted to preserve a probability-moment representation. The original positive-ellipticity target, measurable-graph occupation estimate, and any collision-assisted OSL decomposition remain unresolved. The candidate's limitations are accurate; no mathematical repair is requested.
