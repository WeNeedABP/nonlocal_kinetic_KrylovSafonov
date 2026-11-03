# Independent audit of the broad velocity-channel transfer

Date: 2026-11-02. Auditor: `/root/copy_current`.
Candidate: `entropy_broad_velocity_channel_transfer.md`, final blob
`f9866cb6fa3267a1dc5cacfbf70ccd098d9c7f33`.
Verdict: **NO_GAP_FOUND** for the stated auxiliary bounds and their
matched-cutoff application. This is not a resolution of the target or
an audit of a claim of favorable total information production.

The reconstruction covered BVC1--17 as follows.

1. The stable semigroup derivative argument gives the third relative
   derivative from the first two, and hence the log-density derivatives
   needed for the likelihood ratio. With |V|<=R and delta=R c^(-1/sigma)
   small, the ratio and its first two z derivatives have exactly BVC2's
   bounds. Differentiating conditional expectations in y uses only the
   relative stable derivatives; it requires no density of the hidden law.
   Quotient differentiation therefore proves all mixed derivatives in
   BVC4. The binary covariance identity gives the stronger amplitude
   delta theta(1-theta), and receiving-cutoff orthogonality proves BVC6.

2. The diagonal increment of the posterior error is bounded by
   C delta min(1,(h a^(-1/sigma)+c^(-1/sigma))|w|). The exact radial
   stable integral of its square is finite for every sigma<2 and yields
   BVC7. Expanding the projected part and integrating out z proves
   BVC8 with the same receiving cutoff chi(y+h w); the two coordinate
   versions in BVC9 have the stated different receiving cutoffs.

3. The difference of the full and projected information perspectives is
   exactly 2(I-theta)E-E^2. Its amplitude is O(delta), and its second
   directional derivative has the claimed scale. Evenness of EACH
   hidden row legitimizes its centered second-difference generator;
   splitting small and large marks gives BVC11 without deleting any
   exit-sized marks. Product differentiation with chi_Q gives BVC12,
   including the h^sigma Q^(-sigma) correction. No full-kernel relative
   score or unavailable phase regularity enters this argument.

4. For an actual alive subpopulation, localized Bayes risk is bounded
   by the original localized risk by using the original posterior as a
   trial estimator. This pays the HCT input at each frozen (t,h,a).
   The genuine removed-receiver RISK perspective is
   chi(Y)(I-theta(Y))^2, so its contribution has the favorable negative
   sign. At atoms the same conclusion follows by integrating this
   nonnegative derivative over the full removal segment. It remains
   favorable after the wide-wedge amplitude average. Thus ASR's positive
   upper-band budget and amplitude restart apply to the alive law.

5. With a=B h^sigma and c=c_*h^(-m sigma), the energy error is
   O_R(h^(2m)), the entire-response error is O_R(h^m), and both are
   integrable against dh/h. The projected response has coefficient
   h^sigma/a=1/B. HCT's beta>1/2 and ASR's S^eta debit, with
   1-beta<eta<beta, pay its critical square-root pairing by Cauchy--Schwarz.
   This reconstructs BVC14--15 with uniform vanishing H tails in the
   sharp window. The amplitude-variation errors in BVC16 are O_R(h^(2m)/h)
   and are paid as stated. These are matched-cutoff conclusions.

6. The exact global information identity has the signs in BVC17:
   D0 E=T_K+a'D_y+c'D_z. The final candidate explicitly retains the
   actual signed information exit term. Its removed-atom derivative is
   -chi(2I Theta-Theta^2), which has no fixed sign; it must not be
   confused with the favorable risk sink used in item 4. The global
   identity alone does not transfer the localized ASR payment into a
   global bound for a'D_y. Those two clarifications were requested in
   this audit and are present in the frozen candidate.

The positive spatial-noise-removal term is real. Its finite or locally
vanishing-tail integral does not imply zero production or a contracting
global directed balance. The use of a deliberately broad independent
velocity channel is essential; no comparison with SSD's original fixed
shear-mixture kernel is certified here.
