# Fixed-policy learning costs and the copy derivative

Date: 2026-11-09 UTC. Author: /root/coefficient_potential.
Abbreviation: FCG.
Status: **exact static-channel comparison and scoped cost diagnostic**.

This answers the fixed-policy envelope question raised after SCE.
Optimization over a prior-independent class can remove derivatives
of a selected policy. A genuine risk floor and the correct native
copy derivative still have to be established separately.

## 1. A finite-count class really is prior independent

Keep SCE's static latent phase \(Z\), common coefficient labels
\(0\le q(Z,w)\le M_0\), fixed copy \(O\), and both acceptance
and rejection flags with proposal rate \(M\ge2M_0\). For a finite
mark set \(K\), let \(L=\nu(K)\).

The full, unthinned proposal history over length \(s\) is a fixed
common channel independent of the prior and the readout. It
Blackwell-dominates every readout-dependent adaptive thinning of
that history: given the full history, the readout and extra
independent uniforms, perform the desired thinning sequentially.
Discarding a proposal does not change the static latent state or
the distribution of any later full proposal.

Thus the minimum Bayes risk over all such thinnings is attained by
the full history itself. Denote it by \(Q_K(s,\tau)\). It is
concave in the tagged latent prior, since it is the Bayes risk of
one fixed common channel. The no-proposal branch has probability
\(e^{-MLs}\), independent of the latent phase and tag, so
\[
e^{-MLs}R(\tau)\le Q_K(s,\tau)\le R(\tau).
\tag{FCG1}
\]
At every positive learning time, that same branch retains the
original posterior and all its coefficient conditional means.
SCE's exact learning derivative therefore gives
\[
-\partial_sQ_K(s,\tau)
\ge e^{-MLs}\int_K\!\int P(o)G_w(o)\,do\,\nu(dw)
\ge e^{-MLs}\int_K\!\int P(o)(T_w(o))_+\,do\,\nu(dw).
\tag{FCG2}
\]
Here \(G\) includes both acceptance and rejection, whereas \(T\)
is the original same-posterior paired current with its retained
negative floor square. Every sign in FCG2 is in the favorable
direction.

This removes explicit selector derivatives. It does not remove
ordinary copy work: at fixed \(s,K\), each revealed-history colored
prior is convolved with the common copy, and its positive copy
Dirichlet contribution remains.

## 2. The exact cutoff/learning-length tradeoff

Take \(K=\{|w|>H\}\), so \(L=C_{d,\sigma}H^{-\sigma}\).
The small-current complement is the one treated by SMC. With
\[
H(\tau)=\varepsilon\tau^{1/\sigma}
                   [\log(e/\tau)]^{-p},\qquad
s(\tau)=\kappa H(\tau)^\sigma,
\]
the multiplier \(e^{MLs}\) in FCG2 is structural. But
\[
s'(\tau)=\kappa\varepsilon^\sigma
[\log(e/\tau)]^{-p\sigma}
\left[1+\frac{p\sigma}{\log(e/\tau)}\right].
\tag{FCG3}
\]
At parameters where the derivatives exist, the total chain rule is
\[
\frac{d}{d\tau}Q_{K(\tau)}(s(\tau),\tau)
=\partial_\tau^{\rm copy}Q+s'\partial_sQ+H'\partial_HQ .
\tag{FCG4}
\]
Converting FCG2 into a derivative in \(\tau\) therefore multiplies
the entire right-hand side by \(1/s'\), including the copy work
and the moving-cutoff face. A subsequent differentiated prefactor
would produce its own term as well.

Choosing instead \(s=c\tau\) keeps \(s'\) fixed, but the comparison
factor becomes
\[
\exp(MLs)=
\exp\{C c\varepsilon^{-\sigma}
                   [\log(e/\tau)]^{p\sigma}\}.
\tag{FCG5}
\]
FCG3--5 are the concrete derivative-alignment gate for this
fixed-channel optimization. Neither choice has been shown to
satisfy CRP/FPRC's full-current inequality.

## 3. An integrable deterministic mark cost cannot give a risk floor

There is a separate obstruction to replacing finite counts by an
arbitrary integrable prior-independent mark cost. Let \(c(w)\ge0\)
with \(\int c(w)\nu(dw)<\infty\), while \(\nu\) has infinite mass
at the origin. Choose increasing finite cutoffs \(K_n\) with
\(L_n=\nu(K_n)\to\infty\), and put \(s_n=L_n^{-1/2}\).

Take a latent bit \(I\) with positive risk under a positive noisy
observation, and one common static coefficient
\[
q(Z,w)=q_0\,1_{\{I(Z)=0\}}+q_1\,1_{\{I(Z)=1\}},
\qquad 0<q_0<q_1<M .
\tag{FCG6}
\]
For example \(Z\) may have two atoms and \(I\) be their
deterministic phase label. The coefficient is independent of \(w\),
bounded and increment-even. It is one function of the latent
phase, not two rows applied to the same phase.

Observe every proposal and its accept/reject flag on \(K_n\)
for duration \(s_n\). The number of proposals has mean
\(M s_nL_n=M\sqrt{L_n}\to\infty\). Conditional on \(I=i\),
the acceptance flags are independent Bernoulli variables of
parameter \(q_i/M\). The empirical acceptance fraction therefore
identifies the tag with error tending to zero. Its Bayes risk
tends to zero, even before using the original noisy observation.

On the other hand the expected total deterministic mark cost is
\[
M s_n\int_{K_n}c(w)\nu(dw)
\le M L_n^{-1/2}\int c\,d\nu\longrightarrow0.
\tag{FCG7}
\]
All experiments here have finite rates and finite histories.
No construction of an infinite-activity adaptive process is needed.
Thus any class allowing these channels cannot have a uniform
nonzero risk floor merely from a small such weighted cost.

This diagnoses the proposed *cost constraint*, not the target
equation or every possible policy optimization. A prior-dependent
Hellinger or posterior-current budget may avoid FCG7, as SCE does,
but its admissible set cannot be treated as a fixed
prior-independent class without a further argument.

Sources: SCE30d4bf1ccdd13ad233d9881c22319e839360a485;
CSM and SMC in this window; the parent's fixed-policy envelope
question. FCG supplies no full physical/copy potential.
