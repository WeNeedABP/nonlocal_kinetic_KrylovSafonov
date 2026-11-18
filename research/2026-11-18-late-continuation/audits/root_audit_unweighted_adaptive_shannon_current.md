# Independent audit of the unweighted adaptive Shannon reduction

Date: 2026-11-18 UTC. Auditor: /root.
Audited note: UAS31 version 2,
`../notes/native_unweighted_adaptive_shannon_common_logit.md`,
Git blob `08a1a8bfff8b737f793099c2e2a567273f37dae7`.
Version 1 is preserved at `a7862651a2ecf58f4b7192e8ab49f5b8bcdd8054`.

**Verdict: NO_GAP_FOUND in the stated conditional reduction and its
uniform full-mark covariance replacement. UAS11 is still unproved.**
The audit does not upgrade a common positive-noise test to a uniform
zero-noise test, and it does not claim the target theorem.

## 1. Law, current, and the genuine costs

I reconstructed UAS using the exact NUS31, AGE31 v2, RWT31 v3,
RSD31 v2 and FSO31 v3 statements listed in the note. The law is
the original CPB/NFC law with its one combined genuine SFC/M/box
stop. Its live row remains the original increment-even q.
There is no h weight, change of measure or conditioning of that row.

For z_delta(u)=delta+(1-2delta)u, the concave entropy Bregman
quantity is exactly KL(Ber(z_delta(u))||Ber(z_delta(u'))).
Using the original sender numerators N_i, not noisy sender
populations, gives

    sum_i N_i delta beta_i
      =N KL(Ber(z_delta(u))||Ber(z_delta(u')))
         +(N_1-uN) delta Psi_delta'(u).

Thus UAS3 has the stated physical production and covariance.
The independent copy has numerator a P_i, so its covariance is
zero and its production is at most one eighth of the physical
production. The true stop deletes mass at its literal receiver;
at atoms its entropy change is a finite secant.

The globally bounded positive scores are at most
log(1/epsilon)+kappa log(H_0/r). Integrating this weight in the
ACTUAL horizon first bounds its integral uniformly at every
physical removal time, including an atom. Pairing it with the
one positive removal measure proves UAS4. Far receivers require
no velocity moment for this bounded-score statement.

The explicit noise change has the adverse sign stated in UAS3.
Indeed partial_delta H(z_delta(u)) is nonnegative and at most
H'(delta), while delta decreases with physical time. Its total
loss is at most m_* H(epsilon) per horizon. This cost remains
in the contradiction argument; it has not been dropped.

## 2. Both faces and the limit order

At a fixed coarse age, positive stable kernels and two fixed
positive tag masses on a tight compact give a uniform overlap.
Noise increases binary entropy, so it does not spoil that bound.
Earlier actual removals are paid by the bounded coarse score.

The fine entropy comparison

    H(delta+(1-2delta)u)<=H(u)+H(delta)

follows by adding an independent Bernoulli(delta) bit and using
the elementary entropy chain rule. It applies to the original
subprobability populations after multiplying by their mass.
Together with NUS's full stable central-noise separation this
gives UAS6 for every K>0.

Fixing epsilon, then kappa, then the velocity and output cutoffs
before the native limits is consistent. In particular the
fine-face entropy H(delta(r_f)) vanishes even though epsilon
was fixed first. The source-compact constants multiply only
small-alpha terms.

## 3. The noise-uniform full-mark improvement

The identity

    Psi_delta'(u)
      =(1-2delta) log(P_delta,0/P_delta,1)

is exact. Each P_delta,j is a positive mixture of the SAME
compactly supported live source measures convolved with K_r.
Both original tag masses have a fixed lower bound; hence all
these mixtures have one too, including at delta=0.

The inherited global relative first and second derivatives of
K_r pass to each positive mixture. Consequently the Hessian
of its logarithm has the required scaled global bound. Applying
the second-order Taylor formula along D_r w gives the small-mark
bound C |w|^2 r^(-2/sigma) for the paired noisy logit, with no
inverse-delta factor.

For larger marks the each-population lower bound and kernel
upper bound imply logarithmic growth, uniformly in delta.
Backprojection at a real compact sender and the stable logarithmic
moment pay log(1+|y|) and log(1+|y+-D_r w|). Integrating the full
large-mark tail gives C L_M ell(r)/r. This proves UAS8.

Replacing only I by the raw spatial g changes the conditional
covariance by at most twice the upper row bound times the
backprojected original label error. Pairing w and -w precedes
absolute values. RSD then pays the time integral of that error,
while the genuine horizon integral of ell(r)/r is O(ell(r_f)^2).
This reconstructs UAS9 with constants independent of the noise.

The same argument applies to AGE's h-weighted populations under
their stated positive mass and compact-source hypotheses. It is
an optional strengthening of AGE12, not a change in AGE's source
ledger. It supplies no derivative of the measurable row and no
new receiving-state estimate for Tg.

## 4. Common material tests and the enlarged exponent range

The difference of the original-population noisy scores is
Psi_delta'(u). It can therefore be attached to BOTH original
tags in AGE's fixed-linear-combination RWT argument. At every
positive age floor, its derivative in u is bounded by
C epsilon^(-1) r^(-kappa); the explicit age derivative is C/r.

With h=1, RWT's receiving cross C_i and its positive h source
are identically absent. The compact population term has size

    C alpha r_f^(-(B_0+kappa-1)).

The true removal secants and the output-generator tail are
multiplied by r^(-kappa). Their horizon integrals are finite
precisely for kappa<1. The fixed-posterior, explicit age and
endpoint errors have the smaller alpha-logarithmic bounds
stated in the note. There is no square-root source term to
impose AGE's more conservative kappa<1/2 choice.

Thus version 2's range 0<kappa<1 is justified, and
sigma K B_0<1 remains a sufficient simple parameter condition
because B_0+kappa-1<B_0. The removal probability p_alpha
vanishes without an inverse fine-age factor.

The final absolute value encloses the signed complete integral.
This is not a total-variation estimate for Tg. The constants
are not uniform as epsilon tends to zero; the common unnoised
log-odds test remains outside the claimed scope.

## 5. Exact unresolved obligation

UAS3 with the actual coarse/fine faces, de-noising payment,
true removal payment and UAS9 would yield a contradiction if
the integrated spatial covariance plus the retained physical
production satisfied UAS11. Neither UAS10 nor this audit proves
that sign. The native curvature has paid the decoder error and
cannot be reinserted as a second positive source in this
unweighted current.

The substantive gain is a complete original-law adaptive entropy
reduction with common noisy-logit material tests, no carried
feature or padding, and a noise-uniform full-mark replacement.
The unrestricted classical-solution target remains open.

