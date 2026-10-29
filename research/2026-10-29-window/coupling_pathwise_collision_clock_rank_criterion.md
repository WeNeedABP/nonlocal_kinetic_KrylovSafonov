# A pathwise collision clock is enough for the kinetic rank exclusion

Date: 2026-10-29. Author: `/root/coupling`.

**Status:** proved auxiliary criterion, independent review requested.
No finiteness theorem for the clock of a general first-receiver cohort
is asserted. The exact Holder target remains unresolved.

This weakens the density premise of RLD from finite mean square density
on an open rectangle to almost-sure finiteness of a pathwise density
clock. An alternative formulated with Gaussian collision clocks does
not assume absolute continuity beforehand. Both arguments use a fixed
terminal path weight solely for the CDF calculation. They retain the
original law for the actual-jump contradiction.

## PCC1. The actual-law hypotheses and a weighted rank lemma

Let X be real, continuous and adapted, let V be cadlag and adapted,
and let X'=V. On an open time interval I assume the actual velocity
jump compensator satisfies

    lambda |w|^(-1-sigma)<=K_t(w)<=Lambda |w|^(-1-sigma),
    0<sigma<2,       0<lambda<=Lambda.

Let I_tag be an initially measurable binary tag with positive
probabilities. Assume I_tag=chi(t,X_t) for dt times P-almost every
point, and assume both tagged spatial laws have full support at
almost every deterministic time. These are the actual-law premises
of RLD1. No Markov property or velocity moment is required here.

**Weighted rank lemma.** Let J be a nondegenerate compact time
interval inside I, and let U be a nonempty open spatial interval.
There cannot be a fixed random variable W with

    0<W<=1 almost surely,

whose weighted spatial occupation

    nu^W(dt,dx)=dt E[W delta_(X_t)(dx)]

has an L2 density locally on J times U. W may depend on the entire
future path; it is not used to change the physical dynamics.

Proof. The two weighted tagged occupations have L2 densities f_i
with disjoint spatial-time carriers. For the reference tag use the
fixed weights

    W_B=W 1_(I_tag=1) 1_(sup_J |V|<=B).

Their mass and current densities satisfy r_B<=f_1 and |j_B|<=B r_B.
For the observed tag localize also to bounded velocity and a compact
spatial staying event. Multiply the pathwise CDF derivative identity
by the fixed observed weight W. Exactly as in RCD3, the expected
total variation is bounded by

    integral f_0 [|j_B*phi_r-j_B|+C|r_B*phi_r-r_B|] dt dx,

which tends to zero by L2 duality. All cutoffs are fixed path weights,
so this uses an ordinary absolutely continuous path chain rule, not
a martingale assertion under a future-conditioned law. Exhausting B
gives constancy of the cross-CDF

    H^W_1(t,X_t),    H^W_1(t,x)=E[W 1_(I_tag=1)1_(X_t<=x)],

on every observed staying event, dt-almost surely. Since W is strictly
positive almost surely, this statement holds for the original law
on that event. The same positivity preserves full spatial support
of the weighted tag-1 law. Its CDF is nonatomic and strictly increasing
on U at almost every time.

The Borel inverse and dense-time reconstruction in RLD4 now construct
an F_t0-measurable cadlag path agreeing with V on a positive-probability
staying event. RLD2's original-law jump argument excludes that event:
the actual jumps cannot occur at the countable past-known jump times,
whereas the stable lower bound forces infinitely many actual jumps.
Nothing is asserted about the compensator under W P. This proves the
weighted lemma with the same local version and boundary buffers as RLD.

## PCC2. Finite pathwise self-density gives an L2 fixed subplan

Suppose the unweighted spatial occupation has a density rho on
J times U. Define the nonnegative Borel clock intensity

    g(t,x)=1_U(x)rho(t,x),

extended by zero outside U, and set J=[a,b]. Assume

    A_b=integral_a^b g(t,X_t)dt < infinity almost surely. (PCC2.1)

This is a pathwise assertion. Its mean may be infinite; indeed
E A_b=integral_(J times U) rho^2, whenever the latter is interpreted
as an extended nonnegative integral. Different Borel versions of rho
give the same clock almost surely because the occupation is absolutely
continuous on the stated rectangle.

Put A_t=integral_a^t g(s,X_s)ds and W=exp(-A_b). Then W is strictly
positive almost surely. On J times U let r_t be the density of
E[exp(-A_t)delta_(X_t)], and let f be the density of
E[W delta_(X_t)]. Since W<=exp(-A_t)<=1, pointwise almost everywhere

    0<=f<=r<=rho.

Consequently

    integral_(J times U) f^2
      <=integral_(J times U) rho r
       =E integral_a^b exp(-A_t)g(t,X_t)dt
       =E[1-exp(-A_b)] <=1.                         (PCC2.2)

The middle equality uses only Tonelli; the last equality is the
ordinary chain rule for the finite absolutely continuous path clock.
Thus the FIXED terminal weight produces an L2 spatial occupation,
although the unweighted occupation need not be L2 on any subrectangle.
PCC1 yields a contradiction.

The argument also works with any Borel intensity g satisfying
rho<=C g on J times U, provided its path integral over J is finite
almost surely. The right side of (PCC2.2) is then at most C. This
can be useful when an explicit density majorant is easier to estimate.

The conclusion is precise: under PCC1's tag hypotheses, no rectangle
can simultaneously have a spatial occupation density and satisfy the
almost-sure path-clock premise (PCC2.1). Merely proving finiteness on
some positive-probability event does not supply the strict positivity
of W needed above. No such replacement is silently made.

## PCC3. A Gaussian collision-clock criterion without a density premise

Write phi_epsilon for the one-dimensional Gaussian density with
standard deviation epsilon. Fix any deterministic sequence
epsilon_n decreasing to zero. Let

    p_n(t,x)=E phi_(epsilon_n)(x-X_t),
    A_n(omega)=integral_J p_n(t,X_t(omega))dt,
    A(omega)=sup_n A_n(omega).

For every fixed n, A_n is finite because J is bounded and the Gaussian
is bounded. Suppose

    A<infinity almost surely.                       (PCC3.1)

Choose the fixed weight W=(1+A)^(-1)>0 and let nu_t^W be the weighted
spatial marginal. Positivity and W<=1 give

    (nu_t^W*phi_(epsilon_n))(x)<=p_n(t,x).

The Gaussian convolution identity and Tonelli therefore show

    integral_J ||nu_t^W*phi_(epsilon_n/sqrt(2))||_2^2 dt
      =E[W integral_J
                  (nu_t^W*phi_(epsilon_n))(X_t)dt]
      <=E[W A_n] <=1.                              (PCC3.2)

The convolution in the first line is in the spatial variable only;
the clock retains physical time. By weak compactness in
L2(J times R), a subsequence of these blurred densities has a weak
L2 limit. Testing against compactly supported continuous functions
identifies its measure with dt nu_t^W(dx), since Gaussian approximate
identities converge for the fixed finite occupation measure. Thus
nu^W has an L2 density, with squared norm at most one. PCC1 again
gives a contradiction.

This criterion does not presume any density of the original occupation.
It requires uniform pathwise boundedness along one deterministic
vanishing sequence of spatial scales, and not merely finiteness at
each fixed scale. Neither a bound on each individual A_n nor a finite
liminf of A_n is substituted for (PCC3.1).

## PCC4. Exact application to a first fresh-velocity cohort

FSR provides first-selected original receivers with an initial source
of the form

    mu_s(dx,dI_tag) tensor r_ell(v)dv,

both normalized tag masses bounded below, unchanged original stable
characteristics, O(alpha) source-integrated color energy, and NBM's
C/log(1/epsilon) phase-observation trace with multiplicity one.

For an exact limiting cohort at a fixed good birth time s, provided
the immutable spatial tag and the original actual-jump characteristics
have been retained, PCC1--3 apply with time t=s+a and age intervals
strictly inside a>0. The usual actual-law support premise must be
retained as well. The fixed terminal weight is taken within that
cohort. Its future dependence is harmless for the CDF calculation
and never changes the law to which the jump noncoincidence argument
is applied.

Thus one sufficient new first-source estimate is either:

1. The cohort has a spatial density on some positive-age rectangle,
   and its own density has finite path integral there almost surely.
2. Its Gaussian collision clocks A_n on some positive-age interval
   satisfy the uniform pathwise bound (PCC3.1).

The source's product velocity factor, O(alpha) energy, and noisy-tag
trace do NOT yet prove either estimate. No assertion that the positive-
age descendant retains a velocity convolution factor is made. Passing
all cohort and label hypotheses through a chosen limiting construction
is a separate interface if it has not already been retained there.

## PCC5. Relation to the saved density countertests

The NSA/NTP/DMI and AGH examples rule out a universal unweighted L2
patch. They do not, by their no-L2 conclusions alone, refute PCC2.1:
a nonnegative random variable can be finite almost surely and have
infinite expectation. Nor do they establish its finiteness. The same
distinction applies to the pathwise bound (PCC3.1).

This is therefore a genuine weakening of the analytic premise in RLD,
not a new unconditional density theorem. The remaining calculation is
a first-product-source, actual-jump estimate for the pathwise collision
clock, using the solution-selected color-energy information if needed.
A counterexample to that clock estimate would obstruct this route,
without refuting the kinetic Holder target.

## Frozen inputs read

- `../2026-10-28-continuation/rank_cross_tag_density_criterion.md`,
  RCD2--3, Git blob `90033a4b303c54c1bbe57402d87ad03a014d4812`.
- `../2026-10-28-continuation/rank_local_density_exclusion.md`,
  RLD1--4, including its original-law no-coincidence argument and
  checked Borel inverse theorem, Git blob
  `b73a9df44e28a7ab6fe24439c0e070482d0aeb7b`.
- `binary_first_source_sharp_age_rate.md`, FSR1--5, Git blob
  `6fb7eaad472123708ea8e09d8c73de2dd1147381`.
- `binary_original_law_spatial_tag_upgrade.md`, OLU1--6, Git blob
  `dff516979027fa63cb85d0d789f7e5fd17514f06`.
- `trace_anchor_gliding_hump_density_countertest.md`, AGH1--6,
  for the exact scope of the unweighted no-L2 countertest, Git blob
  `5403dc81f2b143a88c47fa1137055f08958449ea`.

The criterion above is proved from these explicitly stated interfaces;
the first-source clock premise remains open.
