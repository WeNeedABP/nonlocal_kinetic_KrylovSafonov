# Review of the actual reset collision interaction

CANDIDATE_VERSION: `reset_crossing_interaction.md`, frozen `be54acddda639db3863f89ff8eb770b8514f1ebf`, RCI1–RCI4.

REVIEW_MODE_AND_PROVENANCE: Root read the complete candidate on2026-10-24 and reconstructed every displayed calculation, after reading the complete RL source and its separate audit. The author was small_contrast_independent_audit. Root had discussed two-copy crossing as a research direction but did not derive this candidate's proofs. This is a written shared-thread reconstruction, not formal verification or blinded external review.

VERDICT: NO_GAP_FOUND within the explicitly stated real-line, finite-activity, upper-cutoff and global-reset model. No ordinary overlap or full-target conclusion is included.

RCI1–RCI3: The two independent jump martingales have zero mutual bracket. Reset contributes exactly q(kappa_*+V_i^2) to each martingale bracket and drift -qV_i. The position difference is continuous of finite variation, so differentiating phi_delta'(Y)W introduces only phi_delta''(Y)W^2, the reset drift, and a mean-zero stochastic integral. Solving J'+qJ=2C and integrating I'=J gives precisely the kernel h(T-t). Stochastic Fubini gives Y_T=Y_0+h(T)W_0+integral h(T-t)dN_t; orthogonality to the initial sigma-field is valid. The bracket lower bound and the L1/L2/L4 interpolation give i_T, and the two initial-error allowances leave the claimed i_T/4 lower bound. All constants are independent of the microscopic jump cutoff, with the explicitly retained initial moment controls.

RCI4: Fixing the microscopic cutoff makes the total event rate r finite and constant. The independent no-event core branches have the stated uniformly positive probability, cross with relative velocity near2a, and their position errors are O(ell^2) on the fixed time interval. The outgoing posterior energy is bounded by r because its squared label differences are at most one; hence its loss on the length2ell crossing interval vanishes.

The stronger labeled-trace assertion uses the actual full-law posterior. Conditional on an original event with no reset, the velocity distribution contains a convolution by a bounded jump-mark density. Conditional on a reset, its last reset density supplies the same bounded-density property. The common initial component remains bounded in velocity. Consequently the opposite law assigns only O(ell^2) mass to each narrow core-velocity interval. The identities b mu0<=mu1 and(1-b)mu1<=mu0 then give the stated posterior-error bounds on the no-event sublaws. Independence of the two paths, bounded core velocities and the kernel bound1/(2ell^2) make the integrated label-factor error O(ell). On the core event, the change of variables along its affine crossing gives a nonvanishing integral of eta_(ell^2)(Y)W^2. This proves RCI4.4 with its exact shrinking-interval quantifiers.

The obstruction does not exclude fixed-interval observability. The positive interaction is a mollified collision trace, not a product of limiting singular densities and not ordinary spatial overlap. These limitations are essential and are stated correctly in the source.

## RCI5 addendum: large reset rate

CANDIDATE_VERSION: complete RCI5 in `reset_crossing_interaction.md`, frozen `6aef42e42628c8e7286078f77fcfe7cc682170f3`. Its prefix before RCI5 is exactly the previously reviewed `be54acddda639db3863f89ff8eb770b8514f1ebf`.

PROVENANCE_AND_VERDICT: Root read the complete addition and reconstructed it on2026-10-24, with the same shared-thread provenance as the preceding review. NO_GAP_FOUND for RCI5.1–RCI5.6. No spatial overlap, total-variation or full-target conclusion follows.

The reset moment equations give uniform velocity second and fourth moments for q>=1. For the actual martingale convolution M_s=integral_0^s h(T-t)dN_t, its squared-jump rate has second moment at most C/q^2, and its fourth-jump rate has expectation at most C/q^3. These use velocity fourth moments only. The signed third rate satisfies |c|<=sqrt(ad), so the exact jump expansion of M^4 is bounded by8M^2a+3d. Taking a supremum of expected fourth moments gives F<=CT sqrt(F)/q+CT/q^3 and hence the stated C_T/q^2 bound. Localization is justified without a spatial fourth moment: the exact identity M_s=Y_s-Y_0+h(T-s)W_s-h(T)W_0 involves only the velocity time integral Y_s-Y_0.

The reset bracket lower bound and qT>=2 give E M_T^2>=b_T/q. L1/L2/L4 interpolation therefore gives E|M_T|>=c_T/sqrt(q). In the collision identity, subtracting both the terminal initial-displacement error and the two initial terms costs at most2[E|Y_0|+h(T)E|W_0|]+delta. The allowances c_T/(8sqrt(q)) and c_T/(4sqrt(q)) leave c_T/(2sqrt(q)) before dividing by two. Finally h<=1/q gives the unweighted lower bound c_T sqrt(q)/4. All constants retain the listed fixed T, jump cutoff L, reset-law and velocity-moment dependence; neither an epsilon limit nor a Brownian approximation is used.
