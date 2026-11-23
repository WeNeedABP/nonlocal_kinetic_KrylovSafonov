# Independent audit of CLC36 version 2

21 November 2026. Auditor: `/root/height_particles`.

Candidate read and reconstructed in full:
`../notes/current_log_scale_classifier_and_cohort_budget.md`,
Git blob `9a7f98efee6a63bcf729b46450ef0ff8543d3b41`.
The exact v1-to-v2 difference was checked: v2 explicitly keeps the
original latent past in the LAW while leaving it UNREVEALED to the
posterior. The formulas are unchanged. V1 is preserved at blob
`089baae92b14e39744fb827666b51ff8b59a35cd`.

**Verdict: NO_GAP_FOUND in the stated conditional same-cohort
logarithmic-scale classifier, Campbell, and unnormalized full marked-current
claims, including the balance-only diagnostic.** This does not prove a
global native carrier premise beyond the candidate's explicit C1 scope,
nor a normalized-current propagation theorem or the exact target.

The auditor authored the upstream BRR36 receiver theorem, whose separate
independent audit is already recorded. The new CLC classification,
Campbell integration, current estimate, rectangle calculation, and
diagnostic were independently reconstructed here rather than accepted
from their summary.

## 1. Native separation and the complete noise law

I reread EHT35 E15--21 at blob
`503304cdeba4d06b37e77bf1321ab7586672034a`, along with the already
recovered HSP35 v2 and its matching root audit. The passage from a
common center to two distinct centers in CLC C1 is valid in the declared
legal region. At each fixed curvature choose one bounded true contact
of each color; their distances from their respective centers tend to
zero as curvature increases. E18 gives

    L0+L1 >= -2c_bar-log[d_kin(z0,z1)+o_c(1)]

after the native exponent limit. Increasing curvature yields the
exponential separation with L_i bounded by C(1+h_i). The prescribed
one-sided finite-curvature traces handle exceptional times in the same
order. Contact legality and a COMMON native diagonal remain essential.

C1 is expressly a uniform premise on the entire carrier used later.
If only compact geometry is available, restricting a prior changes its
subsequent current and leaves an occupation-loss term. CLC correctly
does not discard a fixed nonzero loss when integrating all logarithmic
scales. An exhaustion with growing constants is not, by itself, a proof
of the whole-law uniform premise.

I read the complete standard reflected copy SFC at blob
`e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`. Its scaling is
velocity h^(1/sigma) and position h^(1+1/sigma). Taking the position
snowflake 1/(1+sigma) therefore makes both parts of the kinetic metric
scale as h^(1/sigma). Any fixed beta in (0,min(1,sigma)) supplies C3.
The full copy law is used, with its stable tails and hidden noise path;
there is no Gaussian-clock revelation or truncated copy.

## 2. The exact tail, rather than its weak-L1 replacement

For the two native level sets at height M, a nearest-set classifier
cannot fail on an H<=M sample unless the copy displacement reaches a
fixed fraction of c exp(-CM). The metric triangle inequality applies
to the position snowflake. Empty level sets are harmless: assign the
other class and charge the omitted class to {H>M}. Native lower
semicontinuity supplies measurable level sets and distance functions.

The Brier risk p0 p1/(p0+p1) is bounded by the optimal zero-one error,
so the classifier proves C4. Substituting M=a_* log(1/h) with a_* small
leaves a positive power of h. The exact integral is

    integral_0^h0 mu{H>a_*log(1/h)} dh/h
       =a_*^(-1) integral (H-a_*log(1/h0))_+ dmu.

It is bounded by the actual first moment. The polynomial noise tail is
integrable against dh/h. This reconstructs C5--6 and the discrete
scale version. No maximal-height first moment is used. The same
Tonelli argument works for a genuine measured family of priors.

The bounds concern each fixed actual family and its integrated first
moment. They do not assert uniform vanishing of height tails over a
changing family from a bounded first moment alone.

## 3. Actual source multiplicities and the posterior convention

I read CAR in full at blob
`9da361ce0edc205eed5a4e49bb0c1246426fb187` and its matching root audit
`dde3b3d768deea24911408a0e85430c89e5b313e`. CLC uses that conservative
Campbell construction: each actual selected birth is followed along its
unchanged original future, including later selected births. The source
count has bounded predictable intensity, finite expectation, and is
almost surely finite on the source window.

For the nth birth, localize its stopping time by the end of the birth
window on the no-birth event, restrict to the event that the birth
occurred, and apply the actual conditional optional height inequality
at age a. Summing first finitely many terms gives C9. Monotone passage
is legitimate because BRR pays the SUM of receiving heights, not
merely a normalized typical receiver. This retains every multiplicity
and gives

    integral_0^L E sum_(tau<=S) H_(tau+a) da
       <=L B_H+(A L^2/2)B_N.

Adding the integrated mass term from C6 proves the stated, slightly
looser C10. A finite parent entrance mean is unnecessary on these
paid selected components.

At fixed birth time s and age a the posterior observes only the specified
copy output and the declared birth-time/age parameters. The original
latent control history remains unobserved. V2 states this explicitly;
revealing the initial history could reveal the immutable tag and would
make the current a different one. The latent row may nevertheless depend
on that history. No later velocity product is asserted.

## 4. Both marked signs and all four edges

I read the complete CBR note at blob
`5dd3b3572b229db29b7b87e036d95964a0d24507` and matching root audit
`dfe0000fe98885c0797abdfbc2c80e3301c647e2`. The paired integrand C11
has exactly the inherited factors. With the residual row at least
lambda/2, completing its S_b square gives j_+<=C v_b^2 on large marks.
At |w|<=h^(1/sigma), the full-copy relative score and relative odds
bounds imply |S_b|<=C v_b |w|^2 h^(-2/sigma). Thus

    j_+<=C v_b^2 |w|^2 h^(-2/sigma)

there. Integrating the entire stable measure on the two regions gives
C h^(-1) v_b^2. Since v_b<=1/4, C12 follows. The positive part is
taken before integrating marks and outputs, as required.

The immutable-label SFC identity has sign
(partial_a-partial_h)D=-T. Its rectangle integral is exactly

    integral T
       =integral[D(0,h)-D(L,h)]dh
          +integral[D(a,h0)-D(a,epsilon)]da.

Every risk lies in [0,r_s/4], so the absolute edge total is at most
(L+h0)r_s/4. There is no omitted initial or coarse edge. At each fixed
positive epsilon all marked currents are integrable by the inherited
score estimates. On that rectangle,

    integral j_- = integral j_+ - integral j,
    integral |j| = 2 integral j_+ - integral j.

C13 pays the first term and C15 bounds the second term uniformly in
epsilon. Monotone passage epsilon down to zero proves C16 for the
absolute marked current. It is an integral with dh, not an additional
dh/h current integral, and contains no division by D.

## 5. The normalized diagnostic is exact and correctly limited

For C17 put r=a+h. The vector partial_a-partial_h keeps r fixed, so

    (partial_a-partial_h)log D
       =(p/r)log(h/r)-p a/(r h)=-T/D.

At a=0 the normalized current vanishes. At every fixed a>0 it behaves
as p/h near h=0. Thus finite initial normalized edge, the directed
balance, and the new unnormalized integrability do not propagate a
finite interior normalized current by scalar algebra alone.

The claimed integrability also checks directly. In a<=h use
D<=C h^eta. In a>=h use D<=C(h/r)^(p/2) and interchange the positive
integrals to obtain a finite integral of D/h. Moreover

    h T/D=p[(h/r)log(r/h)+a/r]<=p(1+1/e),

so the same estimate pays the integral of T without any extra argument.
If b(r) is nondecreasing, the displayed D is nondecreasing in h at
fixed a, as stated. The candidate does not identify this scalar example
with a kinetic native law or a target counterexample.

## 6. Supported conclusion

CLC36 v2 supplies a genuine logarithmic observation budget and finite
full unnormalized marked-current budget on the SAME paid receiver
cohorts, conditional on its native full-carrier geometry and actual
law/exit interfaces. Its own final gate is accurate: an argument using
this gain must control a genuinely D/h-sized unnormalized term, or
supply an additional estimate for the normalized current. The audit
finds no basis to remove that distinction.

