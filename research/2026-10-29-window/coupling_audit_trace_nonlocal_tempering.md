# Independent audit of the bounded-potential nonlocal tempering lemma

Date: 2026-10-29. Reviewer: /root/coupling.
Candidate: `trace_nonlocal_tempering_bounded_potential.md`, frozen Git blob
`d1211bfccf13ce382aa6177521c0f0328aa5de91`.
Status: NO_GAP_FOUND in the scope below.

## Scope

This audit checks NTP1--NTP6 conditional on the displayed homogeneous
stationary input, including its global distributional equation. The
separate superposition claim in NTP7 is not an input proved by the
candidate, and is not certified by this audit. The coefficient is scalar,
the velocity dimension is one, and the assumptions are
1<sigma<2 and 2<gamma<1+sigma, with two-sided profile comparison and
the first two derivative bounds exactly as stated in NTP1.2.

## Checks

1. **Finite mass.** For V=|v|>=1, the three x-regions give respectively
   V^(1-gamma), V^(1-gamma) log V, and V^(1-gamma), all integrable
   because gamma>2. The compact singularity is integrable since
   gamma<1+sigma<2+sigma, and the bounded-v spatial tail is integrable.
   The local lower bound on the spatial marginal has exponent
   (1-gamma)/(1+sigma), so the stated L2 failure threshold is exact.

2. **Weight estimates.** For w=sqrt((1+v^2)/(1+x^2+v^2)), its ratio
   at two velocities is at most one toward the origin, and at most
   sqrt(1+y^2)/sqrt(1+v^2) away from the origin. This proves the global
   linear mark-growth bound, whose stable integral requires sigma>1.
   Direct differentiation also proves every estimate in NTP3.3--3.5,
   including the small-x factor x^2. The transport ratio is bounded
   by 1/2 independently of all phase variables.

3. **Inner-mark Taylor estimates.** Writing

       A(h)=[w(v+h)-w(v)]F(v+h),

   its second derivative consists of w''F, 2w'F', and
   [w(v+h)-w(v)]F''. The third term, not separately displayed in the
   candidate's prose, obeys the same bound as the first two: on an
   inner interval of radius ell/4 it is bounded by
   CwF/ell^2; on the small-x interval of radius r/4 by Cx^2F;
   and when V>2r on the radius V/4 interval by
   Cx^2F/(1+V^2)^2. The linear term cancels under symmetric truncation.
   Thus all three inner-mark estimates hold also when F'' has finitely
   many jumps and is interpreted almost everywhere.

4. **Outer marks.** For r>=1 and V<=2r the profile ratio is uniformly
   bounded, and the linear weight-growth bound is integrable because
   sigma>1. For V>2r, the imported central mass contributes

       Cr^(1-gamma)V^(gamma-1-sigma)<=Cr^(-sigma).

   This uses gamma<1+sigma, with the inequality in the correct
   direction. The remaining receiving region has bounded profile ratio
   and at most linear weight growth. For r<=1 the extra x^2 factor
   pays exactly the potentially divergent fibre mass, leaving at worst
   x^2r^(-sigma)=r^(2+sigma)<=1. These bounds are uniform in symmetric
   truncation, including truncation radii lying inside either split.

5. **Distributional product and mass.** The uniformly dominated
   commutator is an L1 function because w mu has finite mass. At each
   finite symmetric truncation the product identity is exact; testing
   against compact smooth functions passes it to the stable limit.
   Multiplication of the stationary distribution by smooth w is valid,
   so the resulting identity is L*q=Bq with bounded B. The Euclidean
   cutoffs in NTP6 have transport bounded on their escaping annulus
   and stable part uniformly O(R^(-sigma)). Their pairings tend to
   zero using only q in L1. Thus integral Bq=0 without any global
   velocity moment.

## Outcome and limits

The lemma supplies exactly a finite probability density q, a bounded
measurable B, the distributional identity L*q=Bq, and zero total source
mass. Therefore Cq+L*q is a finite positive measure whenever C>=||B||inf.
No extension to unbounded killing is needed for this weight and input
class. The near-two stationary profile NSA fits the hypotheses once
sigma>7/4 and is close enough to two for that construction.

This audit does not infer a finite actual kinetic law, smooth initial
density, immutable tag, or failure of the requested Holder estimate.
Those are separate statements with separate proof obligations.
