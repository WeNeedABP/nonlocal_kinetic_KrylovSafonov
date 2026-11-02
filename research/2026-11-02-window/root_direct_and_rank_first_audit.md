# Independent reconstruction of the first direct and rank results

Date: 2026-11-02. Auditor: /root, separate from the three source authors.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: source proofs and their exact inherited inputs were read; the fragile calculations below were reconstructed. This is written mathematical review, not formal verification and not a whole-target audit.

## A. Residual compression sharpness

CANDIDATE_VERSION: direct_subcritical_residual_compression_sharpness.md, blob 130950917bc3cf857da423b6d426d9af0f9dc4ba, SRS1--6.
VERDICT: NO_GAP_FOUND in the stated auxiliary theorem, including its radial extension.

The capped radial potential is smooth for every positive epsilon and has a uniform first-derivative bound. Taking f=exp(A q_epsilon) and h=-L f makes the original equation exact. The small-mark integral is uniformly bounded precisely for sigma<1 by the first difference bound; the large-mark integral is finite uniformly. All constants use a fixed kernel and fixed cap parameters.

The trial v=0 excludes all maximizers outside the uncapped core. Within that core strict concavity gives the unique maximizing velocity, parallel to c in any dimension. Its critical equation implies |v|<=k epsilon/sqrt(1-k^2), with k<1 structural. The resulting entire center ball is compressed while the actual source is paid. At the central contact the globally valid upper test is zero, so the residual is exactly exp(A q_epsilon(w))-1; there is no missing transport term.

MOST_FRAGILE_STEP_RECONSTRUCTED: after w=epsilon y, the limiting radial residual at sigma>1 is dominated by C(sqrt(1+y^2)-1)y^(-1-sigma). Its integrability requires exactly 1<sigma<2. Integration by parts gives I_sigma=(1/(2 sigma)) B(1-sigma/2,(sigma-1)/2). At sigma=1 the replacement by A w on [epsilon,r] leaves O(1) error, giving the exact logarithmic leading coefficient. Sphere area replaces the one-dimensional factor two.

SCOPE_CHECKED_AND_NOT_CHECKED: actual bounded classical solutions, bounded forcing and a precise obstruction to the auxiliary no-compression conclusion below order one. The solutions are uniformly Lipschitz and are not target counterexamples.

## B. Upper-Lipschitz two-mark density component

CANDIDATE_VERSION: direct_lipschitz_transport_two_mark_component.md, blob aaa09c4fb36c53da454480610a81f3e365ed4ffc, LTC1--5.
VERDICT: NO_GAP_FOUND in the constant-Levy-center theorem.

The uniform finite-mark channel is dominated by the stable measure. Its residual is an independent Levy process; the residual maximal tail estimate is uniform in the channel radius R. Thus choosing the residual cutoff before R is legitimate. Exactly two channel marks in separated time bands has the stated positive probability and uniform mark density.

Fixing final velocity makes the intermediate velocity affine in the first mark and leaves velocity after the second mark unchanged. Bounded transport error gives an affine covering with slope t_2-t_1>=T/3. Gronwall gives the upper Lipschitz constant K_v T exp(K_x T). Global |g-v|<=r implies K_v>=1, so the denominator is positive.

MOST_FRAGILE_STEP_RECONSTRUCTED: for a continuous L-Lipschitz interval map covering the target interval, every Borel target section E has preimage length at least |E|/L, by the outer-measure Lipschitz image bound. The mark coordinate change has determinant one. Integrating these sections, then the independent good residual event, proves the lower density component without a lower derivative or injectivity.

SCOPE_CHECKED_AND_NOT_CHECKED: a positive component can coexist with an atom. The theorem assumes a constant Levy center and structural upper distortion. An arbitrary state-dependent residual cannot be conditioned as an independent frozen path. No extension to the target rows is asserted.

## C. Actual source-Palm crossing and rank traces

CANDIDATE_VERSION: rank_source_palm_crossing_and_receiving_trace.md, blob b3f9a4bd2900df59e681f637a589878c3fe6e01b, RSP1--12.
VERDICT: NO_GAP_FOUND in CIE's stated proper row classes.

Supporting arguments read in full: lower_activity_conditional_inverse_speed_exponential_count.md, CIE1--8, and carrier_packing_positive_rank_collision_measure.md, PRC1--7 including its formula PRC8. RSP's reference to conditional CIE9 is to the numbered formula, not a missing section.

At each selected actual source, conditional exponential crossing control retains the post-jump weight W. Only that present weight is compensated. Its singular term is bounded by a spatial negative power, paid by buffered independent-pair concentration; bounded annular marks preserve positive sub-stable moments. This use of the original independent pair law does not freeze the response after the mark.

The first-hit split has exponents beta(1-beta/(beta+r))=beta r/(beta+r) and r beta/(beta+r); the stable maximal error has a larger exponent. Jensen under the finite, nonnormalized source-marked measure then gives h^kappa log(e/h).

MOST_FRAGILE_STEP_RECONSTRUCTED: PRC8 is an identity of measures on one entire buffered interval outside one first-path null set. Hence the positive total-variation domination applies simultaneously to all source-dependent intervals, including the extension by thinning coins; it can be summed over actual first-path sources. No future crossing count enters a predictable compensator.

The bounded-intensity factorial-pair calculation gives E[C_h(C_h-1)]<=L^2 h^2, yielding the O(h) cap error. Conditional sub-stable increments give the stated bounded-Lipschitz receiving modulus. Predictability transfers a Borel ordinary graph to pre-jump values only. The post-jump birth law has a diffuse annular mark, while every positive-age receiver is ordinary-occupation dominated. RSP12 correctly retains both h^(-1) times the approximation error and the Lipschitz constant times the weak modulus.

SCOPE_CHECKED_AND_NOT_CHECKED: the source-Palm regularity is new at this scope. It neither transfers the graph to post-jump values nor removes the h^(-1) receiver cap, and it does not extend the proper crossing classes to arbitrary rows.
