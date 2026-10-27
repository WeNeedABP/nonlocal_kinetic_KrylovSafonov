# Focused reconstruction of the quantitative continuation radius

CANDIDATE_VERSION: quantitative_order_continuation_radius_20261027a.md,
Git blob a16a82478a9de4c5cff30a9a867580817b200959.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate live worker
/root/viscosity_approximation, author of the underlying TVA construction;
not a blinded or formally verified review. The new quantitative envelope
and exponent calculations were reconstructed directly.

SCOPE_CHECKED_AND_NOT_CHECKED: QOC1--QOC5, especially the structural jet
bound in QOC3 and the finite-scale contradiction in QOC4. The existing
NLB/FVO weighted geometry and JSR one-sided smoothing lemma are named
dependencies; their elementary portions used here were checked against
the source formulas. No all-order theorem or endpoint closure is claimed.

VERDICT: NO_GAP_FOUND.

## QA1. No hidden modulus in the barrier construction

The weighted profile supplies the structural Euclidean exponent
\(\kappa=\alpha/(1+b)>0\), with a polynomial-in-\(R\) constant.
The group-envelope value error is bounded by
\[
 K R^{2+b\kappa+\alpha\kappa/2}\epsilon^{\kappa/2}.
\]
Substituting QOC3.4 reduces this to
\[
 Kc^{\kappa/2}\tau R^{\kappa(\alpha/2-1)}\le\tau
\]
after choosing the structural constant \(c\) small. The remaining power
of \(R\) is nonpositive because \(\alpha<1\).
The same choice makes the admissible near-minimizing shifts fit inside
the fixed future margin; that margin depends only on the structural
exponent and is allowed in the constants.

For the envelope jets, the quotient cost has derivatives bounded by
polynomials in the time range \(R^b\) and the admissible shift, uniformly
over absolute velocity. Its second derivative is bounded by
\(K R^{2b+O(1)}\epsilon^{-1}\), and its first derivative has a weaker
bound. Thus
\[
 B=K\tau^{-2/\kappa}R^{4/\kappa+4b+4}
\]
is a valid common overestimate.

JSR gives
\[
 C B^{\sigma/2}(B\delta)^{1-\sigma/2}+B\delta
       \le K B\delta^{\,1-b/2}
\]
for \(\delta\le1\) and \(\sigma\in[a,b]\). With
\(\theta=1-b/2>0\) and
\(\delta=(\tau/(KB))^{1/\theta}\), this is at most \(\tau\).
Also \(B\delta\le\tau\), so mollification preserves the required value
accuracy. Differentiating the mollifier gives
\[
 \|D_v^2g\|_\infty
 \le K R^\alpha\delta^{-2}
 \le K R^{1+2p/\theta}
             \tau^{-2(1+2/\kappa)/\theta}.
\]
The stated \(P\) dominates both the \(R\) and \(\tau^{-1}\) exponents.

The velocity patch creates cross derivatives involving
\(R_{\rm cut}^{-1}\|D_vg\|\), but
\(\|D_vg\|\le K R^\alpha\delta^{-1}\). These are dominated by the
already displayed second-derivative estimate. This precision is included
in the frozen candidate. The chosen radius makes the tail patch error
\(K R^\alpha R_{\rm cut}^{-a}\le K\tau\).

Higher derivatives, transport derivatives and exterior forcing constants
can become much larger; TVA uses them only for qualitative existence of
each smooth equation. The actual local source estimate depends only on
the second velocity derivatives, value norm and the selected errors.
There is therefore no hidden derivative or modulus dependence in QOC1.

## QA2. Parameter change and the fixed-scale estimate

Differentiating \((2-\sigma)r^{-d-\sigma}\) contributes
\(1+|\log r|\). With a quadratic second-difference bound for \(r<1\)
and the whole-velocity value bound for \(r>1\), all resulting radial
integrals are uniformly finite on \([a,b]\subset(0,2)\).
QOC2.1 follows, with constants depending on both gaps from the endpoints.

TVA can use the already constructed barriers at \(\sigma_0\) with local
source bound
\[
 H_R+K\tau+K|\sigma-\sigma_0|(R/\tau)^P.
\]
Retaining the \(K\tau\) source instead of removing it by a time correction
is appropriate here: it avoids an extra value error proportional to the
long time interval \(R^{\sigma_0}\). The resulting single classical
equation still has exactly the prescribed kernel bounds.

The original cutoff error is
\[
 KR^{\alpha-\sigma}+KA^{-1}R_*^{-\sigma}.
\]
Weighted selection gives
\(A^{-1}R_*^{-\sigma}\le KM^{-1}R_*^{\alpha-\sigma}\),
and \(R_*\ge KR\), \(\alpha<\sigma\) absorb it into the first term.
No unknown exterior values are discarded.

After applying the radius-\(R\) classical estimate at \(\sigma_0\), the
tail source contributes
\[
 C_0 R^{\sigma_0-\beta}R^{\alpha-\sigma}
     =C_0R^{\alpha-\beta}R^{\sigma_0-\sigma}.
\]
The last factor is bounded under
\(|\sigma-\sigma_0|\log R\le c\). The other source terms may harmlessly
be overestimated using \(R^b\), as QOC4.3 does.

## QA3. Exponent arithmetic and endpoint scope

With
\[
 R=(KC_0)^{1/(\beta-\alpha)},\qquad
 \tau=cC_0^{-1}R^{-b-1},
\]
the parameter-error term is bounded by
\[
 K|\sigma-\sigma_0|C_0^{P+1}
                       R^{b+P(b+2)}.
\]
Hence QOC4.5 is sufficient. The proposed
\[
 Q=\lceil(b+3)(P+1)+3\rceil
\]
dominates the required exponent, since \(\beta-\alpha<1\). Increasing
the structural multiplicative constant also ensures the order-geometry
condition. The same \(Q\) dominates the final bound
\(M<KC_0R^b\). As usual, the structural \(K\) chosen in the radius is
taken larger than the constants in earlier inequalities; this avoids
reading repeated occurrences of \(K\) as a forced identical prefactor.

The guaranteed step is at most \(e^{-1/\eta}\) when the exponent loss is
\(\eta\), and \(e^{-1/\eta}\le\eta/e\). Thus the total guaranteed travel
under this particular continuation rule is limited by the spent exponent.
This is a limitation of the sufficient rule, not of the true good set.
The abstract endpoint model \(\beta(g)=g\), \(C(g)=e^{g^{-2}}\) satisfies
the displayed conservative guarantees near \(g=0\), so no closedness
claim follows from the quantitative theorem alone.
