# Independent audit of normalized proposal counts on the adaptive reset law

Date: 2026-11-10 UTC. Reviewer: /root/repository_recovery.
Verdict: **NO_GAP_FOUND in the stated same-law native and cohort scope.**

## Exact object audited

Source:
`../notes/normalized_proposal_count_and_adaptive_reset_mixture_work.md`,
Git blob `6f887c1742cb9e966841b643d2a6ce4421b01519` (NPC).

I read the complete immutable source and reconstructed its count products,
actual filtered drift, clipping, full optional bracket, recent source and
observation comparison. I separately audited CAV v2
`6afb434009ce944069301ece1ae8c2814f8b583d`; the matching CAV audit is
`2c674764eddf509df6aa80abc248d6e363274304`.
PFA v2 `36da1038718b26d65ff5dad1977973196bf6fbf5`
and its audit `86d374c3cfbb9d0d9a2f898f46af47c1a2add81b`
supply the actual finite interlacing, raw overshoot and uniform bounded-receiver
driver estimate. The counted-product predecessor is CWF
`41e902b8db9f8a77f6255e2abbb16c97e4156c9e`, audited at
`c069203ce56402fc11bf375d545d49fe03fa2772`.
The exact shot variance and refit predecessor is HST
`4f6bd2a92baa18b9baa033985f7d40865440438a`.

The source supplies a new estimate on the ACTUAL enlarged law. It does
not transfer the original law's native budget by an unproved likelihood,
and it does not identify the filtered receiving law with a product source.

## 1. Full proposal count and the folded receiving sign

Let U=N^tau/M. Up to the true exit, the jump product identity is
\[
 d(UH)=U_-\,dH+M^{-1}H_{\rm post}\,dN^\tau .
 \tag{ANPC1}
\]
The use of the postproposal value includes the cross jump
\(\Delta U\,\Delta H\). Both rejected and inactive proposals must be
included in N. Their physical receiving state is the sender, but their
count/history coordinate still updates.

The predictable receiving term in ANPC1 is \(P_tH\), not
\(MP_tH\), since the factor \(M^{-1}\) cancels the genuine proposal
intensity M. From the exact finite reset identity and CAV absorption,
\[
 PH=H+JH/M
 \le G+(2c/M){\cal A}_W .
 \tag{ANPC2}
\]
Here H<=G is valid also at a raw overshoot: H may be negative whereas
G is the clipped nonnegative bit deficit. The filter's actual postjump
raw value is used at an exiting proposal.

Insert the actual folded decomposition
\(dH=dM^H-dK+(h_j+\eta_\alpha)dt\) in ANPC1. Its terminal
negative part is bounded by \(U_TO_j\). The Poisson marginal law gives
uniform moments of \(N_T/M\) for M>=1, without any independence
between N and the path. Therefore
\[
 E[U_TO_j]\le \|N_T/M\|_2\|O_j\|_2=O(\alpha)+o_j(1).
\]
ANPC2, the unweighted G and curvature budgets, and
\(E(N_t/M)=t\) then yield NPC7 uniformly in finite M.

The weighted clock controls both curvature and the full
\(J|\Delta W|\) term. The original pointwise comparison bounds
the transport and the even base collision by the paid curvature and
forcing. Thus NPC8 includes the drift of the actual filtered generator;
it is not only a bound for the old even base.

## 2. Clipping and weighted near-bit error

For a convex clipping overshoot p(W), its semimartingale decomposition
has the nonnegative clipping compensator. Applying the same count product
puts the receiving term \(Pp(W_{\rm post})\ge0\) on the side which can
be discarded in an upper bound for that compensator. The terminal
weighted overshoot and weighted raw drift are already paid. Pairing the
even base then controls the centered clipped curvature; the additional
finite reset clipping remainder is also nonnegative.

This proves the stated control of BOTH the centered clipped curvature
and the total variation of the actual clipped drift \(B^F\).
The distinction matters: retaining only the base drift would not justify
the later count products under the enlarged law.

For the fixed bit I, \(G=|F-I|\) is affine in F. Since clipping is
1-Lipschitz,
\[
 PG_{\rm post}
 =G+M^{-1}J(G_y-G)
 \le G+M^{-1}J|\Delta W| .
 \tag{ANPC3}
\]
The counted G product consequently gives NPC11 at every deterministic
time, uniformly in M. No differentiability of a spatial decoder is
used in this step.

## 3. Full actual optional square and jump-time conventions

At the classical localized stage the finite variation drift of F is
continuous in time; all velocity jumps, including the true exiting
jump, remain in the martingale part. The product for \(UG^2\) reads,
after taking expectations,
\[
 E[U_tG_t^2]
 =
 E\int_0^t 2U_-G_-\,dB^G
 +E\int_0^t U_-\,d[M^F]
 +E\int_0^{t\wedge\tau_j}P(G_{\rm post}^2)\,ds .
 \tag{ANPC4}
\]
The last term is nonnegative. The terminal term is bounded by
\(E[U_tG_t]\), and the first term is bounded by twice the weighted
drift variation. This gives NPC12. Compensation then identifies the
SAME optional square with the full actual base-plus-filtered quadratic
intensity. There is no removal of tails, no omission of a receiving
exit, and no transplant of a bracket from another law.

For the recent mixture, a proposal increases \(W_h\) by \(1/M\).
Replacing its predictable weight by its postshot value adds exactly
\[
 M^{-1}E\sum_{\text{proposals}}(\Delta F)^2
 \le M^{-1}E\int J|\Delta W|\,dt ,
\]
which is paid. Ordinary base jumps do not have this additional weight
jump. The source explicitly distinguishes these two conventions.

After exit the field F is frozen. Compensation for the future proposals
gives the stated conditional bound for
\((N_t-N_{t\wedge\tau_j})G_t/M\). No independence of the stopping
time and the proposal process is needed. A continued bounded phase
estimator differs only on the true-exit event; the uniformly bounded
second moment of \(1+N_T/M\) pays this replacement at the displayed
square-root exit probability, in the prescribed classical limit.

## 4. The weighted population retains its exact source

For fixed \(0<h\le1\),
\[
 L_h=e^{-t/h}+(Mh)^{-1}\sum_{S\le t}e^{-(t-S)/h},
 \qquad W_h=1-h+hL_h\le1+N_t/M .
\]
The expected weights are one. This pathwise domination and the preceding
counted estimates prove NPC15, uniformly in finite M and h.

On an augmentation containing all coordinates required by the coefficients
and source, use the full postproposal state in P, including null updates
of count/history/exit records. Product differentiation of
\(dL_h=-L_hdt/h+dN/(Mh)\) gives exactly
\[
 (\partial_t-A_{\rm actual}^*)\nu_h
       =(P^*\mu-\nu_h)/h,
 \qquad
 (\partial_t-A_{\rm actual}^*)\Xi_h=P^*\mu-\nu_h .
 \tag{ANPC5}
\]
The latter equation uses constant h and
\(\Xi_h=(1-h)\mu+h\nu_h\). If a test retains a coordinate changed at a
proposal, it must use that updated coordinate. In particular the filtered
source in ANPC5 does not disappear merely because native work for the
underlying actual generator is paid.

## 5. Shot variance, posterior refit and its precise source restriction

The full proposal process has deterministic intensity M. Therefore
\[
 E(L_h-1)^2=(1-e^{-2t/h})/(2Mh).
\]
This computation concerns the external count itself and remains valid
when its accepted receiving states depend on the path.

After any common tagged observation, conditional expectation of L_h is
the Radon--Nikodym derivative of the observed recent law relative to the
observed ordinary law. Conditional Jensen gives the stated chi-square
bound and Cauchy--Schwarz gives the \(L^1\) bound. The HST posterior
calculation then gives
\(\int|p_\mu-p_{\nu_h}|^2\,d\mu\le4v_h\).
For Xi_h the density increment is h times that of nu_h, giving
the factors \(h^2v_h\) and \(4h^2v_h\).

These observation comparisons do NOT identify a receiving source.
For source cancellation one additionally needs
\[
 KP^*\mu=K\mu .
\]
Spatial-only observations satisfy this because a proposal leaves x
unchanged. Initial records also qualify when they really are unchanged;
a current last-reset record or count would not qualify automatically.
With this invariance, the observed source is \((K\mu-K\nu_h)/h\)
for the pure cohort, so its pairing with a bounded Brier gradient is at
most \(\sqrt{v_h}/h\). The mixture has bound \(\sqrt{v_h}\).
The posterior refit divided by h is at most \(4v_h/h\).

For h=M^(-1/4), the three exponents in NPC19 are respectively
\(-3/8,-1/8,-1/2\). I checked them directly. For the ballistic
observation \(x+\tau v\), the receiver changes it to \(x+\tau y\).
The extra birth term remains, exactly as the source states.

## 6. Moment and spatial-fidelity scope

The bounded receiving radius gives PFA's maximal velocity moment uniformly
in finite M. Taking \(2\beta<\min(1,\sigma)\), Cauchy--Schwarz with
the count second moment gives NPC20, including its maximal-in-time form.
It does not create a first velocity moment when the admitted beta is
below one, and its constants may depend on the fixed receiving radius.

The original genuine even base channel is still present. Its paired
receiving inequality can be multiplied by the predictable count weight.
Weighted clipped curvature and weighted incoming G pay NPC21. On
\(|V|\le L\), the Student sender factor is bounded below by a constant
times \(L^{-m}\); the weighted velocity tail is at most \(CL^{-\beta}\).
Hence the unweighted spatial error is
\[
 C[L^m\alpha+L^{-\beta}],
\]
and balancing at \(L=\alpha^{-1/(m+\beta)}\) gives precisely
NPC22. This is a sublinear rate. The source correctly does not import
the natural ground-state law's linear spatial estimate into this law.

## 7. Verdict and limits of the result

The complete same-law argument passes reconstruction, including the
receiving signs, null proposals, true exits, whole tails, actual filtered
drift and bracket, and the order of limits.

The uniform estimates first hold for finite M, fixed geometry and fixed
h. They allow a subsequent parameter diagonal after classical and exit
errors are removed. They do not construct an infinite-rate family.

The result supplies native work for an ordinary/recent population and a
high-rate spatial source/refit comparison without a likelihood loss.
Its phase source is still the field-filtered \(P^*\mu\), and CAV's
accepted-volume/covariance restrictions remain. It proves neither a
uniformly broad conditional velocity law nor ballistic source cancellation,
nor the signed heterogeneous sender estimate or the authoritative
Holder theorem.

This audit was written through the functioning GitHub connector during
the local executor outage. No numerical verification is claimed.
