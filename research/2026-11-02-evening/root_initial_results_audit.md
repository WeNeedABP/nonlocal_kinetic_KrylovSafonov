# Audit of the first evening results

Date: 2 November 2026. Reviewer: /root, independently reconstructing the written arguments.
Status: NO_GAP_FOUND within the auxiliary scopes below. This is a written mathematical review, not formal verification and not an audit of a complete target solution.

## Frozen candidates and scope

- `physical_finite_proposal_response.md`, blob `d521caf4f09e72250d16f80eea2f5ca6eb70a5e8`: exact response identities on one actual law, at a fixed finite proposal annulus. The original small-jump process is retained. The local FPR identifiers refer to this evening note, not the older fine-recursion note.
- `covariance_proposal_information_calibration.md`, blob `806e0417d841e106ada0df68c7f69d2055536586`: exact one-proposal information decomposition, a finite common chain, a kinetic finite-atomic calibration, and the cost of adding a stable floor.
- `covariance_full_row_observation_risk.md`, blob `8ce5579356327f65352d91e95da7835688fe14a3`: full-row noisy-risk bound, with its explicit observation-scale loss.
- `entropy_entrance_dimension_and_required_dissipation.md`, blob `222d010cb49aa67bd9d7cc6d8d8898c0eb96ae37`: Laplace/local-age exponents and consequences for the existing exact source identity. The scalar bounded-jump whole-graph and source-moment premises remain.
- `entropy_normal_subcurrent_lift_obstruction.md`, blob `6651dd5699df07b4519ad08b5c4da6ad0c9d48aa`: an elementary counterexample to a general inherited-lift implication, with no claim about a special convex-gradient Minty lift.

The exact target was recovered from `../../launch_message.txt`. None of these notes establishes the requested unrestricted Holder estimate or an admissible classical counterexample.

## 1. Chronological response

For the accepted/rejected score, the two compensators cancel exactly. Its quadratic variation rate is

`a^2[k+k^2/(L-k)]=a^2 k/(1-k/L)`.

With `L=2 Lambda`, it is at most `2 Lambda a^2`. Independent rejection noise has no simultaneous original jump and does not alter original martingales. A stopped score includes the actual exit jump. The product of the terminal predictor martingale and this score gives the difference of the two POSTproposal conditional terminal means. The preproposal predictor terms cancel against the two compensators; there is no suppressed drift or assumed translation of the future path.

For terminal variable `M_tau`, optional sampling gives the actual receiving increment of the original profile. Initial measurability of I and zero conditional mean of the score allow the terminal product to be written with `M_tau-I`. Conditional Jensen transfers the terminal error bound to bounded earlier stopping times.

The frozen readout is a different observable. Subtracting its receiving increment leaves precisely the continuation defect in FPR3. No sign follows from the score estimate. For a smooth readout, the Dynkin remainder contains the FULL generator outside the testing annulus and both real time faces. The repaired finite-variation integrability qualification is necessary for the score/drift product and is explicitly stated. For a stopped posterior application, the chosen readout must be specified consistently; the algebra does not assert that a full-law posterior becomes the posterior of a killed law.

## 2. Proposal information and the kinetic calibration

Conditioning first on the acceptance bit yields the two posterior means `b+c/a` and `b-c/(R-a)`. Conditional-variance decomposition gives acceptance gain S, followed by the nonnegative loss D on erasing the record. Refitting the predictor contributes the further nonnegative term C. Thus the frozen score is exactly `R(S-D-C)`, not acceptance information alone.

The four-state derivative follows directly from `q'=Lambda(1-q)-lambda q` and the observed information `(q-1/2)^2`. At q=3/4, its value is `(Lambda-3 lambda)/8`; it can be positive with an exact immutable state profile.

In the kinetic calibration, only the second velocity coordinate jumps, while the first stores the immutable smooth cosine label. The inward proposal has one half of the chain rate; the Gaussian outward contribution tends to zero. Strict positivity survives at finite positive observation parameters by dominated convergence and then on a short physical interval by continuity. For a general approximate identity, the outward contribution need not vanish; the stated scalar inequality gives its nonnegative lower limit. This distinction is retained.

The added isotropic floor has eigenvalue `a_epsilon=kappa J_(2,sigma)(pi/epsilon)^sigma` on the first cosine. The square identity `cos^2 y=(1+cos 2y)/2` gives exactly

`3/8 - exp(-a_epsilon T)/2 + exp(-2^sigma a_epsilon T)/8`

for the terminal label error. It approaches 3/8 at fixed T. This test cannot refute the target: finite atoms violate the requested density bounds, and the full stable floor removes the invariant high-frequency label used by the example.

## 3. Full-row observation risk

The free coordinate `W=(X-tV,V)` has jump direction `(-tw,w)` and no transport drift. Product Student noise has bounded relative first and second derivatives in that direction. Applying the same inequalities separately to the two positive tagged convolutions bounds the logit derivatives and hence the posterior's centered second difference.

The exact binary coefficient covariance is `b(1-b)(k_1-k_0)`. Pairing w and -w before estimating gives a centered covariance term and a nonpositive pair of squares. The integral of `min(1,A_t^2 |w|^2)` against the stable measure equals a finite structural constant times `A_t^sigma`, by radial scaling. This proves the stated risk-weighted upper information rate. The L1 chain rule for the quadratic perspective is legitimate because its two first derivatives stay bounded on `0<=q<=p`; positive convolution allows the local smooth calculation, and L1 truncation removes the compact restriction.

The resulting rate is of order 1/h at velocity observation scale `h^(1/sigma)`. It therefore supplies no uniform positive fine-observation risk. The exact contrast coefficient also checks: maximizing `(a-l)(u-a)/(a(1-a))` gives the displayed Hellinger-type square; the endpoint-channel randomization argument covers intermediate rates.

## 4. Entrance dimensions and the exact remaining bill

I read the exact JRS1--7 source, including its incoming moments, whole-graph escape, source-event Bregman limit and both entropy faces. Its scaled identity concerns the same law and same source as the entrance measure.

The Laplace lower bound uses mass within h. For the upper limsup, split at `h^(1-epsilon)` and use every eventual power below the lower local exponent. For the upper bound on the liminf, choose radii realizing the upper exponent and use `h_n=r_n^(1+epsilon)`; the exponential tail is then negligible. The positive-part endpoint cases zero and infinity are included. These arguments require no regular variation.

The source-integrated ratios are dominated by `1+log(1+Q)`, integrable by the saved Q moments. Hence an existing local exponent d gives the leading coefficient `integral (1-d)_+ d beta`. A positive atom has exponent zero regardless of how small its mass is. The precise sector is `{p theta>0}`; for the true accepted source, p is positive beta-almost everywhere as stated in the revised note.

The cumulative density `r[log(1/r)]^p` has age exponent one but produces `g_h~[log(1/h)]^p`. Thus absence of a leading logarithm still leaves an unbounded `p log log(1/h)` bill. The conditional equality of normalized dissipation uses the initial entropy face to bound the scaled current from below; an upper current bound alone would not suffice. No favorable actual-source dimension or density is proved.

## 5. Subcurrent lifting test

The two physical curves are Lipschitz, forward in time and normal. Their upper-envelope restriction is itself one Lipschitz curve, because the projected multiplier-boundary atoms cancel at crossings. Upstairs, the chosen lift puts the crossings on two distinct sheets. A bounded test can select the alternating signs at any finite number of crossings, so the local boundary variation is unbounded. The inherited lift is not normal even though it has finite mass and the old projection has no mass cancellation.

This disproves only the general shortcut. It does not exclude a new lift that connects the two sheets, or special compatibility supplied by the actual convex-gradient chart and its entropy traces.

## Actual next obligations

The physical route must estimate the continuation/readout combination on the original sharp two-anchor family, with a kinetic argument using the stable floor. The entropy route must pay the actual source logarithm up to an additive constant after scaling by h; identifying its leading coefficient alone is insufficient. The proposed exact-profile Markov replacement and uniform normalized entropy measures are separate candidates still under development at the time of this audit.
