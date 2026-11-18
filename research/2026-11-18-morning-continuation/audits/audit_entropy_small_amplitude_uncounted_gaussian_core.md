# Independent audit of the small-amplitude uncounted Gaussian channel

**Frozen item.** SUG29 v1, receiver_small_amplitude_uncounted_gaussian_core.md, Git blob `3ce4b0ffb7ba8b6c375db14e0b074b58ad4b08a3`. Reviewed against SNC29 v1 (2e5129acf719076be7fdfc176b08223a96e9a9eb), its review (6024ac0020063ddd195a7fc608b66f30b15c3809), XDE29 v2 (4234bb2df5996d237dbf5afa39ab79056f989475), CFR29 v1 (371c7be7359aa8f99ec63236c334336db43aa5de) and the target contract.

**Verdict.** NO_GAP_FOUND in the pointwise native soft-density inequality with an infinite-activity uncounted component and the stated physical rate split. The one-block fine error is valid. The multicopy fine exponent uses independent block noise as invoked in the last paragraph and imposed in SNC29, including a product Gaussian across blocks. A general positive definite terminal covariance suffices for the differential result. The numerical coarse overlap remains an independent obligation.

### Exact paired sender calculation

At a fixed point, time, latent independent displacement and original sender, use the two opposite physical marks. Put \(n=1+B\), \(\gamma=m/q\), \(a=|p\cdot w|\), \(Q=|\Gamma^{-1/2}D_s^b w|^2\), and \(g_\pm=e^{-Q/2\pm p\cdot w}\). The physical sender has the same \(q\) in the two orientations. The uncounted negative generator contributes exactly \(-mF(g_++g_--2)\) to the paired observable after division by its sending Gaussian. The original true jump increments \(b_\pm=B\Delta_\pm u\) enter through the SNC formula. Their linear compensators stay in the physical expression, and the continuous hinge term is favorable.

The constant coefficient has lower bound \(-q_{\rm hi}C\min(Q,2)\) since \(g_++g_-\ge2e^{-Q/2}\). After dividing the \(Dv\) part by \(q\), the exact paired scalar is
\[
 H=\sum_\pm g_\pm(e^{b_\pm}-\gamma)-2-b_+-b_-+2\gamma .
\]
The lower bound on \(b_\pm\) gives \(e^{b_\pm}\ge\gamma\) and hence \(H\ge-2n\). The scalar inequality \(ge^b-1-b\ge\log g\), applied to both orientations, gives \(H\ge-Q-2\gamma(\cosh a-1)\). Thus on \(a<B+2\) its negative part is bounded by \(2\min(Q,n)+2\gamma(\cosh a-1)\).

Set \(\delta=\gamma e^B\le1/8\). Keeping the actual nonnegative exponential leaves each coefficient at least \(1-\delta\) times its full physical one. For \(l_\pm=-Q/2\pm p\cdot w+\log(1-\delta)\), minimize \(e^{l+b}-1-b\) on \(b\le B\). The minimum is \(l+\varphi((-l-B)_+)\), \(\varphi(t)=e^{-t}-1+t\ge(t-1)_+\). Using the more negative \(l\) and dropping \(2\gamma\) gives \(H\ge-Q+2\log(1-\delta)+(a-B-1)_+\). For \(a\ge B+2\), this is at least \(1/2-Q\). Combining again with \(-2n\) retains a fixed positive fraction on \(B+2\le a\le B+3\) and costs at most \(C\min(Q,n)\) throughout the high-score region. Constants can be chosen independent of the unbounded Gaussian score.

### Exact annulus balance and the stable limit

For \(p\ne0\), rotating the increment coordinates and integrating the transverse variables gives the one-dimensional marginal \(c_{d,\sigma}|p|^\sigma |t|^{-1-\sigma}dt\) on functions vanishing suitably at zero. Thus the high-score unit annulus contributes at least \(c q_{\rm lo}|p|^\sigma n^{-1-\sigma}\). The adverse low-score integral is bounded by \(C m_{\max}|p|^\sigma e^B n^{-1-\sigma}\). To verify the latter bound, use \(\cosh t-1=O(t^2)\) at zero and an endpoint interval \([(B+2)/2,B+2]\) where \(t^{-1-\sigma}\lesssim n^{-1-\sigma}\). The intermediate interval above one contributes \(O(e^{(B+2)/2})\), which is \(O(e^B n^{-1-\sigma})\); bounded \(B\) is uniform. Choosing the amplitude constant in \(m_{\max}\le c_{d,\sigma} q_{\rm lo}e^{-B}\) small enough absorbs the entire low-score contribution. When \(p=0\) both integrals vanish. The remaining radial integral is
\[
 \int_0^\infty\min(\kappa_s^2r^2,n)r^{-1-\sigma}dr
 =\kappa_s^\sigma n^{1-\sigma/2}\left((2-\sigma)^{-1}+\sigma^{-1}\right).
\]
The sender coefficient \(Dv\) is independent of the mark and can be kept throughout the cancellation. Adding the constant term replaces \(Dv\) by the genuine total \(F=C+Dv\) in the lower bound.

A truncated physical mark annulus can cut across the score annulus. One must pass to the full mark integral before invoking its full positive compensation. A uniform bound on the integral of the negative part over every truncated annulus is
\[
 Cq_{\rm hi}\kappa_s^\sigma n^{1-\sigma/2}
   +C m_{\max}|p|^\sigma e^B n^{-1-\sigma}.
\]
At a fixed latent center the score has the form \(p=(D_s^b)^T\Gamma^{-1}(y-\xi)\). Thus \(|p|\le\kappa_s|\Gamma^{-1/2}(y-\xi)|\). Multiplying by the true Gaussian gives a bounded function uniformly in \(\xi\) and \(y\) on each fixed positive time strip for the chosen \(\Gamma\). Integration in \(y\) gives its finite Gaussian moment. The counts remain disjoint unnormalized probabilities summing to one, and \(0\le Dv\le F\le1\). This justifies Fubini on the negative part and Fatou on the positive part after sending annuli to their endpoints in the actual sender and displacement mixture. The compensated product formula is legitimate on the stopped bracket: the exponential remainder at small marks costs \(C_B|\Delta u|^2\), the Gaussian remainder costs \(C_\Gamma |w|^2\), and the cross term is controlled by their product and Cauchy–Schwarz. Large physical marks have finite intensity. This yields the claimed pointwise lower time-measure bound with \(kq_{\rm hi}\kappa_s^\sigma(1+B)^{1-\sigma/2}Y_j\). At no stage is the integral of the uncounted small-mark rate alone needed.

### Combined channels and endpoints

For a further finite counted multiplier take a single \(\rho\) with \(m_{c,\max}<\rho q_{\rm lo}\). In the unaltered actual physical jump integrand give the fraction \(\rho q\) to the SNC finite counted reservation. Its explicit incoming term pays \(m_c\tau_wY_{j-1}\), using the original receiver's \(F_l'\ge F_{l-1}\). The rest retains SNC's logarithmic residual with its \(C_\rho\int m_c\,d\nu\) charge. Give \((1-\rho)q\) to the preceding Gaussian argument with amplitude at most \(c_{d,\sigma}(1-\rho)q_{\rm lo}e^{-B}\). This is a linear split of one physical current with the original jump increments. The favorable hinge measure is included once. Overlap of the deterministic multiplier supports is permitted because the two independent auxiliary generators carry different count indices.

For an own-color anchor with \(E(1-u_0)\le a_0\), submartingality and \(0\le u_s\le1\) imply \(P(u_s=0)\le a_0\) at a fixed later time. Conditional on a bad source its soft success has independent probability \(e^{-B}\), so the real joint success and wrong mass is at most \(p+a_0e^{-B}\) if good sources have error at most \(p\). For independent block observations and independently sampled Bernoulli trials, a wrong majority with at most \(q-1\) failures requires \(\ell=k-q+1-\lfloor k/2\rfloor>0\) successful wrong blocks. The subset union gives the stated binomial power. With finite virtual counts this bounds the smaller selected event before any conditioning on the counts. A correlated full-phase Gaussian can give strongly correlated errors even with independent original paths, so the product-noise premise in this last step is substantive. The true coarse mass, terminal covariance, small uncounted amplitude and time-integrated charge must still be compatible before this auxiliary law can imply the target.
