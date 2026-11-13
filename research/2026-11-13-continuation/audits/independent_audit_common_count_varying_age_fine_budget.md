# Independent audit: common count domination and a varying-age fine budget

Date: 2026-11-13 UTC. Auditor: /root/native_communication.
Verdict: **NO_GAP_FOUND in the stated auxiliary and conditional scope.**

Exact source reviewed: VCF version 1,
`research/2026-11-13-continuation/notes/common_count_dominator_and_varying_age_logarithmic_fine_budget.md`,
blob `38b492d4c1612c4b1f29682f464d8e5b5e766ab9`.

This audit independently checks the new common-dominator layer cake,
the immutable-bit source/age ledger, and its location-weighted use in
GAC. It does not establish VCF13, re-prove the full original CPB
construction, or certify the target theorem.

## 1. Exact supporting inputs inspected

The following exact texts were read at the use points.

- CWF, `41e902b8db9f8a77f6255e2abbb16c97e4156c9e`, and its
  audit `c069203ce56402fc11bf375d545d49fe03fa2772\): the native
  count-weighted fold, clipped-field fidelity, receiving fidelity,
  natural transform, and postexit extension of the actual count.
- LFB version 2, `c70dd6a3dca90da8b3718f11048982872a779bbe`:
  the homogeneous Brier definitions, level-set classifier, fixed
  physical-age strip, and integrated logarithmic fine budget.
- BSC version 2, `88882729ae4723847f06e644d59d3a4c33dbae9e`:
  the exact ordinary/recent source, its full ballistic observation,
  seeded source cancellation, and derivative in the source age.
- GAC version 2, `369338011ea2f0a62edd4920776cbb9245f73264`:
  reciprocal-amplification averaging and its one-good-horizon-set
  tightness argument.
- BRCI, `f2cdcb0798bb547a06b8761f67ddaaaa61b6386a`, and the
  TBC source `f23d3bc7796fb18dc49b423d1a43ad40fd456cfc`, for
  the retained common square and actual copy convention. These were
  also inspected in the earlier separate FRR v2 audit.

These are native interfaces, including their stated order of limits.
The sharp CPB overshoot estimate underlying CWF remains an inherited
premise, as VCF expressly records.

## 2. A single actual path dominator is available

Expanding the exact mixture weight gives
\[
 W_h(c)=1-h+he^{-c/h}
       +a^{-1}\sum_{S\le c}e^{-(c-S)/h}.
\]
Its deterministic first part is between zero and one. Each summand
is at most one. Consequently
\[
 0\le W_h(c)\le W_*(c)=1+N_c/a
\]
holds pathwise for every deterministic \(h\in(0,1/2]\), on the same
unchanged natural product-start law.

The needed linear estimates really are count-weighted estimates,
rather than a supremum of different integral estimates. CWF12
controls \(E^gN_c|F_c-I|\), with its specified natural-law transfer.
CWF14 controls the time integral of
\(E^gN_c|\theta_\alpha(s+c,X_c)-I|\). Adding their unweighted
counterparts and dividing the count part by the fixed positive rate
\(a\) proves VCF3.

CWF's full continuation convention is relevant here. The stopped
field is retained after true exit, whereas \(N\) counts the continued
physical resets. The extra count-weighted bounded-field contribution
is controlled by the exit probability and a fixed count second
moment, and vanishes in the fixed-alpha classical passage. It is
not omitted by replacing the true exit or by conditioning the law.

The natural endpoint velocity moments and all fixed count moments
also yield VCF5. One can choose a sufficiently small positive
\(\beta\), then use Holder with a velocity exponent still strictly
inside its stated moment range. This only needs a positive moment,
not an unproved high moment of the natural velocity.

## 3. The variable-age classifier and Tonelli step

For each deterministic pair \((L,\tau)\), the posterior is formed
under precisely \(W_{h_\alpha(L,\tau)}(L-\tau)\) times the original
law. Its total mass is kept; there is no separate normalization of
birth fibers or cohorts.

The normalized spatial modulus implies that the low and high
decoder level sets at level
\(\varepsilon_z=\alpha z/[16(1+\sigma)]\) have separation at least
\(C e^{-z/4}\). The same nearest-set classifier used in LFB is
therefore valid for this prior. Correlation between \(V\), position,
and the bit causes no problem: the moment bound is applied to the
same weighted latent population, using \(W_h\le W_*\). The copy is
the original independent TBC copy. Its displacement error has an
integrable bound \(C e^{-b_1z}\).

The essential new step is valid. In the bad-level term, replace the
weight \(W_h\) by \(W_*\) before integrating in \(z\). Set
\(c=L-e^{-z}\). Every resulting physical interval lies in the one
strip \([L_0/2,2L_0]\). Tonelli now acts on one nonnegative,
\(h\)-independent measure and gives
\[
 \begin{split}
 &\int_{z_0}^{c_*/\alpha}\int_{L_0}^{2L_0}
 E^g\!\left[W_{h_\alpha(L,e^{-z})}(L-e^{-z})
       {\bf1}_{\{|\theta_\alpha-I|>b\alpha z\}}\right]dL\,dz\\
 &\quad\le {1\over b\alpha}\int_{L_0/2}^{2L_0}
 E^g[W_*(c)|\theta_\alpha(s+c,X_c)-I|]\,dc\le C.
 \end{split}
\]
Thus VCF8 follows for an arbitrary measurable deterministic age
selection. This does not require, and does not assert, differentiation
of that age selection.

For the live functional, both posteriors use the same \(P\) at each
chosen prior. Since \(u(1-u)\) is 1-Lipschitz on \([0,1]\),
\[
 |B_h^F-B_h^I|\le E^g[W_h(c)|F_c-I|].
\]
After domination and the same physical-strip substitution, this
costs \(C\alpha\) per logarithmic scale, over a scale interval of
length \(O(\alpha^{-1})\). VCF9 therefore follows. Here \(B_h^F\)
means the specified homogeneous posterior functional, not an
unannounced replacement by ordinary squared live-field Bayes risk.

At a classical prelimit all residual errors remain. They may acquire
the finite factors \(\alpha^{-1}\) and the finite logarithmic interval
length, because alpha, the minimum floor, and the selected ages are
fixed before \(j\) tends to infinity. No rate in \(j(\alpha)\) is
claimed or needed.

## 4. The source is controlled only in the immutable-bit current

The exact fixed-age phase source is
\(B_c-\nu_h(c)\), where
\[
 B_c=(\hbox{ordinary tagged spatial marginal at }c)\otimes\eta.
\]
The ordinary marginal is essential. It is not the mixture's marginal.

BSC keeps every later physical jump in the descendant population and
compares the actual source and descendant observations after the same
ballistic copy. Its seeded estimate is
\[
 \|\nu_h(c){\cal H}_\tau-B_c{\cal H}_\tau\|_{\mathrm{col},1}
       \le C h/\tau,\qquad h\le\tau.
\]
The Brier perspective derivative is the loss
\((i-U)^2\), between zero and one, evaluated with the current
posterior \(U\). Hence the actual reverse source contribution has
absolute value at most \(Ch/\tau\). Birth and death are both
included. Dropping the negative terms and using \(B_h/h\) would be
a weaker and unnecessary estimate.

The explicit weight derivative has expected variation at most two,
so \(|\partial_h B_h^I|\le2\) for the same observation. For
\(h_\alpha(\tau)=\varepsilon_\alpha\tau^M\), \(M\ge1\), one has
\(h_\alpha\le\tau\) and
\[
 |S_h+h_\alpha'\partial_h B_h^I|
 \le C h_\alpha/\tau+2|h_\alpha'|
 \le C_M\varepsilon_\alpha\tau^{M-1}.
\]
This is VCF11. The immutable bit does not jump at physical resets;
there is no live-field jump cross to import into this identity.

If \(T_h^I\) is the complete passive current, then its BRCI form is
\(T_h^I=Z_h^I-D_{\rm common}^I\). Thus
\[
 H_h^I=T_h^I+\tfrac12D_{\rm common}^I
       =Z_h^I-\tfrac12D_{\rm common}^I,
\]
and \(T_h^I\le H_h^I\). This checks the sign in VCF12 and retains
the other half-square favorably. Neither the reset subchannel nor the
copy subtraction is counted twice.

At the coarse face \(c=0\), \(W_h(0)=1\) identically. The original
product-birth Brier lower bound and its uniform upper mass bound
therefore survive exactly, including when
\(\varepsilon_\alpha\) tends to zero.

## 5. Amplification is paid at the location of the source

Read VCF13 as its explicit open hypothesis, with the same current,
prior, and immutable posterior used above. Extend
\(\mathcal G(\tau)=G(\log(1/\tau))\) by one on the coarse strip.
For the stated cap \(Z_\alpha\),
\[
 Z_\alpha\longrightarrow\infty,\qquad
 Z_\alpha\le c_*/\alpha,\qquad
 G(Z_\alpha)\le\alpha^{-1/4}
\]
for small alpha. The continuity and monotonicity used at the first
crossing follow from the fixed nonnegative locally integrable
comparison clock, as in GAC.

With \(\varepsilon_\alpha=\sqrt\alpha\), the full integrated
location-weighted source error is
\[
 \int_{L_0}^{2L_0}\int_{\tau_{\min}}^L
 \mathcal G(\tau)C_M\varepsilon_\alpha\tau^{M-1}\,d\tau\,dL
 \le C_M\varepsilon_\alpha G(Z_\alpha)
 \le C_M\alpha^{1/4}.
\]
The compact coarse strip is harmless. This is a genuine amplified
payment, not an inference from an unweighted \(o(1)\) error.

For a uniformly bounded nonnegative \(A\)-clock, Gronwall from each
floor \(e^{-z}\) gives
\[
 \overline B_\alpha^{\rm coarse}
 \le C G(z)\overline B_\alpha^I(e^{-z})
       +C\alpha^{1/4}+C\mathfrak e_\alpha,
\]
after removal of the fixed-parameter original approximation terms.
Here \(\mathfrak e_\alpha\) is exactly the remaining
\(\mathcal G\)-weighted error premise in VCF. Averaging against
\(dz/[H(Z_\alpha)G(z)]\), where
\(H(Z)=\int_{z_0}^Z dz/G(z)\), and using VCF8 gives
\[
 \overline B_\alpha^{\rm coarse}
 \le C/H(Z_\alpha)+C\alpha^{1/4}
       +C\mathfrak e_\alpha\longrightarrow0.
\]
This contradicts the unchanged coarse face, conditionally on VCF13
and its stated error premise.

Uniform tightness of \(A\)'s total horizon clocks is sufficient for
exactly GAC's reason. Choose one good set of horizons using the total
clock above the common minimum floor. Every later comparison uses
that same set. Nonnegative fine and error integrals on it are
bounded by the whole-strip quantities. The complement contributes
at most the uniform coarse mass bound times its horizon measure.
First take alpha to zero at fixed clock threshold, then increase the
threshold. No physical conditioning is introduced.

## 6. Scope and remaining obligation

The new unconditional result, relative to the cited native inputs,
is the variable-age integrated logarithmic fine budget. The new
conditional combination pays BSC's immutable source and age variation
through the full GAC amplification without a \(1/h\) comparison
clock.

The still-open premise is VCF13: a signed bound on the complete
heterogeneous retained-half current for this very mixture prior,
with a reciprocal-divergent amplification and the stated weighted
error. A bound for a frozen posterior, another law, or the live
field's source cannot substitute for it. Small source age by itself
does not improve this current.

No gap was found in VCF's stated result. No target resolution or new
actual spatial communication theorem follows from this audit.
