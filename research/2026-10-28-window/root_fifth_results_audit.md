# Fifth root reconstruction: radial-variance regularity and the exact unrestricted boundary

Date: 2026-10-28. Reviewer/author: `/root`.
Status: active-window mathematical milestone. The exact target remains
unresolved. All positive results below retain their additional hypotheses.

## R5A1. Strongest new coefficient theorem

Read and reconstructed in full RWV,
`entropy_approximation_radial_window_variance_holder.md`, frozen
dcb5eaffe46c3680088b57c524be6320218c0a7b. For a row k(z,w), write
w=exp(q)theta and let A_(z,a,L)(theta) be its mean in q over [a,a+L].
The theorem proves existence of L_*,gamma_*,C_*, depending only on
d,sigma,lambda,Lambda and a prescribed finite B, such that

    sup_z sup_a int_S int_a^(a+L_*)
       |k(z,exp(q)theta)-A_(z,a,L_*)(theta)|^2 dq dtheta<=B

implies the EXACT original classical Euclidean interior Holder estimate.
Angular dependence and all base dependence remain arbitrary. The mean
may change with base, direction and window. The total radial variance
over all logarithmic radii may be infinite. This is a proper-class
theorem: original ellipticity alone allows the displayed variance to
grow linearly with window length and supplies no required B.

The preceding scalar and common-envelope theorems remain valid, with
their own hypotheses: RWL, OWV, SLW, SAH and time-dependent TSL. They
are not all interchangeable: for example SLW permits a general fixed
increment baseline, whereas RWV measures variation around a radial mean.
The inherited radius-independent angular class is correctly credited as
an old result, not rediscovered here.

## R5A2. Original classical equations retain their actual controls

Read the COMPLETE OCM proof,
`original_classical_row_budget_martingale_realization.md`,
068d2fd8522ac6671baa878b2fabea2983697aa6, and the COMPLETE angular delta AOC,
`original_classical_angular_row_budget_realization.md`,
a3f4a9886ab4fb8fa37928281a8c32f70c542f99. Also read RWL in full, including
its fixed-alpha inner sequence and separate outer alpha-to-zero limit.

The root reconstruction verifies the following points rather than merely
accepting a generic constrained-realization assertion:

- Original normalized classical functions are cut off only on growing
  phase boxes. Intermediate receiving tails cost R^(alpha-sigma), and
  the amplified original exterior tail has its separate STF vanishing bound.
- The small-jump coefficient is the FIXED constant lambda, so finite
  proposals above delta give literal actual laws. Their final independent
  additive interval gives a phase density at every positive deterministic
  time; Fubini pays every joint PDE null set. No uniform density estimate
  is needed here.
- Each individual original smooth test determines how small its delta
  must be. The cutoff need not obey the prelimit variance constraint.
  Every FIXED compact increment annulus is eventually above delta and
  inside the expanding logarithmic window, which is exactly the required
  constraint preservation.
- Scalar/kernel or angular/kernel pairs are retained as compact relaxed
  controls. The angular lift to a finite annulus is weak-star continuous
  by polar Fubini. Squared L2 differences are jointly lower semicontinuous
  and convex. Annulus exhaustion and predictable barycenter Jensen give
  a GLOBAL row budget in the actual limiting law.
- Actual exit overshoots are retained. The spare beta moment and
  4alpha<beta give square uniform integrability. The stopped original
  tests converge to the EXACT sharp profile martingale. Its full bracket,
  including any continuous part of that composite martingale, pays the
  clipped source and energy; no sharp mollifier modulus is assumed.
- Alpha stays fixed until this construction is complete. Only then does
  LSP take alpha to zero, retaining the original paired controls through
  its additional limit. Removing J changes the generator to k-J/nu,
  while the original residual-budget pair is retained.

Separate full audits: OCM by `label_rigidity_original_classical_row_budget_audit.md`
f6619fd7aa30924ed52757b8749f159e0b62cfff; AOC by
`label_rigidity_angular_classical_realization_audit.md`
3723228d085f4aafd5d2d8789e20a7491fcbcc59 and
`counterexample_probe_angular_control_compactness_audit.md`
8a0bd5a8db7ac122ade20ffafe747bbe3f736789. Full RWL/RWV composition audits
are indexed separately. No new gap was found in these exact interfaces.

## R5A3. Actual angular entropy plus a radial remainder

Read ARE in full, frozen80f27c89b8ba4381093aac254b18ec0273b12e6d, and
independently reconstructed its posterior splitting before the author
wrote it. Also recovered and read inherited AE4--AE5 in
`../../angular_entropy.md`, afbb41377b07fb255b50a9f6ea2f25b41e82cfcc.

All payments use ONE angular triangular smoother and the SAME actual
prior. The full positive coefficient supplies the entropy pair inequality.
Its posterior displacement splits into an angular-reference displacement
and the true remainder displacement; a deterministic increment correction
has ZERO displacement. The inherited integrated directional posterior
variance pays the angular term. The residual bound is

    D_w(h)<=C min(1,|w|^2 h^(-2/sigma)) E|r(w)|^2.

Integrating h in (0,1) gives C min(1,|w|^sigma), exactly the square-Dini
weight. A global logarithmic row budget B therefore pays the actual
entropy on every normalized conditional restart. Averaging predictable
history coefficients under the current phase law preserves the angular
reference and reduces the remainder norm by conditional Jensen; it does
not assert replacement of the path compensator by a state-only kernel.

The deterministic restart event is fixed in F_s. Its small probability
does not enlarge a PATHWISE budget or the normalized compact initial
moment. A tagged kinetic Lebesgue density cylinder, tagged full support,
stable confinement and this entropy modulus give the RCE/ARE contradiction.
The removed LSP channel -J/nu is a bounded deterministic correction,
so it contributes neither posterior variation nor logarithmic remainder.
ARE's independent full audit is019062950067555a00ae8b3946d7a0da48677c97.

Primary-source check repeated during this window: Hou--Zhang,
*Heat kernel estimates for nonlocal kinetic operators*,
https://arxiv.org/html/2410.18614v2, Theorem1.1 and Remark1.3. The displayed
global logarithmic gradient estimate gives the required vertical score
for the extracted CONSTANT kinetic component; convolution preserves it.
This is not a rough state-dependent heat-kernel claim. AE's separate
cross-scale overlap/telescoping calculation was also reconstructed.

## R5A4. Independent PDE routes and time-dependent endpoints

Read TPC and TET completely. Their phase-only envelopes retain each
measurable time section. For ORIGINAL classical inputs, the active-shift
identity gives the one-sided inequality directly. Uniform phase Hessian
measure bounds pay operator L1; no uniform temporal derivative is assumed.
Phase Jensen smoothing has its explicit scalar positive-part defect.
Weak-star time/increment endpoints pass only in distributions, not by
an unjustified pointwise measurable-time viscosity contact.

At fixed phase smoothing, temporal endpoint commutators are continuous
and small in L1 time. Their integrated smooth majorants correct the
barriers by a vanishing amplitude. Time-averaged endpoint triples retain
the global square budget by Jensen. The deterministic nonautonomous
Levy convolution evolution supplies classical comparison inside those
averaged intervals. This establishes the separately audited TSL theorem.

The independently audited UAT/ASV route also supplies a fixed-alpha PDE
proof for scalar global-row control classes. Its finite cutoff can leave
the original global class while retaining a uniform rank-two Hilbert
plus square-remainder entropy representation. Only compact interior
positive stopping payoffs pass through its envelope limit; arbitrary
Borel exterior payoffs are discarded. The root has read the ASV change
and relies on the separately recorded complete UAT audit for that route;
this is distinct from the root's full OCM/AOC reconstruction above.

## R5A5. The unrestricted obligations are still real

RWL/RWV assert classical regularity, not full phase density for EVERY
actual law in the original finite-window classes. Their uniform global
entropy premise appears only in the special failure-limit class. The
actual endpoint segregation constructions are therefore not contradictory.

Buffered focusing can realize finitely many prescribed singular spatial
endpoints, or a chronologically increasing sequence to one accumulation,
while all non-focus spatial laws remain equivalent to Lebesgue. A dense
refinement still lacks uniform carrier-tightness, a common identified
limiting generator and a positive-time spatial classifier. None is a
classical target counterexample.

The CDF route now has exact density and intrinsic rank-trace criteria,
and actual pair/rank fractional estimates at every order. Fractional or
singular-BV rank regularity does not give the needed Lusin-N trace.
The original changing-reset-law trace and fixed-horizon mixed current
remain unpaid. A new full-class semiconcave-cutoff probe has a valid
one-sided sign, but its certified entropy/hitting constants degenerate
as the envelope is removed. That is an open quantitative obligation,
not a proof of failure and not a completed unrestricted estimate.
