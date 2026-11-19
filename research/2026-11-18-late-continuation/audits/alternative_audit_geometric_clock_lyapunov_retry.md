# Independent audit of the geometric-clock survivor theorem

**CANDIDATE_VERSION:** GLR31 v1,
`research/2026-11-18-late-continuation/notes/communication_geometric_clock_lyapunov_retry.md`,
Git blob `8de2b9001d96e8e82d6328403cdba1079d772ecd`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Written reconstruction by the separate
`/root/alternative` worker on 18 November 2026. The reviewer read the complete
frozen GLR31 proof and the full DRS30 source, including its actual first-point
compensation argument. No numerical experiment, proof assistant, or external
expert review was performed.

**SCOPE_CHECKED_AND_NOT_CHECKED:** The scalar auxiliary theorem (1)--(19),
including the genuine stopping-time implementation, balanced survivor masses,
full true receiving marks, conditional moment estimate and physical-clock
normalization, was checked. The bounded-field conditional implication (20)
was also checked. No common-clock phase overlap, target resolution, Markov
uniqueness, or new bounded-domain exit theorem was checked or inferred.

**VERDICT: NO_GAP_FOUND.**

## Most fragile step reconstructed

Let the two true surviving masses at a common deterministic stage start
be `delta`, and let `S` be the sum of their unnormalized nonnegative phase
moments. The mass outside `Psi<=R` in either margin is at most `S/R`.
Therefore one can select the same compact mass
`u=(delta-S/R)_+` from each margin, using own-history coins. All omitted
paths remain unmatched; this is not a renormalization of the survivor laws.

DRS30's first-point calculation gives common full-label record mass at least
`p_R u`. Accepting exactly `p u`, with `0<p<=p_R`, is implemented by the
Radon--Nikodym density of a common projected submeasure at each actual
first receipt. The acceptance probability is a deterministic measurable
function of the observed own record; dependence on the two law distributions
does not introduce knowledge of the other realized future. Hence the
surviving masses stay equal and

\[
 \delta'\le(1-p)\delta+(p/R)S.
\]

For the moment estimate, extend all stage-start survivor paths under their
original laws to the common boundary `2t`, including paths that would
already have accepted. The conditional estimate (8), integrated against
the stage-start survivor event, gives `aS+2C_0 delta`. Removing the accepted
paths can only decrease the nonnegative endpoint moment. Thus

\[
 S'\le aS+2C_0\delta.
\]

No future-conditioned receiving law or uniform moment of a normalized tiny
survivor population is used. With the source's choices
`C_1>=max(2C_0,1)`, `R>=4C_1/(1-a)`, `eta=p/(2C_1)` and
`p<=1-a`, the coefficients obey

\[
 1-p+2\eta C_0\le1-p/2,
 \qquad p/R+\eta a\le\eta(1+a)/2\le\eta(1-p/2).
\]

This proves the claimed contraction of `delta+eta S`. The choice of `R`
precedes `p_R`, so the parameter selection is not circular.

## Other source and hypothesis checks

1. **Conditional noise moment.** Integrating the true maximal tail
   `min(1,C h a^{-sigma})` gives `E sup|N|^r<=C_r h^(r/sigma)`
   precisely for `0<r<sigma`. Choosing also `r<1` justifies the
   subadditive power inequality used in the two exact normalized-coordinate
   identities. The drift coefficient for the velocity part is
   `2^(-r/sigma)<1`; a sufficiently large fixed coefficient on `|W|^r`
   absorbs the velocity-to-position term. No first velocity moment is
   assumed.

2. **Physical kinetic scaling.** At stage `[t,2t]`, compact normalized
   inputs have position scale `t^(1+1/sigma)` and velocity scale
   `t^(1/sigma)`. DRS30 can therefore use receiving velocity
   `C_R t^(1/sigma)` and obtains mass
   `a_sigma lambda u t (C_R t^(1/sigma))^(-sigma)=p_R u`.
   The small-stage loss disappears because the entering phase cloud is
   itself at that stage's intrinsic scale. The constant depends on the
   fixed structural tuple and `R`, as declared.

3. **Exact original labels.** In the common chart
   `tilde X_s=X_s-x_*-s v_*`, write `c_rel=c_physical-v_*` and the
   stage-local intercept as `b_local=tilde X_s-(s-t)c_rel`.
   Then
   `X_s-s c_physical=x_*+b_local-t c_rel`.
   Equality of local intercept and relative receiver is therefore exactly
   equality of the physical full characteristic label. This spells out
   the chart convention in section 3; no mathematical repair is required.

4. **Quiet event.** The DRS30 lower bound first applies positive
   first-point compensation under the actual law, then restricts the
   resulting nonnegative sender integrand to the full quiet event.
   A selected receiving jump would leave that event, so it implies the
   preceding alive/quiet gate. It is never asserted that the retained
   received path itself obeys the full quiet event. This distinction is
   preserved by GLR31.

5. **Stops and reused records.** Stage-start survival is measurable in
   each own filtration. An unaccepted path continues to the next common
   deterministic boundary. A path accepted at its own real receipt never
   enters another stage. The first accepted receipt, or final fallback,
   is therefore an honest randomized stopping time. Equal-mass stage
   joinings add without reusing any marginal record. Accepted unequal-time
   pairs are not synchronously restarted.

6. **Initialization and rate.** At `t_0=epsilon^sigma`, the initial
   position error `epsilon^(1+sigma)` and the integrated initial velocity
   error `epsilon t_0` are both at most the normalized position scale.
   The conditional moment estimate pays the added true noise. Hence
   `S_0<=C_2`. For `N=floor(log_2(ell/t_0))`, one has
   `t_N<=ell` and `theta^N<=theta^(-1)(t_0/ell)^(-log_2 theta)`.
   The total accepted mass and the weighted unmatched estimate follow.

7. **Conditional modulus transfer.** Optional sampling decomposes the
   difference of initial field expectations into the accepted pairs and
   two unmatched remainders. The first part costs at most the independently
   assumed material-time modulus; the remainders cost at most
   `2 ||F||_infinity delta_N`. Optimizing a separately supplied power
   modulus gives exactly the exponent stated in (20).

## Issues and precise limitation

No material issue was found in the stated theorem. The near-input condition
is essential: unit-separated sharp anchors do not acquire an arbitrarily
long logarithmic schedule inside a fixed small absolute lag. Also,
advancing one member of an asynchronous exact-label pair generates fresh
noise at the natural lag scale; the theorem does not make that noise
arbitrarily small relative to a finer proposed lag. The source explicitly
retains both limitations.

The next target-relevant obligation is to supply close actual populations
with adequate mass and a paid native deficit, or a valid additional clock
refinement. Neither obligation is discharged by this audit.

**Inherited source checked:** DRS30 v1,
`research/2026-11-18-afternoon-continuation/notes/communication_survivor_potentials_and_scalar_retry_rate.md`,
Git blob `eeb1c8c3e478c25bdba8483f2faed0f543e1c34a`. Its scalar retry proof
in sections 2--3 was reconstructed; its unrelated BCP30 potential theorem
is not needed for GLR31.
