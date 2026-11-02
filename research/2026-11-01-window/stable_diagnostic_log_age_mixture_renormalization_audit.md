# Audit of the actual logarithmic age-mixture value comparison

Date: 2026-11-02. Auditor: `/root/stable_diagnostic/audit_entropy`.
Frozen source: `stable_diagnostic_log_age_mixture_renormalization.md`,
Git blob `5afe3fc4d53aef12d1d6d82acf7dfe1223149a48`.
Verdict: **NO_GAP_FOUND in LAM1--4.** The comparison is a same-observation
value theorem; its death/current recursion is explicitly unpaid.

1. Substitution u/a in the exponential mixture gives exactly the
   normalized kernel LAM2, including k_h(0). Its total mass is one
   by positive Fubini. For any fixed positive age threshold its tail
   tends to zero. Since log(1/ell)=theta log(1/h), the physical
   numerator decomposition in LAM1 has exactly coefficient theta.
   Monotonicity and attenuation give only the stated lower bound.

2. Joint convexity and homogeneity applied to
   ((1-epsilon)m,n)+(epsilon m,b) prove LAM4. Integrating the old
   logarithmic derivative bounds the first cost by
   N log[1/(1-epsilon)]; the second ratio is at most K/epsilon.
   Taking epsilon=1/L, B=O(1/L), K=O(1/(ell L)) leaves a bounded
   error when ell=h^theta. No bounded-ratio fiction is needed.

3. The common core and both positive errors in LAM3 are exact.
   With u=ell/a, the young mass integral is bounded by
   integral_1^infinity e^(-u)du/u and its cap integral by
   ell^(-1)integral_1^infinity e^(-u)du. For the old error,
   1-e^(-ell/a)<=ell/a gives precisely the displayed mass and cap.

4. The mass bound for the physical n_a(s) remains valid when the
   ACTUAL FUTURE B clock is retained: its increments are independent
   of the complete incoming history. Past labels are averaged before
   entropy, as required in RDC. The actual future numerator remainder
   is bounded by a_*mu using the preserved A compensator. An independent
   auxiliary observation changes none of these masses or inequalities.
   Thus the small-mass comparison, fixed attenuation, bounded future
   addition and O(ell) old increase prove LAM7 uniformly in the common
   observation. Retaining arbitrary past labels instead would require
   the corresponding integrated mass version; it is not the convention
   used by the source.

5. Mixing the actual linear equations gives the exact collision mixture,
   source coefficient k_h(0), and death measure D_[h]. Pairing this
   measure with log(1+n_[h]/m) is the correct entropy death. It is not a
   scalar multiple of F_[h]. LAM4 correctly leaves the fine current and
   the upper recursion open.

The subsequently proposed escape and rearrangement appendices were also
reconstructed before insertion: the escape is an inherited TSE/RSE
source statement, and the rearrangement is the elementary minimization
of the first u moment of a density bounded by one. Neither supplies the
unproved upper chronological recursion.

## Audit of the appended deterministic kernel calculations

Audited LAM7 against source blob
`b13a2658a4722a36544d3b7627e79405eb5083da`.
Verdict: **NO_GAP_FOUND in LAM14--15 and their stated scope.**

The exact future mass is the integral of 1-exp(-ell/a) against
da/(H a). Replacing that factor by 1_(a<ell) gives 1-theta;
the two absolute errors are uniformly bounded before division by H.
This verifies LAM14 without attributing an entropy fraction to it.

Positive Fubini in the squared exponential mixture yields
integral da db/[H^2 ab(a+b)]. The change a=h x,b=h y produces
the displayed factor 1/(h H^2). On the increasing infinite quadrant,

 int_1^infinity dy/[x y(x+y)]=log(1+x)/x^2,
 int_1^infinity log(1+x)dx/x^2=2 log 2.

Monotone convergence proves the exact asymptotic constant. Finally
k_h(u)<=1/(H u) bounds the tail beyond ell by 1/(H^2 ell), whose
ratio to the leading norm is h/ell=h^(1-theta)->0. These are
deterministic kernel statements. The source correctly describes the
corresponding Palm/Doob energy as a proposed application retaining
its actual running-source and weighted-death obligations, rather
than declaring a chronological recursion proved by the norm alone.
