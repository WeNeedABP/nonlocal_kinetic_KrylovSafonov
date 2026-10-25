# Whole audit of the all-dimensional actual tail approximation

Date: 2026-10-25. Reviewer: `/root/direct_regularization`.

CANDIDATE_VERSION: `linear_tail_all_dimensions_20261025b.md`, complete LTA1--5, frozen Git blob `cf326d07f7142ba1774f7650de70aa2f9098cf60`.

PROVENANCE: I am a separate research worker in the same project window. I had already read the scalar TTC/LTB construction, derived related Gram estimates, and authored ESO's conditional actual-law interface. Root supplied the completed candidate and asked for a whole audit. Before reading it I independently flagged the directional normalization and joint Fourier nondegeneracy checks. I read the full candidate, the full scalar LTB audit, and the full directional companion `tail_transport_all_dimensions_20261025b.md` at blob `69f57b0ac0ef63265a2586f4d12610e953d899ff`. I reconstructed the proofs below. I did not alter the candidate. This is written model scrutiny, not formal verification or external expert certification.

VERDICT: **NO_GAP_FOUND** in LTA1--5 in their stated auxiliary scope. The interface is actual and all-dimensional. It does not prove a uniform projected occupation modulus, a positive overlap bound, or the target Holder estimate.

## 1. Representation and its normalization

The scalar directional density is |r|^(d-1)K(r theta). Increment evenness makes it even, and multiplying the target inequalities gives exactly the scalar exponent -1-sigma. Signed radial coordinates with ordinary surface measure count each nonzero vector twice, so the factor 1/2 in LTA1.1 is required and correct. For d=1 the two points of S^0 cancel that factor, recovering the scalar construction.

For the positive tail H(u), its bounds are lambda u^(-sigma)/sigma and Lambda u^(-sigma)/sigma. Inverting H(T(r))=r^(-sigma)/sigma proves the stated two-sided linear bounds on T. Differentiation at Lebesgue points gives T'(r)=r^(-1-sigma)/k_theta(T(r)), and substitution of those linear bounds proves the exact l,L. Its positive tail is strictly decreasing and continuous; measurable inverse level sets prove joint measurability without an angular derivative.

Direct substitution y=r^2/(2q) gives

    integral_0^infinity (2pi q)^(-1/2)exp[-r^2/(2q)]
                         q^(-1-sigma/2)dq
      =2^(sigma/2)Gamma((1+sigma)/2)|r|^(-1-sigma)/sqrt(pi).

Thus the displayed c_sigma and the event intensity c_sigma dtheta/2 are correct. The cutoff incomplete-gamma exponent remains (1+sigma)/2 because the mixed Gaussian is scalar, even when the physical velocity dimension exceeds one.

## 2. An explicit process with uniform marginal bounds

The small-clock joint mark has second moment Nb^2q. Its q integral is finite because sigma<2, so it defines a centered additive Levy process on the full finite configuration space. Large-clock events have the stated finite Poisson rate. Interlacing their Borel pre-state maps with the additive process is a finite recursion on each bounded time interval and needs no regularity of the state rule. Every update is finite; the additive path is cadlag and locally bounded. Positions obtained by its time integral remain finite. Reversing the transport sign changes none of these facts.

The original maps and the baseline linear map are odd, so symmetric compensation introduces no drift. No first absolute moment of the full-jump measure is inferred when sigma<=1. Extending coefficients away from a compact comparison region and stopping before use of that extension is legitimate.

The q>=a Gaussian mixture is the full scalar stable density times F_sigma(r^2/(2a)). Pushing it through T gives the first term of LTA3.1. The baseline multiplier is b^sigma=lambda, giving the second term. Polar reconstruction cancels the |r|^(d-1) factor and returns the target spatial exponent -d-sigma. Direction reversal leaves the formula unchanged by increment evenness.

For small receiving radii the baseline term supplies lambda[1-F_sigma(1/2)]; for large radii the inverse-tail lower bound supplies lambda F_sigma((lambda/Lambda)^(2/sigma)/2). Their minimum is strictly positive and independent of a. The upper bound is Lambda+lambda<=2Lambda. These are changed structural constants, not a claim that the approximants retain the original sharp lambda,Lambda.

## 3. Classical-test consistency

Only q<a changes. The centered Taylor formula bounds either map's averaged increment by its squared displacement times the velocity Hessian norm. Integrating q times q^(-1-sigma/2) proves a^(1-sigma/2), with the finite sphere factor absorbed into the structural constant. No coefficient difference between nearby source states is used.

For locally C2 tests, choose a common velocity neighborhood of the compact source set. The local Taylor estimate applies on displacements inside that neighborhood. On its complement, |T(sqrt(q)G)|<=L sqrt(q)|G| gives a Gaussian tail exp(-c/q), times the bounded exterior amplitude. Its q integral tends to zero. This proves the compact-uniform classical-test error for a fixed bounded representative. Essential exterior bounds can instead use a bounded clipped representative, whose null-set change is invisible in the comparison interface described in section 5 below.

## 4. Full joint kinetic density at fixed positive times

For one coordinate, deleting q>=a from the full subordinator exponent changes it by at most the finite rate of those events. Rotational invariance gives a positive multiple of |eta|^sigma for the full exponent. For N coordinates the corresponding angular function is

    integral_S [sum_i(eta_i dot theta)^2]^(sigma/2)dtheta.

It is continuous on the unit sphere in (R^d)^N and strictly positive there: if its integral vanished, every eta_i would have zero scalar product with almost every direction, hence would be zero. Compactness gives the claimed lower bound. Rank-one directional noise at a single event is therefore no obstacle to this unconditional joint Fourier argument.

The kinetic characteristic exponent integrates psi_a(eta +/- r xi). Rescale r=t u. The nonnegative function integral_0^1|A+uB|^sigma du has a positive minimum on |A|^sigma+|B|^sigma=1 because a nonzero affine vector function cannot vanish almost everywhere. This proves LTA4.2 in every finite configuration dimension. Its exponential bound is integrable with every polynomial weight; Fourier inversion supplies a bounded smooth joint density for each fixed positive elapsed time and cutoff.

For the last-event argument one can condition first on the entire finite large-clock schedule up to deterministic t, then on the history through its last event. Its time is strictly below t almost surely. The future additive baseline increment is independent of that history and schedule, and has the positive-time kinetic density just proved. Integrating these conditional densities proves fixed-t absolute continuity from every initial law. This does not incorrectly treat a last-event time as a stopping time. The constants may diverge as a->0 or as the last-event age tends to zero.

Fubini gives occupation absolute continuity; a killed/stopped pre-exit occupation is dominated by the unrestricted nonnegative occupation. These conclusions are qualitative only.

## 5. Essential data, exit receivers and conditional iid

At a compact comparison source, continuous exits stay inside the classical region and use continuous values, bounded by the essential interior norm. A jump reaching outside that classical neighborhood is separated from the compact source by a positive velocity margin. The Levy-system compensator has a Lebesgue density in receiving velocity. For almost every (t,x), a null exterior set has null velocity section, and LTA4 makes exceptional (t,x) source bases invisible. Tonelli therefore shows that such an exterior null set receives zero expected jump count. Jumps exiting the smaller comparison set while still inside the classical neighborhood already use bounded continuous values. This is the precise separation relevant to the candidate's exit discussion.

One can apply localized Ito/Dynkin to a smooth continuation agreeing on the compact classical neighborhood and include the separated receiving correction at the exit jump. This proves the bounded f and f^2 comparison interface with LTA3's residual. The candidate properly distinguishes this null-receiver argument from terminal absolute continuity at arbitrary stopping times, which is not proved or needed.

The linear slope b lies in [l,L], so every frozen directional interpolation estimate from the companion applies at every q, including the baseline range. This removes the finite-clock absent-annulus restriction in actual bounded-test calculations. The companion's original-law convex-transfer result is a separate statement; LTA does not silently use pointwise independent-coordinate bounds.

For own-state rules and iid initial states, condition on the entire marked time/direction/size clock. On bounded intervals the sum of q<a is finite almost surely. Each coordinate has its own independent scalar Gaussian series with deterministic directions under this conditioning; conditional L2 convergence, or the corresponding independent Gaussian martingale construction, gives independent identical baseline paths. The finite own-state recursions preserve conditional iid. Full-configuration rules need not do so, as stated. Future clock conditioning does not turn source-dependent Gaussian marks into common coordinate noise.

The actual-law interface used conditionally in ESO is therefore available for all d with the compact stopping and receiving conventions stated here. No lower overlap or uniform small-set occupation estimate follows from this audit.
