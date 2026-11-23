# Independent audit of the revealed capped observer on one actual history

Date: 22 November 2026.
Reviewer: /root/proof_challenge.
Source: RTO35, exact Git blob
**b892602da21bb595d11a16dc13a3cc885e57455c**.
Verdict: **NO_GAP_FOUND in the actual-history observer and completed-floor
copy interface. The selected excess current remains open.**

Complete antecedents were read in their exact versions: CFC35
9b4d41fb047eb8281481c3d0de39505b6f4ad87a, NFR35
458d6c63c06528355ea2416674d9b95c0b6781ea, JFD35
e464489feb7334c92d9ae3ddd0171bf1a6dbb576, ZBF35
f406000a830a2ce23c582918ed7f6df7c1128edd, SLO35
4ffe43a1adbaaf37816e643bd8aa0240c35c258b and TIO35
8b88649b246bf7942c5861a6a5e24dd00474283e.
CFC/NFR were authored by this reviewer and independently audited
elsewhere; the present audit reconstructs their combination.

The full initial RTO c823cedaf9c3dff1d6cdd5bd3af27edca2bcfb0c
was read. The d8dce8d4 delta corrects two source basenames and
states the full inverse-covariance consequence of the separated
time intervals. The final delta makes the shifted convention in
section 6 explicit: all compared terms use the shifted features,
equivalently all unshifted terms are multiplied by the same s(t).
No other formula changed.

## 1. The common future covariance is a legitimate independent observer

The cap min(a,A(T-u)^(1/beta_s)) is attached to each variance
mark's own time u. Consequently changing the lower calendar
endpoint only removes future marks; it does not resize every
remaining mark. This is essential for the stated copy generator.

Over a bounded calendar strip the scalar dominating Poisson sum
int min(a,A S^(1/beta_s)) N is finite almost surely: its intensity
integral is finite both at zero and infinity for 0<beta_s<1.
For a convergent deterministic positive-age parameter sequence,
there is no atom at its limiting endpoints. The common-Poisson
coupling therefore gives almost sure covariance convergence by
dominated convergence for this finite weighted random measure.

The scaled capped variance has all positive moments, giving R2
because L_u is bounded on the calendar strip. Two separated time
subintervals supply retained scalar masses S_1,S_2. For any phase
vector, its affine expression v-u x cannot be small on both
intervals without the vector being small. This yields
Gamma>=c_S (T-t)^2 min(S_1,S_2) I.
The retained truncated-stable masses have all negative moments,
so full inverse-covariance moments are finite uniformly on a
positive-age band. No such uniformity is claimed at zero age.

## 2. The functional is averaged before its positive part

At each covariance the same actual source fields and prior are
used. Total Euler tests are bounded on the fixed ratio band,
uniformly in covariance eigenvalues. Prior interpolation and
bounded dominated differentiation thus justify averaging the
first variation.

The correct derivative is
chi_delta(E Fhat) E Psihat. The source correctly keeps this
multiplier OUTSIDE the covariance expectation. It neither uses
entropy of a covariance-mixture output density nor replaces the
multiplier by E chi_delta(Fhat).

For weakly convergent priors, the common-Poisson covariance coupling
has a positive definite limit almost surely. On each realization,
the deterministic Gaussian continuity argument applies on its
eventual positive covariance band. Uniform boundedness then gives
continuity after averaging. The same reasoning is local-uniform
in source and mark variables. A deterministic uniform lower
eigenvalue for every realization is unnecessary.

## 3. Uniform fine strip and the genuine optimizer

JFD's trial classifier bounds the signed functional for EVERY
prior. Conditional Gaussian moments give the tail bound
C d_*^-2m ||Gamma||^m; R2 then gives every positive power of age.
The future buffer has a strictly positive lower bound on the
terminal strip, so its negative fixed gray shift eventually
dominates that tail uniformly over all priors.

This proves an actual open diagonal strip on which the averaged
shifted functional is negative. A one-sided smooth positive-part
multiplier vanishes identically there. Hence arbitrary finite
terminal measures, including atoms, and arbitrary finite gamma
yield a bounded jointly continuous objective: the apparent
singular weight never contributes near the diagonal.

SLO applies to this deterministic averaged objective and the
unchanged original feasible set. Its actual-law identification
therefore yields one conservative source-feasible physical law
for the entire preselected terminal family. The feedback uses
the DISTRIBUTION of the independent future clock, not a realized
future covariance. After constructing it, the observer can be
placed on an independent product space. There is no anticipation
of future physical noise or terminal-dependent law replacement.

The coarse-entrance paragraph is properly conditional on the
actual native two-anchor prior. A positive compact covariance
band has positive probability because the covariance is almost
surely finite and positive definite. Ordinary native small-birth
and small-buffer limits give the claimed positive averaged
entrance there. No assertion is made for arbitrary priors.

## 4. The matching copy is paid on the same shifted prior

At a fixed calendar time, the shifted dimensionless heights lie
in one common interval [beta_h b,beta_h b+B], so NFR applies
with exactly the same kappa_R and constants. Its completed
constant-a floor is at least kappa_R a times the same-prior
frozen-feature passive decision current.

For one capped variance mark, covariance monotonicity gives
N(Gamma+cap L_tL_t^T)-N(Gamma) no larger than the corresponding
uncapped addition. The old-decision trial bounds that uncapped
increment by the passive decision current. Integrating with
intensity c=kappa_R a proves R11. Since the cap was attached
to the mark's own time, the future covariance's removal
generator is exactly the negative of this addition operator.

Thus completed floor minus copy is nonnegative at every positive
covariance. The shifted convention is now explicit: one may
either use shifted features throughout or multiply BOTH
unshifted terms by s(t); the fixed gray constant has no
covariance dependence.

Averaging over the independent covariance preserves the inequality.
The positive-part multiplier is nonnegative and independent of the
realized covariance, so it also preserves it. On positive-age bands,
inverse covariance moments bound the classical Gaussian
backprojection derivatives and hence the expected full stable
current. Finite mark/variance truncations and their nonnegative
Bregman representations give the full-tail passage. No receiving
tail is removed.

## 5. Remaining obligation

The source-completed floor is only one part of the actual derivative.
For the excess row r=q-a, its source-dependent linear decision
increment does not satisfy the constant-row Euler cancellation.
Neither this construction nor NFR estimates that term or the
source-feasible selected repair. Original/actual source distinctions,
material terms and native history must remain attached to the same law.

The result establishes one actual source-feasible history, its
independent revealed capped observer, exact averaged first variation,
a uniform negative fine strip, and the matching constant-floor
copy cancellation. It does not establish the missing relative
positive-region current or the target Holder estimate.

This audit was preserved directly as a GitHub blob during the
execution-environment outage; no local save or ref update is claimed.
