# Independent audit of the same-posterior positive-age trace

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.
Audited note: `../notes/same_posterior_source_loss_has_a_uniform_positive_age_trace.md`.
Exact audited blob: `6b6e4af31789ff42e0559ae75ef24980871bb171` (FPT v1).
Verdict: **PASS at the stated positive value-trace scope**.

I read the complete file and independently reconstructed the proof. The
same frozen IRA posterior is retained on both sides of FPT4--5. No
receiver law, reference-age posterior, future classifier, or original
mark is replaced in the asserted current interface.

## 1. Relative output scores

At zero Gaussian floor, differentiating the K_a*k likelihood in the
output gives costs bounded by C/[tau a^(1/sigma)]+C/tau. Since
a=A_0 tau and tau<=1, these are at most C ell_tau^(-1), with
ell_tau=tau^(1+1/sigma). The analogous second derivatives have the
squared scale. Positive mixtures preserve these inequalities.

For a positive floor the Gaussian convolution occurs before the
output factor h_out is restored. Therefore its width contributes no
derivative cost. Quotient differentiation applies both to p_1/p and
p_0/p, giving the minimum of u_0 and 1-u_0 in FPT7. Squaring either
binary residual and multiplying by h_out consequently gives a
relative, rather than merely absolute, score bound for phi_i. The
zero-color case is stated separately and is valid.

## 2. Exact small natural generator

I checked the radius-rho_b split with rho_b=b^(1/sigma). Its finite
complement has rate at most C/b under the native Student ground.
On the small region the canonical drift must be kept together with
the compensation. The combined expression is an original-even
paired second difference plus the product of beta_g-1 and a first
test increment, where beta_g=g(v+w)/g(v). The first term has an
O(|w/rho_b|^2) normalized bound. The second has the same integrable
quadratic mark factor because beta_g-1=O(rho_b|w/rho_b|).

The ballistic pullback has no transport derivative, and its output
increment is (tau-r)w. The exact bound
(tau-r)rho_b/ell_tau<=(b/tau)^(1/sigma)<=1 proves FPT11 uniformly
also when b is much smaller than tau. No standalone unbounded drift
term has been discarded. The small integrals converge for every
sigma<2.

## 3. Positive interlacing chronology

The relative-generator inequality gives the lower small-law
expectation by conditional Dynkin and Gronwall over an interval of
length b. The no-large-event component is that same small law with
its actual predictable survival factor, bounded below by exp(-C).
It is a positive submeasure of the full natural continuation.
Keeping it for a lower bound is therefore legitimate. This is not
conditioning the original law on an alleged independent future event.

The assertion is pointwise for every actual starting receiver and
immutable bit, so it integrates against TGS's genuine two-channel
source, including its existing latent bounded weights. Averaging over
ages c_1 tau<=b<=c_2 tau retains the displayed normalization 1/tau;
the note does not erase either of the two inverse-age factors in
FPT12.

## 4. Exact calibration boundary

FPT13 is the exact Brier orthogonality identity for the new descendant
experiment, with its own output density p_b and posterior v_b. The
nonnegative term int p_b|u_0-v_b|^2 cannot be removed by Bayes
optimality. Also that v_b is not the future IRA posterior: the source,
reference mixture, and terminal weights differ. The file states both
distinctions correctly. Thus the result supplies a genuine positive
value trace, while the signed calibration/current estimate remains
open.

This audit makes no claim of a terminal-reaction payment, instantaneous
kinetic field trace, unrestricted row-capacity comparison, or resolution
of the original Hölder target. I previously helped develop and audit
the GOP small-law mechanism used as an input; the specific FPT
relative-score and trace proof was reconstructed independently here.
