# Independent whole-proof audit of Pairing opposite translations

**Verdict — NO_GAP_FOUND.** The addendum proves the uniform interior Euclidean Hölder bound under the sufficient condition \(s(6\Lambda/\lambda-5)\le4\), including equality. This leaves other contrasts undecided by the addendum. It gives no necessity statement or unrestricted resolution.

## Scope and provenance

I received a fresh-context assignment to test the entire addendum and verifier adversarially. I used the packet for the target and dependency list, read the addendum and covariance source throughout, and checked the hypotheses and conclusion of the overlap implication. I treated the covariance lemmas and their stated dependencies as available, with a separate check of their applicability to the changed parameter range. This is not a fresh proof of the imported overlap theorem. I used no previous auditor's argument or verdict. I compared my own exact coefficient expansion to the supplied computation.

The following Git blob IDs were checked on the supplied files, with paths relative to the explicit research directory unless otherwise indicated.

| File | Git blob |
| --- | --- |
| proof/pairing.tex | `68effa225ebdb986dab1d1876d67c7fbceef3fa4` |
| code/verify_pairing.py | `fdc23f9e5a5b131543c158c281952738aa06b741` |
| code/pairing_result.txt | `5fc4310b6fc23c70175d1351d67d8d8f763f229a` |
| proof/covariance.tex | `ad71c79f6a7d9f51d3033fca6318699820d52a4b` |
| ../2026-12-13-characterization/proof/overlap.tex | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |
| audit_packet.md | `b54bdbde65c1482de6d2a91b772dc62433b0a0a8` |
| work/gates/launch_message.txt in the workspace | `524f80602f92cc3a7529e4dff5a6d3a849de0c50` |

The marked target blocks in the launch copy, the packet and the workspace's work/gates/docs/research/TARGET.md agree byte for byte. The addendum and verifier SHA-256 values are respectively `71720e33a1ef905c19bfe5f181b65b2266d0d288c45242b3d96e43a05e1ba6a9` and `e08d61b1070f3e0418a4dc26b73ee02bb3a54eadb749d75a9275ac0be32fa4ec`. The packet predates the pairing addition. I used the specifically assigned pairing blobs. The threshold theorem is unnecessary for the sufficient condition.

## Attempts to break the estimates

1. **Choice of contact and normalization.** For each fixed rule and initial law, the covariance maximum is attained. The velocity-width perturbation multiplies the determinant by \(1+y\) and the spectral weight by \(e^{-yU}\), for \(y>-1\). Hence the comparison with \((1+y)^{-k}\) and equality of the first moments hold for the normalized, nonnegative time-phase function \(m\). The Fourier multiplier of the two-sided increment is \(\cos(w\cdot\eta)-1\). Its mean and mean square give the stated \(-l\) and \(2l-l(4y)/2\). These are identities for the joint clock and phase norm. They require neither separate normalization at each time nor independence of the rule from the state.

2. **Pairing inequality, lines 96–105.** At fixed mark, the triangle inequality gives an upper bound for \(\int m|D|\) by half the sum of two weighted first differences. Changing variables in the negative-mark term gives \(\frac12\int (m+\tau_wm)|\tau_wm-m|\). Nonnegativity of \(m\) is essential here. Applying Cauchy–Schwarz jointly over all variables gives \(\frac12\sqrt{(2+2H)(2-2H)}\). The identity \(2P+l=\mathbb E\int m|D|\) and \(\sqrt{1-t}\le1-t/2\) with \(t=H^2\) imply \(4P\le2H-H^2\). This changes variables only in the unweighted translate estimate, with no exchange of sender and receiver in the kernel.

3. **Both improvements to the tangent, lines 107–129.** Young's inequality works for any positive \(a\). The covariance small-mark proof gives \(\mathbb E\int m|D|\le\rho_0\sqrt A+14y^2\) independently of \(a\). Completing the square leaves at least \((1-\rho_0^2)/a-28y^2\). Since \(\pi>3\), \(1-\rho_0^2>1/9\), and \(1/[9(b+ch)]-28h>0.071>0.07\). For \(y\ge T\), \(A\ge7/10>25/36\) makes \(a A+a^{-1}\) increasing for \(a\ge6/5\). At \(a=c\), subtracting the paired upper bound for \(4P\) gives
   \[
   19/30-2cH+H^2+(c/2)H(4y).
   \]
   Replacing \(H=h_y-\delta(y)\) gains \((2c-2h_y)\delta+\delta^2\ge(2c-2)\delta\), whereas the \(4y\) term loses \(c\delta(4y)/2\). The comparison \(h_{4y}\ge4^{-k}h_y\ge0.707h_y\) holds throughout the allowed \(k\) interval. The residual quadratic has derivative at most \(-1.9758+0.8<0\) up to \(y^{-k}\le2/5\), giving the claimed lower bound. The two improvement intervals are disjoint.

4. **Integration and the scale error, lines 133–175.** Near zero \(l=O(y)\), \(A=O(y^2)\) by the second moment, and all terms used in the tangent are integrable against \(d\nu\). At infinity the bounded terms are integrable. The comparison of the \((1+s)\)-moments follows by integrating the compensated exponentials with identical linear terms. Thus \(b\int A\,d\nu/y\le3(4^s-1)(k+s)B_0/(1+s)\). Also \(\int (cA-2l)\,d\nu=(2c-2-c4^s/2)I\) and substitution in the reciprocal term gives \(c^{-1}(c/b)^s B_0 E_0\). Expanding \(I=B_0+\int\delta\,d\nu\), then subtracting the large-mark correction, leaves exactly
   \[
   (2c-2)\int_0^T\delta\,d\nu-\tfrac c2 4^s\int_0^{4T}\delta\,d\nu\le0.
   \]
   The factor is \(4^s\), and the upper endpoint of the second retained integral is \(4T\). There is no assumption that \(\delta(4y)\le\delta(y)\). For the three powers in the tail the integrals are \(T^{-s}(2/5)^j/(s+jk)\). The middle coefficient after division by \(B_0E_0\) uses \(c(2-0.707/2)(2/5)=9879/12500\). The small-mark integral gives exactly \(T_0\). These calculations yield the stated cost.

5. **Analytic majorants, lines 189–221.** The product for \(E_0\) has factors \(1-sk/[(j+s)(j+k)]\). At \(k=1/w\), the first four fractions are \(s/f_j\). The omitted sum is at least \(sk\sum_{n\ge6} n^{-2}\ge sk/6\), giving the stated upper bound. I checked all four logarithm inequalities by rational series through degree 21 in \(t=1/3,1/9\), with tail at most \(2t^{23}/[23(1-t^2)]\). The first exponential's tail multiplier is at most \((1-1.3863/10)^{-1}<6/5\). The negative exponential has an upper fourth-order Taylor truncation. Both lower exponential bases are positive. Differentiating \(F\) gives \(-0.79032/(1+u)^2+0.32/(2+u)^2<0\), and its limit is positive. The sign switch of \(1-5s^2/3\) is harmless because \(H_0\ge0\). The reflected sine bound for small \(s\) gives \(\mathrm{sinc}(1-s)\ge s\ge s^2(3-2s)\) up to \(1/2\). Above \(1/2\), \(1+2s\ge5/3\) gives the other branch. At \(k_0\) the coefficient of \(4^s\) is at least \(3/4-3/5>0\). For \(s\le1/4\), \((1-0.2231/4)/c>19/30+0.07\). For larger \(s\), \(M_*\ge2/3>F(1)+0.07\). This validates replacing \(E_0\) by its upper bound after the other substitutions.

## Exact certificate and independent reproduction

The verifier implements the stated polynomial, including the coefficient \(24\), the factor \(4-s\), and all four Euler factors. Its calls use Fraction arguments, so the divisions in the evaluation and interpolation are exact. The recurrence adds the Newton term \(\Delta^i v_0\,X(X-1)\cdots(X-i+1)/i!\). The update of the basis multiplies by \(X-i\). At every interpolation node all denominators are positive. Running `python3 -B code/verify_pairing.py` under Python 3.9.6 reproduced the recorded output.

I also used independent rational polynomial convolution, without the verifier's interpolation or evaluation routine. For reproducibility put \(A=w(1+s)\), \(L=(1+u)(2+u)\), \(q=4-s\), \(E=6w(1+u)\prod_{j=1}^4(f_j-s)\) and \(H_n=L H_*\), expanding \(L F(u)\) first. I expanded
\[
24s A d_0 L + (-2/5+3P_*/5) A d_0 L q
-3(P_*-1)(1+u)d_0 L q
-AqE\left[L(M_*-T_*)-H_n\right].
\]
The highest possible degree is \(2+1+11+70=84\) from the last term. The actual degree was 84. From the ordinary coefficients \(a_i\) I obtained \(c_j=\sum_{i\le j}a_i\binom{100-i}{j-i}\). The constant is zero, \(c_1=371831328/25\), and all 100 nonconstant coefficients are positive. The newline-terminated rational coefficient list has SHA-256 `582d8bb038c35518ce80af5ac05464cf175615c2476c486aec4ebd33f5a6ec9c`, matching the supplied calculation. Since the cleared factors are positive and \(X=s/(1-s)>0\), this proves strict positivity on the entire open interval.

## Transfer to the target

The endpoint \(k_0\) is used only to compare continuous scalar expressions. For each fixed \(s\), choose \(0<k<k_0\) sufficiently close, then a margin \(0<\varepsilon_s<6s/(4-s)\). Since \(I\ge B_0>0\), the cost gives \(\int P\,d\nu\le(6s/(4-s)-\varepsilon_s)I\) uniformly at every maximizing covariance. The sign estimate of covariance Section 3 then has strictly positive dissipation factor
\[
1-(R-1)\big(6s/(4-s)-\varepsilon_s\big)>0.
\]
This holds at the new upper ratio and also at \(R=1\). Neither the old scalar certificate nor the old contrast restriction is used again. Choosing \(2N>d(p+1)/\sigma+2\) remains possible. The vanishing shear derivative and the weighted time bound give a uniform bound on \(r_v\) at the selected maxima. The exclusion of degenerating covariances uses the all-shape absolute jump bound and \(2k<1\). Projection uses \(\gamma=2k(p+1)<1\), so the frequency gain \((1-\gamma)/2\) is strictly positive. Rescaled annular rules retain the same ellipticity and increment evenness. The compactness and positive-limit arguments therefore apply uniformly, including the two launches at rest required by the overlap test.

The annular class contains the binary rules in the overlap theorem. The observation includes the independent uniform time on \([1,2]\) and the position at that time under a common rule. Uniformly positive overlap yields the estimate for the original measurable multipliers \(|w|^{d+2s}K(t,x,v,v+w)\), with the inherited interior classical convention and the stated full velocity tails. No source–receiver symmetry or regularity of the multiplier was inserted. The ratio gain \((1-s)/(6s)\) and all three illustrative cutoffs agree with the theorem.
