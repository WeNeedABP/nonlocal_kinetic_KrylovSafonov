# Independent audit of OES31: the only-box entropy diagonal

Date: 2026-11-18 UTC. Auditor: `/root/native_current`.
Source: `../notes/alternative_original_law_entropy_without_added_stops.md`,
OES31 version 2, exact Git blob
`7a0e0fe823b11deef7f60e57adfbed7641a76e51`.

Verdict: **NO_GAP_FOUND at the stated complete conditional reduction
scope.** Neither OES17 nor OES18 is proved. The target regularity
problem remains unresolved.

I read the complete frozen note, reconstructed its tails, parameter
order and full-mark current, and checked its uses of NUS, UAS v2 and
the complete RWT v3 proof. In particular the outer SOURCE tail and
the analytical far-source fine flag are retained below.

## 1. Original law and weighted error control

The original bounded, increment-even row gives a uniform maximal
phase moment of every order beta below sigma on a fixed strip. The
usual large/small mark split includes the literal stopped velocity
overshoot; the position moment follows from the path integral of V.
This is an original-law estimate, so both the tight tagged core and
the small original-box exit probability hold without an added stop.

On each fixed phase ball, RSD pays the raw-decoder error by native
curvature and original clipped fidelity. Outside the ball, the error
is at most one. The estimate

    1_(|z|>M) log(2+|z|)
        <=C_beta M^(-beta/2)(1+|z|)^beta

therefore supplies both bounds in OES2. No derivative of a cutoff is
taken, and no population is replaced. Selecting a good base from the
integrated logarithmic error is legitimate in the fixed early
interval; the coarse tight-core bounds are uniform there.

## 2. Global observer bounds and the extra outer-source term

A fixed positive mass of EACH tag in a fixed core suffices for its
global polynomial kernel lower bound. Compact support of the whole
prior is not needed. The upper bound is the kernel supremum times
the total mass. Positive mixtures inherit the same estimates and
the same relative first and second derivatives. This reconstructs
OES3, including the uniformity in the noise parameter.

For OES5 split the source at `|z|=R/C_H`. The inner sources remain
a fixed fraction of R away from the output-tail region. RWT9's
paired generator proof is uniform with that margin and contributes
`C R^(-sigma)`. On the outer sources the full generator L1 norm is
`C/r`, while their actual probability is `C R^(-beta)`. Thus the
second term `C R^(-beta)/r` is necessary and is correctly retained.
Using just the compact-prior outer estimate here would be invalid;
OES does not do so.

For the full-mark logit estimate, relative second derivatives pay
the small paired increments. On the remaining marks, OES3 and the
true stable logarithmic moment give the cost
`C[ell(r)+log(2+|z|)]/r` for each original sender. The covariance
error is bounded pointwise by twice the upper row bound times the
observed absolute decoder-error population. Fubini therefore yields
OES7 with the original logarithmically weighted error, not a compact
surrogate prior. The same proof applies to noisy component mixtures
uniformly in their noise level.

## 3. Actual common noisy-score test

Since g is independent of velocity, `e_i=g-i` has no physical jump.
Its product identity with a backprojected score has exactly the two
terms in OES8. The moving posterior remains the immutable-bit one.

On the fixed output ball, the ratio of error population to total
population is bounded by
`C(1+R)^p r^(-A-Q)e(t)`. Combining the complete population L1
variation `C/r`, the noisy-score Lipschitz bound `C_epsilon r^(-kappa)`
and the real horizon integral produces
`C(1+R)^p r_f^(-(B_0+kappa-1)) integral e`.

On the output tail, the error ratio is at most one. Applying OES5
and integrating the actual horizon gives respectively

    C R^(-sigma),
    C R^(-beta) r_f^(-kappa).

These are the two terms displayed in OES9. The restriction
`0<kappa<1` pays the first horizon integral and all actual removal
quotient secants; the second term is explicitly paid on the diagonal.
There is no h cross or positive h source. The fixed-score kernel and
age terms and both genuine time faces are bounded using the original
logarithmic error. Thus no missing source multiplier is concealed in
OES9.

For matching unnoised scores the NUT quotient cancellation removes
the inverse-noise factor; integrating the extra outer-source term
then gives `R^(-beta)ell(r_f)`. Its unbounded values are paid by the
same logarithmic error. The note correctly does not promote this
matching statement to a common unnoised cross-tag logit test.

## 4. Literal original-box entropy receipts

The derivative at a true receiver has only logarithmic phase growth
by the each-tag core lower bound. The full finite removal secant is
bounded using the derivative at the smaller post-removal population;
for sufficiently large j that population still has the fixed tagged
core. No sender value replaces the literal overshoot.

The maximal beta moment implies uniform integrability of the
logarithm of the maximal phase radius: use a smaller positive power
to bound its tail. Since the original-box exit probability tends to
zero, its logarithmically weighted receiver expectation tends to zero
as well. Integrating the age logarithm in the real horizon first
then proves OES12. Probability alone would not suffice for this
unbounded score, but the note uses the stronger moment argument.

## 5. Fine geometry and the compatible diagonal

Version 2 flags `|z|>M_n` ONLY in the static fine classifier. Its
probability is `C M_n^(-beta)`. This makes the prelimit sharp modulus
available on one fixed compact at each n, with the original classical
limit taken after alpha and that compact are fixed. The flag does not
alter the evolved law and creates no new receiving measure.

With `L_n=log(1/r_n)/(16 sigma)`, the sharp opposite-source separation
is `c r_n^(1/(4 sigma))`. The two central noises can produce at most
`C r_n^(1/(2 sigma))` source distance. The smaller latter scale gives
the required disjoint good central outputs. The native bad-source
mass, stable noise tail and analytical far-source flag give exactly
OES14; the entropy-of-a-flag inequality from SDS gives OES15.

The diagonal has no circular constants. Fix the positive age floor
and epsilon_n first; choose R_n to pay both output-tail terms with
the full finite noisy-test constant C_n. Choose M_n to make the
logarithmic source tail small against the now fixed compact-test
multiplier. Choose alpha_n last to pay its finite C_(M_n) error and
the near-bit level condition. Finally take j to infinity at these
fixed parameters. The native sequence may be passed to a subsequence,
so no quantitative growth assumption on C_M is necessary.

The optional epsilon_n-down-to-zero choice is also paid: C_n occurs
in EVERY tail and error choice, the original box is removed at each
fixed positive floor, and both de-noising entropy terms vanish.
This is a sequence of exact positive-noise currents, not an exchange
of a signed-current limit with an unproved uniform unnoised estimate.

## 6. Scope

The exact only-box law has no added velocity, fold, branch or clock
stop. Its unweighted Shannon current has no carried-feature source
or receiving cross. The positive core gap, fine face, actual box
receipts, spatial replacement and stated weak material tests are all
compatible with the declared limits. The two remaining obligations
are precisely OES17 and OES18. The native curvature used to construct
g cannot be inserted as a new positive reservoir in that unweighted
current. Nothing in this audit supplies the missing integrated sign.
