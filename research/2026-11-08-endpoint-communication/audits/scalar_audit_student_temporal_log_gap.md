# Audit of the Student smoothing temporal log-gap reduction

Date: 2026-11-09 UTC. Auditor: /root/scalar_endpoint.
Candidate: ../notes/student_smoothing_temporal_log_gap_and_native_faces.md,
frozen blob 4e9be74162b202664b30ab3cc0cda9405ffb64a2 (STP).

Verdict: **NO_GAP_FOUND in the stated exact temporal/native reduction.**
The normalized transport covariance in STP23 remains an unproved upper-bound obligation.

I read the complete frozen STP and its SCS input 176e26ec590b4dd831d8177e4dd8cd16b7e81a69. MAS 52b04ca379551a62d9a52c362027edb4f80258ac, the AHB/RTC/LHP native interfaces, SFC, and CBR had been read in full in the immediately preceding work. I had independently identified the same vertical-convolution transport commutator in discussion with root before STP was frozen. This prior discussion is disclosed; the signs, face limits and native estimates below were reconstructed from the frozen note.

## 1. The explicit Student kernel satisfies exactly the required hypotheses

Let \(m=(d+\sigma+2)/2\). Differentiating
\(H^{-d}(1+|w|^2/H^2)^{-m}\) \(j\) times produces a sum of polynomial numerators divided by powers of \(1+|w|^2/H^2\). Every such term is bounded by \(C_jH^{-j}\) times the original density. This verifies the four derivative orders used by SCS.

After \(w=Hz\), its stable-row ratio is
\[
 H^\sigma |z|^{d+\sigma}(1+|z|^2)^{-(d+\sigma+2)/2},
\]
which is bounded. Its first moment is \(CH\), since the tail order \(\sigma+2\) is strictly greater than one. The same kernel has finite moments of every order below \(\sigma+2\), including the sub-\(\sigma\) moments needed by the actual current cutoff. The first logarithmic derivative gives the claimed moderation for shifts of length at most \(H\).

SCS's signed-core estimate follows by placing two receiving derivatives on this kernel and integrating \(|w|^2\nu(dw)\) over \(|w|\le R\). Its \(m=1,2\) variants use the third and fourth kernel derivatives, which were just checked. The ratio bound is \(CR^{2-\sigma}H^{\sigma-2}=CB^{\sigma-2}\). Thus a large fixed \(B\), followed by the stated small structural rate constant, gives the same positive source and contraction.

No convolution semigroup or infinite divisibility of the Student kernel is required. The facts used are explicit derivatives, positivity, unit mass, evenness, a stable-row upper comparison, and the elementary Markov property of adding an independent draw.

## 2. The law and native estimates are the SCS complete law

The fixed point \(q=k+\omega h[q]/\nu\) is unchanged by replacing its smoothing kernel with the Student kernel. It remains an actual finite-channel likelihood of the already realized original TSC law, and \(q-k\) is bounded by the stated small positive even multiplier. The raw TSC drift identity is pointwise in its current physical history. The extra generator therefore consumes at most half the original strict full-curvature margin, exactly as in MAS20.

Consequently STP may use the direct native raw and clipped estimates on this \(q\) law. It does not need a likelihood comparison uniform in \(H\), and it correctly displays the nonuniform factor \(\exp(\omega^2ft)\) instead of concealing it.

The source flag has rate \((1+\omega)f\) after the likelihood tilt. The extra thinning by \(1/(1+\omega)\) in STP is necessary and is stated. Its true rate-\(f\) birth therefore has the correct weighted incoming prior. The physical law, all of its tails, the original source, and the source POSTvalues remain identified.

A single fixed \(R,H,\omega\) is used for the whole copy-horizon family. There is no missing derivative caused by selecting a different physical law at each copy horizon.

## 3. The convolved equation and the sign of the new transport term

Write \(w\) for the independent extra velocity. At fixed observed \((x,v)\),
\[
 \int (v-w)\cdot\nabla_x\rho_i(x,v-w)p_H(w)dw
               =v\cdot\nabla_xP_i-\operatorname{div}_xM_{H,i}.
\]
Substituting the exact reflected-copy equation STP6 gives the plus sign in
\[
 D P_i+v\cdot\nabla_xP_i
       =J_{q,i}*_vp_H-A L_\nu P_i
                            +\operatorname{div}_xM_{H,i}.
\]
The original physical coefficient is frozen at its genuine incoming history inside this integral. This is an identity for an incoming-row distribution, not a commutation assertion for a state-dependent operator evaluated at the receiver.

Differentiate the binary perspective in the divergence term:
\[
 \int 2B\,\operatorname{div}M_{H,1}
                     -B^2\operatorname{div}M_H
       =-2\int(M_{H,1}-BM_H)\cdot\nabla_xB.
\]
This verifies STP10 exactly. The vector \(M_{H,1}-BM_H\) is
\(P\,\operatorname{Cov}(I,W\mid O')\), including when the incoming physical measure has no density.

At positive copy horizon, the fixed copy's spatial relative score bounds \(\nabla_xB\). The total variation of \(M_H\) and \(M_{H,1}\) is at most \(CH\). Thus the new commutator is absolutely integrable on every rectangle with a positive copy floor, even at \(\sigma\le1\). This is a finite moment of the NEW kernel, not an assumed first moment of the original velocity.

The physical current cutoff is also legitimate. Original SFC local moments pay the old velocity current. Convolving it with \(p_H\) preserves its position-local integrability, and the additional \(W\) contribution has finite total first moment. Hence the added observation does not introduce an unpaid output boundary.

## 4. The smoothed residual current retains the correct latent row

The enlarged comparison prior is
\((Z_t+(0,W),I,\text{original physical history},W)\). Attach to it the original complete multiplier \(q_t\) from that retained history. Its forward distribution convolved with the copy is exactly \(J_q*_vp_H\). The copy subtraction is still \(A L_\nu P\).

Therefore the CBR static latent-row calculation applies to \(\mathcal T_q^H\). This calculation does not require the enlarged prior to evolve as a physical kinetic process with velocity \(V+W\); that missing transport is precisely the separately retained \(\mathcal W_H\).

Velocity derivatives can fall on \(p_H\) or on the joint copy. Taking the better bounds gives first and second relative scores at scale \(\max\{H,\tau^{1/\sigma}\}\). Since \(q\ge\lambda_*>A\), the negative original jump square remains favorable in CBR. Its positive-current bound is
\[
           (\mathcal T_q^H)_+/r_P
                      \le C/(H^\sigma+\tau).
\]
This is an instantaneous observation theorem with arbitrary admissible attached histories. It is not descendant score propagation. It is also distinct from SCS's pure smoothed-core tensor current \(\mathcal T_{\rm sm}\), as STP explicitly says.

## 5. Relative information, source coercivity, and all signs

Adding an independent velocity mark is a common Markov observation, so
\(\Delta=E(\rho)-E(P)=r_P-r\ge0\). Subtracting the two exact information equations gives
\[
                    D\Delta=T_q-T_q^H-\mathcal W_H.
\]
Using SCS's SAME-population source estimate then gives exactly STP14:
\[
 D\Delta+\omega(f-\kappa_{\rm sm})\Delta+\omega f R_G
 \le T_k-T_q^H-\mathcal W_H+\omega\kappa_{\rm sm}r .
\]
The source has not been added twice to the complete row.

For \(\ell=\log(r_P+\eta)-\log(r+\eta)\), direct differentiation gives
\[
 D\ell=-\frac{T_q^H+\mathcal W_H}{r_P+\eta}
                                      +\frac{T_q}{r+\eta}.
\]
This proves STP15. On a rectangle, integrating \(\partial_t-\partial_\tau\) produces the terminal-minus-initial physical faces and the lower-minus-upper copy faces, exactly STP16.

Along \(t=L-\tau\), the tangent derivative is \(-D\). Hence
\[
 \int D\ell\,d\tau
        =\ell(L-\tau_0,\tau_0)-\ell(L-H_c,H_c),
\]
which verifies STP17's endpoint signs. Its two physical times are genuinely different. The two side boundaries at constant \(L\) have zero directed flux. The diagonal formula is therefore not obtained by discarding two faces of a rectangle.

## 6. The native fine smoothing face is paid without a receiving-future law

On the actual complete \(q\) law, the clipped common field \(F\) obeys STP18. In particular its full jump-energy integral is paid, including all original and added marks.

At zero copy, \(F(t,Z_t+(0,w))\) is a legitimate bounded predictor for the enlarged observation. Thus
\[
 r_P(t,0)\le
  \mathbb E\int p_H(w)|I-F(t,Z_t+(0,w))|^2dw .
\]
Use
\[
 |I-F_{\rm rec}|^2
       \le2|I-F_{\rm in}|^2+2|F_{\rm rec}-F_{\rm in}|^2.
\]
The first term is bounded by twice the ordinary clipped error. The second is bounded, after time integration, by
\[
 C H^\sigma\int\mathbb E\int
                         q_t(w)|F_{\rm rec}-F_{\rm in}|^2\nu(dw)dt,
\]
using \(q\ge\lambda_*\) and \(p_H\le CH^\sigma\nu\).
This proves STP19 with the stated \(|J_0|+H^\sigma\) factor.

The receiver is the actual phase point displaced by the same source mark. No hypothetical postreceiver process or a pointwise receiving-curvature estimate enters this argument. The squared error is essential: the native full jump-energy budget, rather than a mere first difference or a copied refit, is exactly what pays it.

For a fixed physical time, Bayes risk converges under a common approximate-identity observation. One proof approximates a raw optimal bounded predictor in \(L^2\) by bounded continuous predictors; data processing gives the reverse inequality. No raw phase density is needed.

For the moving strip, change variables to \(t=L-\tau_0\) before taking the limit. The integrand is bounded by \(1/4\); the two endpoint slivers have length \(O(\tau_0)\). At fixed \(\alpha,\eta,H\), dominated convergence and then \(\ell\le r_P/\eta\) give STP20. After this limit, taking \(\eta=\alpha^\theta\), \(0<\theta<1\), produces \(O_H(\alpha^{1-\theta})\) on a fixed horizon. The order of limits is explicit and adequate.

## 7. Coarse pressure and the direction of the final conclusion

The complete \(q\) laws have one fixed structural upper row bound and fixed bounded initial geometry. On the physical strip \([1,2]\), each tag has a uniform amount of mass in a fixed compact phase ball. The positive fixed-horizon kinetic copy has a positive lower density on a suitable compact observed ball for all such incoming states. Integrating there gives a uniform positive coarse Bayes risk. This argument needs tightness and positivity of the fixed additive copy, not an original-law density theorem.

The fine native error is small by STP18 and approximate-identity copying. Jensen's inequality in the late-time parameter converts its integrated error bound into the averaged logarithmic pressure in STP21. The regularization \(\eta=\alpha^\theta\) controls zero-risk values.

The smoothed residual current integrates to at most
\(C\log(1+H^{-\sigma})\) by Section 4. In STP17 the coarse \(-\ell\) face is nonpositive and the fine \(\ell\) face is paid by Section 6. Therefore the lower bound on the original complete-row pressure forces the stated LOWER bound on
\[
                  \int\frac{\mathcal W_H}{r_P+\eta}.
\]
The sign in STP23 is correct. It is a necessary-pressure statement: an upper bound for that same signed transport covariance would be new work. STP does not supply such a bound by appealing to its own identity.

## 8. Audit boundary

The complete native temporal reduction is supported. Its new finite-moment observation is an exact comparison of the same actual prior; its extra transport, four faces, source refit, full tails and copied directions remain explicit.

What is not established is that \(\mathcal W_H\) is paid by native finite variation, by the full clipped jump energy, or by SCS's two source debits. Static receiving-score estimates do not imply that statement, and a transported shear requires its own jump-direction score analysis. The unrestricted Hölder target remains unresolved.

