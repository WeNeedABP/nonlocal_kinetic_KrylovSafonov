# Small uncounted moving intensity in the soft physical Gaussian comparison

18 November 2026. SUG29 v2, an extension of SNC29 v1, submitted for independent review. The additional moving observer may have infinite small-mark activity. It can have a maximum amplitude of order \(e^{-B}\) without changing the structural Gaussian-clock power in SNC29 (3). The calculation uses a fixed terminal Gaussian in free coordinates and the original bounded soft gate.

Write \(0<\sigma<2\), \(\nu(dw)=|w|^{-d-\sigma}dw\), and \(D_s^b w=(-sw,w)\) in slot \(b\) of the free phase. Let \(\Gamma>0\) be the fixed terminal covariance and let \(\kappa_s=\max_b\|\Gamma^{-1/2}D_s^b\|_{\rm op}\). At time \(s<T\) the original \(k\)-tuple is weighted by \(F_j\), the probability of fewer than \(j\) failures among independent Bernoulli trials with the original current success probabilities \(v_b\), conditional on that tuple. The observed subdensity is its convolution with the actual independent future additive mark displacement and the terminal Gaussian. If a further counted channel is present, use \(Y_j=\sum_{n\ge0}G_n*y_{j-n}\), with \(y_l\) the physical law weighted by \(F_l\), \(y_l=0\) for \(l\le0\), and \(G_n\) the full displacement plus Gaussian restricted to exactly \(n\) counted future marks. All physical copies have one common immutable original bit.

Use SNC29's original \(F=C+Dv\) in a given physical block, with \(C,D\ge0,\,v=e^{-B(1-u)}\), \(B>0\), and \(b_\pm=B\Delta_\pm u\in[-B,B]\) for the two real receiving marks. Let \(m_s(w)\) be an uncounted deterministic even reference multiplier at that mark with
\[
 0\le m_s(w)\le c_{d,\sigma}q_{\rm lo}e^{-B}.
\]
For example it may have a positive lower bound on a ball about zero and therefore \(\int m_s\,d\nu=\infty\). Its original same-index derivative at the moving lower horizon is the negative compensated translation generator with multiplier \(m_s\). The physical sender rate is even with \(q_{\rm lo}\le q(w)\le q_{\rm hi}\). Condition on the latent displacement of all other independent kernel components when computing this linear current. Any further moving component keeps its own derivative. The remaining observation factor is a Gaussian \(\phi_\Gamma\) at its genuine center. At a given latent Gaussian shift and physical sender write \(g_\pm=\phi_{\rm rec,\pm}/\phi_{\rm send}=\exp[-Q/2\pm U]\), \(U=p\cdot w\), \(Q=w^\top A w\le\kappa_s^2|w|^2\). The score \(p\) can be arbitrarily large. Put \(n=1+B\), \(\gamma(w)=m_s(w)/q(w)\), and \(\delta(w)=\gamma(w)e^B\). Choose \(c_{d,\sigma}\le1/8\).

For the mark-independent gate coefficient \(C\) the combined paired rate is \((q-m_s)C(g_++g_--2)\), bounded below by \(-Cq_{\rm hi}\min(Q,2)\). Constants denoted by \(C_{d,\sigma}\) below are structural. For the \(Dv\) term the combined paired integrand divided by \(q\) is
\[
 H(w)=\sum_{\pm}(g_\pm e^{b_\pm}-1-b_\pm)-\gamma(w)(g_++g_--2).
\]
This combines the actual whole marked gradient for the soft gate and the literal same-index uncounted subtraction before estimation. Since \(e^{b_\pm}\ge e^{-B}\ge\gamma\), \(H\ge-2n\) everywhere. Also \(a e^b-1-b\ge\log a\), so \(H\ge-Q-2\gamma(\cosh U-1)\). For \(|U|<B+2\) this implies \(H\ge-2\min(Q,n)-2\gamma(\cosh U-1)\).

For \(|U|\ge B+2\) use \(g_\pm(e^{b_\pm}-\gamma)\ge(1-\delta)g_\pm e^{b_\pm}\). For real \(a\) and \(b\le B\) the exact scalar minimum of \(e^{a+b}-1-b\) is \(a+\varphi((-a-B)_+)\), with \(\varphi(t)=e^{-t}-1+t\ge(t-1)_+\). Take \(a_\pm=-Q/2\pm U+\log(1-\delta)\). Adding these bounds and using the more negative \(a_\pm\) gives
\[
 H\ge -Q+2\log(1-\delta)+(|U|-B-1)_+\ \ge\ -Q+1/2 .
\]
Together with \(H\ge-2n\), this gives a uniform positive constant, less the cost \(C\min(Q,n)\), on \(B+2\le|U|\le B+3\), and no extra negative cost outside that annulus at large score.

Putting the two ranges together, and adjusting fixed constants,
\[
 qH(w)\ge c q_{\rm lo}1_{\{B+2\le |p\cdot w|\le B+3\}}
      -Cq_{\rm hi}\min(\kappa_s^2|w|^2,n)
      -2m_{\max}(\cosh(p\cdot w)-1)1_{\{|p\cdot w|<B+2\}} .
\]
The projection of \(|w|^{-d-\sigma}dw\) onto the score axis contributes \(C_{d,\sigma}|p|^\sigma |t|^{-1-\sigma}dt\) for \(p\ne0\). The annular integral is at least \(c_{d,\sigma}|p|^\sigma n^{-1-\sigma}\). The negative low-score integral is at most \(C_{d,\sigma} m_{\max}|p|^\sigma e^B n^{-1-\sigma}\). Indeed \(\int_0^{B+2}(\cosh u-1)u^{-1-\sigma}du\le C_\sigma e^B(1+B)^{-1-\sigma}\), since the bounded part is integrable at zero for \(\sigma<2\), and at large \(B\) the range \([(B+2)/2,B+2]\) has the stated bound by the exponential terminal layer while the preceding range is exponentially smaller. Choose \(c_{d,\sigma}\) in the intensity bound so that the true positive score annulus absorbs this full negative integral. If \(p=0\), both vanish. Remaining polar integration is exactly \(C_{d,\sigma}\kappa_s^\sigma n^{1-\sigma/2}\). This proves a score-uniform lower bound on the full integrated \(qH\) for the original paired mark flux.

Multiply by the original \(Dv\), which is constant as the physical mark varies at this sender, and add the constant-gate term. The genuine continuous hinge contribution is nonnegative. Integrating senders and the Gaussian mixture components retains the factor \(Y_j\) with the same normalized full-phase fixed Gaussian. On compact time strips one may first use stable annuli in the weak stochastic formula. Equivalently take the paired true full Gaussian and feature generator at each sender, where all terms are defined by compensation and the stopped bracket. Pointwise passage uses positive and negative score terms together. To justify exchange of the annular limit and the sender/noise integral, before discarding the score use the integrable majorant \(C[\kappa_s^\sigma n^{1-\sigma/2}+m_{\max}|p|^\sigma e^B n^{-1-\sigma}]\) for the integrated negative part multiplied by the Gaussian. The Gaussian times a fixed power of its normalized score is uniformly bounded. Its integral over phase is the corresponding finite Gaussian moment. The prescribed actual \(F\) and \(Dv\) are bounded. Standard localization on the original stopped bracket as in XDE29 and the independent characteristic equation handle the remaining compensated terms. In particular no unweighted integral of the infinite small-mark rate is introduced.

For the genuinely uncounted moving core alone this yields
\[
 d_sY_j(s,z)\ \ge\ -C k\,q_{\rm hi}\,\kappa_s^\sigma(1+B)^{1-\sigma/2}
 Y_j(s,z)\,ds .
\]
For an additional disjoint or overlapping finite-mean counted channel with multiplier \(m_c\) satisfying \(m_{c,\max}<q_{\rm lo}\), choose \(\rho\in(m_{c,\max}/q_{\rm lo},1)\), assign rate \(\rho q\) of the true physical generator to SNC's finite-count incoming reservation, and assign the remaining \((1-\rho)q\) to the present estimate. Both estimates hold for every physical Gaussian component of the augmented density. The finite counted part also admits SNC29's original mixture proof. The condition on the uncounted amplitude then uses \((1-\rho)q_{\rm lo}\). The finite paid price retains its own \(\sum_d\int m_{c,d}\,d\nu\). Only split the physical generator once.

For the following fine-face assertion, assume the full observation noises are sampled independently per block conditional on the common bit and the original paths, including a block-product terminal Gaussian as in SNC29. The pointwise measure inequality above permits any fixed positive definite terminal covariance. At a fixed fine physical time the stopped submartingale also gives a sharper honest error factor than the coarser bound in SNC29 (4). If the own-color anchor has \(E(1-u_0)\le a_0\), then \(P(u_s=0)\le E(1-u_s)\le a_0\). On this event a soft success has probability \(e^{-B}\). On \(u_s>0\) the declared honest decoder error is at most \(p\). A fixed block's genuine joint soft-success/wrong mass is therefore at most \(p+a_0e^{-B}\). Since the coordinates are independent conditional on the original bit before any soft cardinality or virtual-count selection, the same majority proof gives \(\binom{k}{\ell}(p+a_0e^{-B})^\ell\) for \(\ell=k-q+1-\lfloor k/2\rfloor>0\). The probabilities are subprobability masses in the actual experiment.

The amplitude scale permits a real uncounted coarse-transport channel. Its actual coarse overlap for the given anchors, the small terminal Gaussian, and all parameter dependencies must still beat the observed fine face before any conclusion for the original PDE would follow.

SNC29 v1 **2e5129acf719076be7fdfc176b08223a96e9a9eb** and its independent review **6024ac0020063ddd195a7fc608b66f30b15c3809** provide the soft cardinality current. XDE29 v2 **4234bb2df5996d237dbf5afa39ab79056f989475** and review **71df9e8fed2a6d18daea7f15ddf7ca266c6b4d94** provide the bounded-increment scalar envelope. CFR29 v1 **371c7be7359aa8f99ec63236c334336db43aa5de** provides the counted-neighbor identity. SUG29 is a new proof by the receiver reviewer and is submitted for a distinct independent audit.
