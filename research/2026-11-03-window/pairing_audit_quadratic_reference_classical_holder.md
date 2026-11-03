# Independent audit of the quadratic-reference classical Holder theorem

Date: 3 November 2026. Auditor: /root/intrinsic_pairing.
Candidate: root_quadratic_reference_classical_holder.md,
blob a86f8a70fe0223cbfd48a9afce1f98c7caff8ee5.
Verdict: **NO_GAP_FOUND** in its exact additional-budget scope.

This is a complete written reconstruction of QHT1--8, with special
attention to the exact target's classical equation, local source,
essential norms and time exponent. It is not formal verification
or a proof of the unrestricted target.

Read completely for this audit: QHT; the authoritative target in
launch_message.txt; additive_reference_holder.md at
110105d0ffbbf3fdd4413367b80cbfa56182cef0; and
time_dependent_reference_holder.md at
637abb483ddb16c1a524b6b7055de737e41ed35e.
QAC at 2a98c340aaf79e3daba612cc45794f5bede2e937 had already been
read and independently audited, and its density calculation was
reconstructed again here in QHT's reversed direction.

## QHA1. Exact extra hypothesis and representative repair

The proof retains the target's full increment-even stable row,
bounded classical solution, bounded source and interior domains.
Its additional hypothesis is a pointwise-essential base bound B
on the Levy-measure L2 distance to ONE additive time/mark
coefficient. This is stronger than the original target and is
explicitly retained in the conclusion.

Borel representation, clipping and increment symmetrization preserve
the collision integral almost everywhere by Fubini and the
classical second-difference integrability. The exceptional set
where the squared row distance exceeds B is a Borel null base set.
Replacing its row by the reference gives a globally bounded
quadratic clock, while preserving the PDE almost everywhere.
The proof does not assume that a generic rough process avoids
that null set; its later path equivalence supplies occupation AC.

## QHA2. Exact full-row realization and entropy

Under the additive backward law R, the predictable ratio k/a is
bounded above and away from zero. Its compensated L2 clock is
at most Bh/lambda. The exponential-power formula has a
deterministically bounded finite-variation term; the remaining
positive local exponential is a supermartingale. Stopping and
the uniform p-moment bound for any p>1 give a true likelihood
martingale.

The logarithmic martingale has a finite L2 clock, and its
logarithmic drift is absolutely integrable. Thus the likelihood
is positive and finite. The change of measure is equivalent on
the whole finite path interval and produces exactly the desired
full original row.

The canonical small-mark drift correction is absolutely finite
by the displayed weighted Cauchy--Schwarz estimate and then
vanishes by evenness. The spatial relation X'=-V and the absence
of a continuous velocity martingale are unchanged.

Writing the same log density under P gives
\[
 H(P\mid R)
 =E_P\int[k\log(k/a)-k+a]\,d\nu\,dr\le CBh.
\]
The log martingale has zero expectation under P because its
predictable L2 clock is still deterministically bounded.
Pinsker therefore gives the claimed bounded-observable error
C||F||_infinity sqrt(Bh), with no regularity condition on F.

The additive full-phase Fourier bound gives a density at every
positive elapsed time. Absolute continuity of P relative to R
then gives actual endpoint and occupation absolute continuity.
Stopping only restricts that occupation. This pays null source,
coefficient and essential-norm exceptional sets from EVERY
deterministic starting phase, even if that starting phase is
itself exceptional.

## QHA3. Additive gradient bounds under arbitrary measurable time dependence

The normalized endpoint exponent has the uniform lower bound
c|(xi,eta)|^sigma. Removing driving marks larger than one changes
the exponent by a bounded amount. The remaining bounded-mark
characteristic function therefore decays exponentially in a
positive power of frequency.

Every derivative of order at least two of its exponent is bounded
by a finite bounded-mark moment. Its first derivative has a
polynomial bound by sine cancellation and the finite second
moment. Differentiating the characteristic function gives all
the uniform rapid-decay bounds needed for Fourier integration
by parts. The small-mark density is Schwartz with uniformly
integrable first derivatives. Convolution with the large-mark
probability law preserves those unweighted derivative bounds.

No large-mark first moment or coefficient regularity has entered.
Kinetic rescaling gives precisely
|delta x| h^(-1-1/sigma)+|delta v| h^(-1/sigma),
including the induced position change h delta v.

## QHA4. The classical local source and true exit interface

The smooth cutoff product uses only phase values strictly inside
the target Q. Interior classical continuity bounds these values
by the ESSENTIAL norm M. Exterior velocity clipping changes the
equation only on an a.e. base set, which is paid by QHA2.

At a comparison base in the three-quarter balls, the phase
cutoffs and their derivatives are identically those of one.
The collision cutoff discrepancy requires a velocity mark of
size at least 1/8, hence costs C Lambda M independently of any
classical derivative. The source contributes its actual essential
bound H. Thus QHT10 holds on almost every comparison base with
H0=H+CM.

Starting in the five-eighths balls, bounded speed prevents a
spatial exit before a velocity exit on the fixed small horizon.
The stable upper-row maximal estimate pays the exit probability
by Ch. The stopped classical jump formula uses the TRUE exit
time and overshooting velocity. Replacing the stopped payoff
by the bounded continued cutoff payoff costs at most 2M times
that actual exit probability. The terminal comparison with R
then gives QHT12.

All classical derivative bounds are used only to justify the
individual localized jump formula on a compact time region;
none occurs in H0 or the final inequality. No time beyond the
open endpoint t=1 is used.

## QHA5. Exponents and the time comparison

For velocity differences, balance
r h^(-1/sigma) with h^(1/2), giving
\[
 h=r^{2\sigma/(\sigma+2)},\qquad
 \beta_v=\sigma/(\sigma+2).
\]
For position differences, balance
r h^(-1-1/sigma) with h^(1/2), giving
\[
 h=r^{2\sigma/(3\sigma+2)},\qquad
 \beta_x=\sigma/(3\sigma+2).
\]
The choices need not depend on B; the factor 1+sqrt(B) remains
in the estimate. Larger separations are handled by 2M.

The time comparison must retain the two different phase powers.
The additive velocity increment contributes h^(beta_v/sigma).
Position contributes both the bounded initial ballistic term
h^beta_x and the integrated-noise term
h^((1+1/sigma)beta_x). All fractional moments used are strictly
below sigma and one. The reference exit event is paid before
using the interior phase estimate.

Finally
\[
 \beta_x<\beta_v/\sigma=1/(\sigma+2),\qquad
 \beta_x<1/2
\]
for every 0<sigma<2; the first inequality is equivalent to
(sigma-2)(sigma+1)<0. Thus the Euclidean time power is beta_x
as claimed, rather than a weaker power caused by prematurely
replacing beta_v by beta_x.

The resulting C^alpha norm includes the bounded supremum term.
Its constant is C(d,sigma,lambda,Lambda)(1+sqrt(B)) and
alpha=sigma/(3sigma+2). Neither exponent nor constant is
claimed optimal.

## QHA6. Proper-class gain and exact limitation

A microscopic perturbation O(|w|^gamma) with gamma>sigma/2
has finite squared Levy action. Its L1 Levy action may still
diverge when gamma<=sigma. At the squared critical exponent,
a logarithmic denominator with power greater than one half
is integrable exactly as stated. These examples establish
a genuine extension beyond finite total-rate perturbations.

The budget B remains an extra coefficient hypothesis.
PIR/PFR/PPL explain why it cannot simply be inferred from
the original profile energy, but do not negate QHT. The
unrestricted repository target is not resolved by this
audited proper-class theorem.
