# Whole audit of affine-phase projected occupation

**CANDIDATE_VERSION:** Complete affine_phase_occupation.md, APO1–APO6, frozen Git blob 71593f11664fcca8abe8ee32dc977b33d26ca108.

**REVIEW_RESULT:** NO_GAP_FOUND for the complete stated occupation theorem, actual cutoff construction, qualitative occupation absolute continuity, and classical-test interface. The additional one-affine-spacetime-phase hypothesis remains essential. This audit does not assert the unrestricted target theorem or independently replace the separate PDE Holder consequence.

**REVIEWER AND PROVENANCE:** The counterexample_probe worker read and reconstructed the entire frozen candidate separately from its author proof_route. Before the freeze, root and the author described the proposed band-clock mechanism; this reviewer pointed out the need for a fixed positive small-jump lower bound and prechecked nonlinear bi-Lipschitz steering. The dyadic construction in the final candidate implements that bound. This is a separate-worker whole review with prior discussion disclosed, not a blinded or external-expert review. Theorem_interface also independently reviewed the whole frozen candidate and owns a separate report. No candidate edits were made.

The following exact dependencies were read/rechecked, including their complete mathematical bodies where used:

| Dependency | Frozen blob | Interface |
| --- | --- | --- |
| scalar_coupling_probe.md | 45292c4a2feb92d0188446803beb88193493c48b | SCP1–6, including synchronous additive excess, explicit construction and meeting/maximal estimates |
| spatially_homogeneous_fourier.md | e9de79a9fab9997e16dfa03e76c0e0ac93eed51e | SHF1–6 steering, equal-mass sublaws, arbitrary-terminal-function operator estimate and scaling |
| terminal_velocity_barrier.md | 46ebd30b42b974c06cb65a1b933ec09c62d2e3bf | TVB1–2 pointwise barrier and terminal velocity slabs for any actual law with bounded-test Dynkin formula |
| terminal_affine_barrier_audit.md | 529d2f51b0a15b689ec3491a262a765b19c80666 | Prior complete review of the TVB barrier interface |

## 1. APO1: nonlinear transport, full operator contraction, and density

The additive split is valid even when the coefficient below delta is c larger than ell. The excess (c-ell)1_(|w|<delta) is deterministic, even and coupled synchronously; SCP explicitly permits it. Above delta the residual is nonnegative and finite rate. Thus the same difference-process Lyapunov estimates apply with constants depending only on sigma,ell,L.

A globally monotone bi-Lipschitz scalar b is onto. The two intermediate amplitudes solving b(v0+A_pm)-b(v0)=+/-pi have magnitudes between pi/M and pi/m. Holding each intermediate velocity for one half-unit gives exactly the desired +/-pi/2 centered phase while returning to v0. Small time/mark perturbations have uniformly controlled phase error using only the Lipschitz upper bound, not b's differentiability. The large-proposal conditioning argument remains valid for either ordering of delta and the small-driver split radius: after conditioning all large proposals, even predictable small increments are still a centered martingale with conditional quadratic-variation bound C L r0^(2-sigma). The success probability is a product of a positive prescribed-proposal probability and a conditional confinement probability, not subtraction of an unconditional error from a rare event.

The two restricted path sublaws are disjoint and have exactly equal mass p. Their continuations retain the original marginal transition laws. The future velocity coupling is applicable because the coefficient is independent of accumulated Z. On meeting, future velocity paths agree, and before meeting the nonlinear transport discrepancy is at most M H sup|V-V'|. First choosing A in H=A eta^sigma and then eta gives the two stated failure bounds. The paired phases differ from pi by at most 1/4 and their terminal velocities agree, so cancellation holds for every bounded complex terminal f. This is genuinely an operator-norm estimate, not merely an estimate for f=1.

At frequency xi, b_r(z)=[b(v0+r z)-b(v0)]/r retains the same two Lipschitz constants exactly. The removed b(v0) contributes only a constant unit-modulus phase. Hence the block contraction iterates with the stated kinetic exponent sigma/(1+sigma); there is no Taylor remainder or derivative assumption hidden in this scaling.

The scalar Z density follows from integrable Fourier decay. The stronger joint-density assertion also checks: for fixed cutoff, conditioning on the last finite residual proposal leaves a positive additive interval containing a full ell-stable component, so V_t has a density. Disintegration then makes the velocity-valued Fourier transform a density q(xi,v). Its L1(v) norm is exactly the total variation controlled by the arbitrary-f operator norm. Thus q is integrable jointly in xi,v. For almost every v it is the Fourier transform of a finite positive conditional measure and is integrable in xi, so Fourier inversion gives that conditional measure a density in z. Equivalently local inverse Fourier tests and uniqueness give the same positive joint density. No independence of Z and V or uniform joint-density bound is assumed. Killing only restricts the endpoint measure, so both assertions survive killing.

## 2. APO2: one fixed custom cutoff and an exact actual process

On every nonzero geometric band, lambda/2<=a0<=lambda. The separately assigned resonance value has the same bounds. This is independent of the analysis tolerances, the receiving set, delta and the offset. In particular the later velocity-slab exponent cannot deteriorate as the discarded resonance layer shrinks.

The operational-time construction is explicit and positive. The stable reference has coefficient one. The finite acceptance threshold is

    (A-a0)/a0 >=0,

and is bounded by 2Lambda/lambda, so the proposed marked measure dominates it. The physical clock derivative lies in [1/lambda,2/lambda], making its inverse continuous, strictly increasing and bounded on every physical horizon. The operational time required for elapsed T is at most lambda T. Borel a0, including its countably many discontinuities, causes no ambiguity in these pathwise integrals. The finite-proposal recursion uses only the past noise and current state.

Multiplying operational intensities by dq/dt=a0 gives baseline coefficient a0 and residual A-a0 above delta; below delta only a0 remains. The resulting physical generator is exactly k_delta, with dX=Vdt and no extra drift. Symmetry removes the finite-annulus compensators. The positive additive clock and independent-noise recursion justify strong Markov restart in the extended state containing physical time, as well as Borel starting kernels. Bounded-test Dynkin identities follow by operational-time localization and substitution. No weak uniqueness claim for an unspecified rough limiting process is used.

## 3. APO3: rotation, exact band clock, and coefficient closure

The orthogonal rotation has determinant one. On a band with fixed sign epsilon, q=epsilon(y-y_start) is an increasing clock and dt/dq=1/|a+bV|. The transformed coefficient is independent of z precisely because the original dependence is A(at+bx,v,w). Its full additive baseline is c_J, with a nonnegative finite remainder above delta. Extending the coefficient by c_J outside the band fits the same bounds and preserves a common constant below the cutoff.

Direct differentiation gives

    B_J'(v)=epsilon/(a+bv)^2.

On the bounded bands used later, affine continuation at the endpoints therefore supplies a global monotone bi-Lipschitz drift with the exact displayed bounds. Its value at a reference velocity may be large, but APO1's constants depend only on increments through the two Lipschitz constants; the additive constant is only a Fourier phase.

Most critically,

    dq_band/dq_oper=|a+bV|/a0(V)=1/c_J

is constant until band exit. Thus the time-changed actual path and the explicit extended homogeneous evolution can be constructed from the same stable and finite-proposal drivers there. Identification of their killed laws does not appeal to a martingale-problem uniqueness theorem. Outside the band the extension need not correspond to a positive physical clock, and the proof correctly uses only its killed law. The density and joint absolute-continuity statements apply exactly on that interval.

## 4. APO4: excursion count and conditional occupation accounting

For separated core I and outer interval J, completed entrance-to-exit intervals are disjoint. Splitting jumps at eta/4 leaves a square-integrable small-jump martingale M with expected bracket at most C Lambda T eta^(2-sigma); the larger-jump count has expectation at most C Lambda T eta^(-sigma). Evenness makes this decomposition exact without an uncompensated finite-annulus drift.

A completed interval with no larger jump has |Delta M|>=eta. For a finite collection of the stopping intervals, the stopped martingale isometry bounds the expected sum of squared increments by the total expected bracket. Selecting the subcollection without a large jump is only a pathwise decrease of a nonnegative sum, so it does not require that selection event to be predictable. Each larger jump belongs to at most one completed interval. Adding the one possible unfinished interval and passing by monotone convergence proves the expected excursion count. Exit overshoots are allowed throughout.

After discarding the first h clock units on each excursion, the physical loss is at most h/d. Conditional on its actual strong Markov entrance state, the remaining killed Z density is at most C_J h^(-Q). The receiving set is transformed by one fixed rotation and a conditional translation in y; there is no random shear and its area stays |E|. Integration over q,z therefore costs C_J h^(-Q)|E|, with physical weight at most 1/d. The clock range before the comparison stop is bounded by the rotated comparison rectangle's diameter. Summation multiplies the conditional bound by E N and gives APO4.2. The conditional starts may be arbitrary; all density constants are uniform in those starts.

## 5. APO5: uniformity, resonance, finite bands, and a single-family modulus

TVB applies to the new actual process because its fixed lower/upper bounds are lambda/2,Lambda and its bounded-test Dynkin formula was constructed. It is not restricted to an additive physical baseline. This gives a structural velocity-slab exponent, uniform over the entire cutoff family.

If |a+bv|<r occurs in |v|<=R and r<=1/4, the elementary unit-covector estimate forces |b|>=3/[4(R+1)]. Hence the bad resonance region has velocity width at most C_R r. When it is empty no estimate is needed. This handles b tending to zero without silently assuming a uniform nonzero b.

Away from this layer only O(1+|log r|) geometric bands can meet the comparison velocities. Their full |a+bv| ranges lie between r/2 and 2(1+R), uniformly in the logarithmic offset. Each velocity width is at least r/2 since |b|<=1. Removing eta-neighborhoods of their finitely many endpoints has occupation bounded by C N_r eta^kappa. The remaining velocities belong to separated closed cores. The transformed ellipticity and bi-Lipschitz constants, and hence all APO1 constants, are now controlled by r and fixed parameters alone. APO4 can therefore be summed uniformly in theta, offset, coefficient, cutoff and receiving set.

The order of choices r, then eta, then h, then the receiving-area threshold proves an actual vanishing modulus. Taking an infimum of these valid increasing upper bounds defines a nondecreasing modulus. No power rate is needed or asserted. Crucially a0 was fixed before all these choices; only the accounting changes when the tolerance changes. For b=0 the coefficient is position independent and the original homogeneous argument applies directly, including its allowed common additive excess.

## 6. APO6: qualitative joint occupation AC, essential sources, and scaling

For b!=0 the geometric open bands cover all velocities except countably many endpoints and one resonance point. Each exceptional velocity level has zero time occupation by the structural slab bound. A countable exhaustion of each open band by closed cores, followed by their successive entrance/exit intervals, covers almost every occupied time in that band. At continuity times of a cadlag path lying in the band there is an interior neighborhood and an appropriate core; the countably many path discontinuities and excursion endpoints have zero time length.

On each such excursion the conditional pair (Z_q,V_q) has a joint density for positive q, and the physical occupation weight 1/|a+bV_q| is bounded on that particular band. For a fixed spacetime null set, rotation and conditional translation in y preserve its nullity; Fubini in q and the endpoint density give zero conditional occupation. A countable union proves the full qualitative dt dx dv absolute-continuity assertion up to the comparison stop. No uniform bandwise density constant is needed for this qualitative step, and no endpoint density in physical time is claimed in the nontrivial-rotation case. The b=0 last-proposal argument is the usual additive kinetic one.

Consequently an a.e. source inequality for a bounded classical comparison test is legitimate from every starting point. The difference between the original kernel and k_delta is confined to |w|<delta, is uniformly bounded, and is even. The local second-difference estimate gives exactly C Lambda ||G_vv|| delta^(2-sigma), so it tends to zero for each fixed classical test. This requires no derivative of a0 or of the original coefficient.

Finally, substituting a kinetic translation, Galilean shift, anisotropic scaling or the comparison reflections into at+bx yields another nonzero affine spacetime phase. Its scale and offset can be absorbed in A. The normalization effect on a0's dyadic bands is exactly a change of the logarithmic offset, already covered uniformly. Increment and velocity rescaling change the microscopic cutoff as usual. This checks the stated class-closure interface; it does not extend the class to arbitrary dependence on two independent spacetime coordinates.

## Final scope of the review

Every mathematical component APO1–APO6 was reconstructed. No gap was found in the actual-law construction, uniform projected occupation, qualitative joint occupation absolute continuity, source comparison, or phase-family closure. The separate PDE Holder argument still has to use this custom cutoff family explicitly rather than silently cite a theorem about only constant-small-jump cutoffs. The unrestricted target remains outside the proved one-phase coefficient class.
