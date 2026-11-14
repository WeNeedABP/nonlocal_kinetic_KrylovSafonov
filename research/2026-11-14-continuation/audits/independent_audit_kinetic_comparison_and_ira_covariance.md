# Independent audit of kinetic comparison and IRA covariance

Date: 2026-11-14 UTC. Reviewer: /root/independent_route.
Verdict: **PASS in the stated KLP/native scope.**

Audited file:

- notes/kinetic_likelihood_comparison_and_ira_posterior_covariance.md,
  KLP-C v1, exact blob **a7a566c80d48cfb935fe9569a5088f5bc1c23a1c**.

The full saved file was read. Exact main input KLP v1,
8f75ec6f2ea33f0a9a7d869ed6f05f0b894397da, was independently audited
in 9dbaf6c20abab7dd8d7b57f37a55425e6ea816b2. The IRA and PLP
likelihood formulas and their source-age scopes were rechecked.
No correction is requested.

## 1. Positive-test comparison

KC1 follows from the same fixed-skeleton comparisons used in KLP.
Conditional on a base skeleton, the actual small-law expectation
lies between two structural multiples of the deterministic endpoint
likelihood. The constant small kinetic convolution preserves that
likelihood up to constants. The primary constant full-kernel
amplitude comparison therefore identifies the base expectation with
the constant kinetic expectation at the displayed scale.

The actual/base finite-channel likelihood has lower bound exp(-C);
its upper factor is (Lambda/lambda)^N. KLP's NORMALIZED weighted
count estimate with r=Lambda/lambda pays the latter. This yields
both KC1 inequalities without Hölder and after arbitrary positive
initial mixing.

The score bound is an essential hypothesis, and its constant enters
the comparison constants. The note correctly does not extend KC1
to arbitrary Borel rewards or to a comparison of unsmoothed measures.

## 2. All-dimensional IRA second moments

The full reference potential obeys K_a<=C_a and
K_a(y)<=C|y|^(-d) for |y|>=1. With the ORIGINAL terminal weight
k(w)=exp(-<w>^beta) and sender g(v)=<v>^(-d-sigma), the W moment
integrand is uniformly bounded because |w|^2 k(w) is bounded.

For the V moment, on |v|>=2|w|+2 one has |w-v|>=|v|/2 and hence

    |v|^2 g(v)K_a(w-v)k(w)
                 <=C |v|^(2-2d-sigma)k(w)<=Ck(w).

The exponent is strictly negative for every d>=1 and sigma>0.
On the complementary region the same expression is bounded by
C_a(1+|w|^2)k(w). This verifies both the pointwise bound needed
at zero floor and an integrable-in-w majorant needed at positive
floor. In particular the proof does not use a second moment of
the original phase law.

At zero floor, w=(f-X)/tau and the finite parent mass gives finite
unnormalized moments at every fixed f,tau with positive output mass.
At positive floor one may use the bounded Gaussian density and the
integrable majorants above directly. Positivity and division by the
output mass then give finite posterior moments. Their numerical
upper bounds need not be uniform in f,tau, and no such claim is made.

The same argument is available for each fixed reference age b,
using the stronger far bound for p_b in place of K_a. Thus the
conditional covariance identities used later are legitimate.

## 3. Full block covariance

KLP controls EVERY normalized linear phase direction, not just
separate X and V directions. Choosing a structural slab width
epsilon_* with C epsilon_*^delta<=1/2 gives a uniform lower
variance in every unit direction after centering at its actual mean.
Finite moments from Section 2 justify this centering.

At zero floor W=(f-X)/tau. The change from normalized (X,V)
to normalized (W,V) is a translation and a sign in the first block,
so the full Loewner lower bound KC4 follows. At positive floor
the same argument is first made at a fixed latent Gaussian value.
Total covariance adds the mean conditional covariance and a
nonnegative covariance of conditional means. This verifies the
Gaussian-mixture assertion with no false zero-floor identity.

The source-age restriction is retained. An arbitrary spatial
point-source at literal birth would not support this X/W conclusion.

## 4. Reference-age-dependent scales

For b>=A_0 tau the scale identities are

    ell_b=tau m_b,  m_b=min(b^(1/sigma),1),
    h_b rho_b=ell_b,  rho_b=ell_b^(1/(sigma+1)).

When b<=1, rho_b/b^(1/sigma)=(tau/b)^(1/(sigma+1)) is bounded.
When b>=1, ell_b=tau and rho_b<=1. These are precisely the
relative phase-score bounds of the exact p_b likelihood, and
including g only adds a structural score.

After fixing b and the Gaussian latent variable, KLP gives
Cov((W,V))>=c diag(m_b^2 I,rho_b^2 I), in the full block sense.
Applying total covariance preserves the ACTUAL posterior weights
of b, which yields KC7. Applying the linear map (W,V)->W-V gives
KC8 with the sum m_b^2+rho_b^2. No favorable cross covariance is
assumed separately.

All h_b are at most tau^(sigma/(sigma+1)), so the displayed common
old-source buffer suffices. The note correctly retains the posterior
mass of b>=1 inside the expectation and does not assert that it is
uniformly positive.

## 5. Scope and provenance

The conclusions remove the moment proviso for the exact original IRA
terminal weight and give genuine joint posterior covariance. They do
not establish a sign for the terminal-ground reaction, a risk clock,
or the missing same-field spatial approximation. The note explicitly
retains these distinctions.

The positive-test comparison KC1 was discussed by the reviewer and
the author during KLP development. The reviewer did not derive the
author's IRA moment split or its full block covariance before reading
the saved note, and has reconstructed both here. This shared
discussion is disclosed; the audit binds the exact file hash above.
