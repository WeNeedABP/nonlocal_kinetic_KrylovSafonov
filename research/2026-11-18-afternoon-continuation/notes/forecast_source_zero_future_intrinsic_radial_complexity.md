# SFI30 — Source-zero future fields with intrinsic selected-law radial complexity

**18 November 2026, v3. Status: complete auxiliary theorem; independent
audit requested.**

This combines the exact homogeneous future construction of VHC,
the radial-column argument of HSX/SAR, and the actual target-time
marked separation lemma RSP. The ORIGINAL equation has source zero
on the whole strip. The selected row is the saved smooth CPB selector
with its actual time profile. On one genuine evolved law, EVERY
bounded angular-plus-Hilbert representation has an actual radial
remainder budget growing with the number of columns.

The fields have only one positive near-constant height. They have
no separated normalized anchors and no complementary two-color
occupation. This is an obstruction to deriving that particular
intrinsic coefficient budget from the listed one-color hypotheses,
not a counterexample to the unrestricted Holder target.

Sources: VHC30 v4 de5789506a5626b469f09ccf44da39394e3f965b;
HSX30 c6898e71fe80970d1a7b543641127421af7fdae3;
SAR30 8cc1992a150418414842b15addabd6b91b76966a and independent
audit f043a1878656cd565cda9e1b0a2abd7c08f66eb0;
RSP30 v3 3981eb7e5e3cf4273c845b1ce9ba6d405eae1881;
PMG30 v2 9fee6962ccaf2e9264a0d6c44c5f846420d67a7e;
VHC30 prior-variant audit 2e2501b04b177c39c429fc3f5e0033cbc2b4b0c8;
GMR30 fe2c365ba0b30b0a3c7dbbf0ee457f969ed67447.
The target-time Gram/nuclear argument was developed jointly with
/root/repository_identity; /root/communication supplies RSP's
exact actual-mark input. /root identified the correct CPB time
profile and the high-mode derivative summation check.
Version 1 is preserved as b8ba0625d976598ec81c75a10d56182598c2826a.
Version 2 is preserved as 2ee67a41ec2b43a6f49b7941942b8e35a7b66b5f.
It used tanh with the correct time profile, a valid selector variant,
but incorrectly called that smoothing function the saved CPB selector.
This version uses the EXACT CPB1 function from CPB v2,
blob 9c264371414cff9e6206dfe9c9abb6c36147c00d:
\[
 \psi(s)=s/\sqrt{1+s^2}.
\]
It is odd, increasing, and 1-Lipschitz, satisfies
\(s\psi(s)\ge |s|-1\), and has positive derivative
\((1+s^2)^{-3/2}\) on every fixed bounded interval.
For \(\tau=31/32\), saturation \(\psi(S)\ge\tau\) holds when
\(S\ge\tau/\sqrt{1-\tau^2}\); enlarge the structural \(C_*\)
accordingly. These are every property of the smoothing function used
below. No exponential saturation rate is used. All theorem estimates
and quantifiers persist with structural constants; the actual selected
law is now exactly the saved CPB law. The unchanged inverse construction,
frequency rescaling, and actual-mark Gram proof retain their earlier audits.

## 1. The exact theorem and its quantifiers

Fix \(d=1\), \(0<\sigma<2\), and \(0<\lambda<\Lambda\).
There are fixed \(T_0>0\), \(G>0\), and constants independent of
\(N,\alpha\), such that for every finite \(N\) and all sufficiently
small \(\alpha>0\), the construction below gives:

* a smooth bounded classical field \(H_N(t,v)\), independent of \(x\);
* an ORIGINAL smooth scalar row \(k_N(t,v)\in[\lambda,\Lambda]\);
* the exact homogeneous original equation
  \((T+k_NL_\sigma)H_N=0\) on \(0\le t\le1\), for every \(v\);
* a positive near-constant height \(G\alpha/2\le H_N\le2G\alpha<1/4\);
* its actual selected row
\[
 q_N(t,v,w)=m-\frac{\Lambda}{2}
   \psi\left(\frac{\delta_w^2H_N(t,v)}
        {\varepsilon(t)r_0(w)}\right),\qquad
 m=(\lambda+\Lambda)/2,\quad
 \varepsilon(t)=\frac{\alpha^2}{(1+t)^2},\quad
 r_0(w)=\min(w^2,1);                                      \tag{1}
\]
* one conservative actual Euclidean kinetic law for (1), starting
  at \(X_0=V_0=0\), with \(X'=V\), the original even full mark line,
  and no additional velocity drift;
* the deterministic source correction
  \(\widehat H_N=H_N-C_{\rm reg}\alpha^2t\), whose exact actual
  drift is \((T+L_{q_N})\widehat H_N=-K_N\), where
\[
 K_N\ge\frac{\lambda}{4}A_{H_N}\ge0,\qquad
 |TH_N|+A_{H_N}+K_N\le C\alpha^2                         \tag{2}
\]
  everywhere, uniformly in \(N\).

There are \(N\) disjoint positive mark bands
\(I_j=[1/n_j,2/n_j]\), with fixed logarithmic width \(\log2\).
Let \({\cal I}=[T_0/2,T_0]\).
Every actual representation
\[
 q_N(t,V_{t-},w)=d(t,w)+A_t+
       \langle b(t,w),a_t\rangle+r_t(w)                  \tag{3}
\]
holding for \(dt\,d\mathbb P\,\nu_\sigma(dw)\)-almost every positive
mark, with deterministic band-integrable \(d,b\), an arbitrary scalar
radius-independent \(A_t\), and a separable Hilbert feature satisfying
\(\|b(t,w)\|\le B\), \(\|a_t\|\le R\), obeys
\[
 (BR)^2+
 \frac1{|{\cal I}|}\mathbb E\int_{\cal I}\!
       \int_{\cup_{j=1}^N I_j}|r_t(w)|^2\,\frac{dw}{w}\,dt
                          \ge cN-C.                    \tag{4}
\]
The feature and the remainder may depend on the entire original
predictable history. No phase-density, invariant-law, or phase-only
factorization hypothesis is made. The constants in (4) do not depend
on the Hilbert dimension or on the proposed representation.

For bounded remainder labels, the actual GMR and GMI norms and the
deterministic GHR envelope norm dominate the error term in (4).
Thus no structural joint feature/remainder budget follows from the
entire-strip source-zero equation, one near-constant positive height,
and its small actual native work alone.

## 2. Supported periodic inverses and the source-zero field

Use \(L_\sigma f=\frac12\int\delta_w^2f\,|w|^{-1-\sigma}dw\),
with \(L_\sigma\cos(nv)=-c_\sigma n^\sigma\cos(nv)\).
Choose a fixed smooth \(2\pi\)-periodic cutoff \(\chi\), supported
where \(\cos v\ge1/2\), equal to one on an open interval \(J_+\)
around zero. Fix a smaller open interval \(J\) whose closure lies
inside \(J_+\), still containing zero.

As in VHC, define
\[
 a_n=\frac{\int\chi(v)\cos(nv)\,dv}{\int\chi(v)\,dv},\qquad
 f_n(v)=\chi(v)[\cos(nv)-a_n],
\]
\[
 L_\sigma h_n=n^{\sigma-2}f_n,\qquad \int h_n=0 .           \tag{5}
\]
The periodic Fourier inverse gives, for \(0\le r\le3\),
\[
 \left\|\partial_v^r\left[
 h_n+c_\sigma^{-1}n^{-2}\chi(v)\cos(nv)\right]\right\|_\infty
                  \le C_r n^{r-3}.                     \tag{6}
\]
The proof in VHC extends to \(r=3\) by the same weighted Fourier
summation: the near-band multiplier difference costs
\(n^{r-3}|k\mp n|\), and the far-band coefficients decay arbitrarily
fast. In particular,
\[
 \|h_n\|_\infty\le Cn^{-2},\quad
 \|h_n'\|_\infty\le Cn^{-1},\quad
 \|h_n'''\|_\infty\le Cn,\quad
 A_{h_n}\le Cn^{\sigma-2}.                               \tag{7}
\]

Fix \(K\ge100\), \(c_j=C_*K^{j-1}\), and an integer base
frequency \(n_*=n_1\). Successive integer ratios \(n_j/n_{j-1}\)
will be at least a fixed large \(L_0\), with
\[
 K/L_0\le1/2,\quad K/L_0^2\le1/1000,\quad
 K/L_0^{2-\sigma}\le1/2.                                 \tag{8}
\]
They will be increased recursively in Section 5. Such increases
only improve the estimates below.

Write
\[
 F_N(v)=\sum_{j=1}^Nc_j n_j^{\sigma-2}f_{n_j}(v),\qquad
 H_N(t,v)=G\alpha+\alpha^2\left[e^{mc_\sigma t}\cos v+
                                      \sum_{j=1}^Nc_jh_{n_j}(v)\right].
                                                               \tag{9}
\]
The forcing \(F_N\) is supported away from the zeros of \(\cos v\).
Equations (7)–(8) give uniformly in \(N\)
\[
 \|F_N\|_\infty\le C C_*n_*^{\sigma-2},\quad
 \left\|\sum_jc_jh_{n_j}\right\|_\infty\le C C_*n_*^{-2},\quad
 \sum_jc_j/n_j\le C C_*/n_* .                            \tag{10}
\]
Choose \(n_*\) sufficiently large, once \(C_*\) is fixed, and put
\[
 k_N(t,v)=
 \frac{m}{1-F_N(v)/(c_\sigma e^{mc_\sigma t}\cos v)} .       \tag{11}
\]
The quotient is zero off its support. It is smooth globally and
\(\lambda\le k_N\le\Lambda\), uniformly in \(N\).
Direct substitution proves the SOURCE-ZERO equation in Section 1.
The height, material derivative, and full stable curvature obey
the stated bounds.

The original row (11) is even independent of mark radius. It can
be made uniformly as close to \(m\) as desired by increasing \(n_*\).
This observation concerns the original row, not the full-contrast
selected row (1).

## 3. Exact CPB time profile, full clock, and original law

The prescribed row (1) lies in
\([\ell,U]=[\lambda/2,\Lambda+\lambda/2]\). Its native comparison
with the ORIGINAL row (11) is
\[
 (T+L_{q_N})H_N
 =\frac12\int\delta_w^2H_N
    \left[m-k_N-\frac{\Lambda}{2}\psi
                 \left(\frac{\delta_w^2H_N}{\varepsilon(t)r_0(w)}\right)
    \right]\nu_\sigma(dw)
 \le-\frac{\lambda}{4}A_{H_N}+C_{\rm reg}\alpha^2 .        \tag{12}
\]
Here \(C_{\rm reg}=(\Lambda/4)\int r_0\nu_\sigma\) is sufficient,
because \(s\psi(s)\ge|s|-1\), \(|m-k_N|\le(\Lambda-\lambda)/2\),
and \(\varepsilon(t)\le\alpha^2\).

Define \(K_N=C_{\rm reg}\alpha^2-TH_N-L_{q_N}H_N\).
This is the exact drift after the stated deterministic correction,
and satisfies (2). The correction preserves every second difference,
hence the actual row, and leaves the height positive for alpha small.
No original source has been inserted into (9)–(11).

The actual conservative law is obtained by restoring \(\ell\) below
a mark cutoff, interlacing finite proposals with the additive constant
stable component, and passing the cutoff to zero. Uniform bounded-row
jump estimates give tightness; paired small-mark generator errors on
compact smooth Euclidean/kinetic tests are \(O(\eta^{2-\sigma})\).
The resulting law has the FULL original selected row. This existence
step uses neither invariant phase marginals nor uniqueness of the
limiting martingale problem. All later estimates are on this one law.

## 4. Robust plateau columns and the correct derivative summation

Define globally bounded normalized columns
\[
 {\mathfrak f}_j(t,v)=
 \frac1{(\Lambda/2)\log2}
       \int_{I_j}[m-q_N(t,v,w)]\,\frac{dw}{w}.             \tag{13}
\]
Thus \(|{\mathfrak f}_j|\le1\) everywhere. The sign convention is
the reverse of HSX because the supported inverse in (6) has leading
term MINUS \(n^{-2}\cos(nv)/c_\sigma\).

Choose \(n_*\) so large that \(v\in J\) and \(w\in I_j\) imply
\(v,v-w,v+w\in J_+\). On those points (6) gives
\[
 \frac{\delta_w^2H_N}{\alpha^2w^2}
  =-e^{mc_\sigma t}\cos v\,\frac{2(1-\cos w)}{w^2}
    +c_\sigma^{-1}\sum_l c_l
          \frac{2(1-\cos(n_lw))}{(n_lw)^2}\cos(n_lv)
    +{\cal E}_N,
 \qquad |{\cal E}_N|\le C\sum_l c_l/n_l .                 \tag{14}
\]
The actual selector argument is \((1+t)^2\) times (14).
This factor stays between one and four on the entire strip.

For \(w\in I_j\), the own mode has magnitude at least
\(0.9(4/\pi^2)c_j/c_\sigma\) whenever
\(|\cos(n_jv)|\ge0.9\). The lower modes cost at most
\(c_j/[c_\sigma(K-1)]\); higher modes cost at most
\[
 \frac{4c_j}{c_\sigma}\frac{K/L_0^2}{1-K/L_0^2}.
\]
Fix \(C_*\) large enough to dominate the bounded slow-mode term
and make the remaining \(\psi\) value at least
\(\tau=31/32\). Then choose \(n_*\) large enough that the summed
error in (14) is harmless. Uniformly in \(N,t\le1\),
\[
 {\mathfrak f}_j(t,v)\ge\tau\quad
       (v\in J,\ \cos(n_jv)\ge0.9),\qquad
 {\mathfrak f}_j(t,v)\le-\tau\quad
       (v\in J,\ \cos(n_jv)\le-0.9).                     \tag{15}
\]

There is also a GLOBAL bound, uniform in final \(N\) and \(t\le1\),
\[
 \operatorname{Lip}_v({\mathfrak f}_j(t,\cdot))
                                    \le C_L c_j n_j.    \tag{16}
\]
For \(l\le j\), use
\(|\delta_w^2h_{n_l}'|/w^2\le\|h_{n_l}'''\|_\infty\le Cn_l\).
For \(l>j\), instead use
\(|\delta_w^2h_{n_l}'|/w^2
 \le4\|h_{n_l}'\|_\infty/w^2\le C n_j^2/n_l\).
The two sums are bounded by \(C c_jn_j\) using (8).
The slow mode and the factor \((1+t)^2\) are bounded.
\(\psi\) is 1-Lipschitz. This proof does NOT sum the nonsummable
third-derivative approximation errors over all higher modes.

## 5. Target-time actual innovations, without stationarity

Apply RSP30 v3 with plateau \(J\), initial point zero, and threshold
\(\tau=31/32\). It supplies structural \(c_0,p_*>0\), a fixed short
\(T_0>0\), and an exact target-time statement: if a deterministic
predictor \(g_t\) has local Lipschitz constant \(D\) and
\[
 (4\pi+\delta)D/n_j\le\tau/4,\qquad
 \delta=\tfrac12\arccos(0.9),
\]
then, for \(c_0n_j^{-\sigma}\le t\le T_0\),
\[
 \mathbb P\left(
 |{\mathfrak f}_j(t,V_t)-g_t(V_t)|\ge3\tau/4\right)
                                          \ge p_*/2.    \tag{17}
\]
The fixed inner path event in RSP keeps both the true pre-mark
left limit and every selected receiver strictly inside \(J\);
its complement is subtracted using the original maximal estimate.
No conditioning on survival or replacement of the law occurs.

Choose
\(\eta\le\min(1,(p_*/2)(3\tau/4)^2)\).
Suppose the earlier Gram innovations are at least \(\eta\).
At the fixed target time, the Gram matrix of
\(1,{\mathfrak f}_1,\ldots,{\mathfrak f}_{j-1}\) has determinant
at least \(\eta^{j-1}\) and trace at most \(j\).
Its least eigenvalue is therefore at least
\(e^{-1}\eta^{j-1}\), as in SAR.

The best projection \(g_t\) of \({\mathfrak f}_j\) onto that span
has coefficient norm at most \(\sqrt e\,\eta^{-(j-1)/2}\).
Equation (16) bounds its Lipschitz constant by
\[
 D_j=C_L\sqrt{e(j-1)}\,\eta^{-(j-1)/2}
                                 c_{j-1}n_{j-1}.        \tag{18}
\]
Choose the next integer frequency ratio, in addition to (8), so
large that \((4\pi+\delta)D_j/n_j\le\tau/4\).
This recursive choice depends only on preceding frequencies and
fixed constants, not on \(N\), the future actual law, or its density.

For \(j=1\), the predictor is constant and (17) applies directly.
Induction now gives
\[
 \operatorname{dist}_{L^2(\mu_t)}
 \left({\mathfrak f}_j(t,\cdot),
          \operatorname{span}(1,{\mathfrak f}_1,\ldots,
                                      {\mathfrak f}_{j-1})\right)^2
                        \ge\eta                         \tag{19}
\]
for every \(c_0n_*^{-\sigma}\le t\le T_0\).
If necessary, multiply ALL frequencies by the same sufficiently large
integer so that this initial layer is at most \(T_0/2\).
This increases \(n_*\), preserves every integer ratio and the homogeneous
recursive inequality (18), and improves every inverse/tail smallness
bound used earlier. All previous sign and derivative estimates remain
valid with the same constants.

Each proof fixes its target time before evaluating
\(g_t(V_{s-})\) at an actual flagged birth \(s<t\). This is a
predictable sending observable even though its deterministic
projection coefficients may change arbitrarily with the target time.
No derivative of those coefficients or age-independent pair weights
have been assumed.

## 6. Per-time nuclear lower bound and the intrinsic budget

At almost every \(t\in{\cal I}\), form in the full actual-history
\(L^2\) space the operator whose \(j\)-th column is
\((\Lambda/2)\Pi{\mathfrak f}_j(t,V_t)\), where \(\Pi\) removes
constant functions. The innovations (19) give trace norm at least
\((\Lambda/2)\sqrt\eta\,N\). Projecting the column space off the
constant column vector loses at most \((\Lambda/2)\sqrt N\).

Average (3) over each \(I_j\) with \(dw/(w\log2)\), and apply the
two projections. The deterministic baseline disappears under
\(\Pi\); the arbitrary angular feature disappears under the
column projection. The harmless reversal \(m-q_N\) in (13)
only reverses the remaining representation signs.

The Hilbert part has trace norm at most \(BR\sqrt N\): its two
Hilbert--Schmidt factors have norms at most \(B\sqrt N\) and \(R\).
The error part has trace norm at most
\[
 \sqrt{N{\cal E}_t/\log2},\qquad
 {\cal E}_t=\mathbb E\int_{\cup I_j}|r_t(w)|^2\,dw/w .
\]
These bounds hold for arbitrary actual-history features. A finite
band error gives the angular term an \(L^2\) representative whenever
needed; an infinite error already makes (4) trivial.

Consequently
\[
 (\Lambda/2)\sqrt\eta\,\sqrt N-\Lambda/2
                      \le BR+\sqrt{{\cal E}_t/\log2}.
\]
Squaring with a fixed constant and integrating over \({\cal I}\)
proves (4). Crucially this argument is performed at EACH physical
time, not on a time-averaged law with incorrectly frozen mark profiles.

For GMR, \(M=\mathbb E|r_t(w)|^2\) and
\(\ell(M)=1+\log(E_0^2/M)\ge1\) give, on \(0<w<1\),
\[
 M\min\{1,[w^2\ell(M)]^{\sigma(1-\kappa)/2}\}
       \ge M w^{\sigma(1-\kappa)}\ge M w^\sigma
                   \quad(0\le\kappa<1).                       \tag{20}
\]
Its actual norm therefore dominates the logarithmic-square error
in (4). GMI's capped moment norm and GHR's squared envelope dominate
the same quantity. Deterministic centering and an arbitrary angular
reference were already permitted in (3).

## 7. The exact surviving research issue

The source-zero ORIGINAL equation, saved smooth CPB selector, genuine
evolved law, complete marks, bounded positive height, and small
nonnegative native clock are all present. The number of radial
columns is unbounded independently of those quantities.

What is absent is the actual contradiction experiment's two separated
normalized anchors and complementary colors in ONE common field.
The fields here converge to a near-constant single color as alpha
decreases. The original scalar kernels also belong to a previously
solved restricted class; this theorem says nothing against that
regularity result. It shows that a structural selected-row coefficient
budget cannot be recovered from the listed one-color future data alone.
Any successful repair must use the anchor/color structure, choose a
different class-preserving law when available, or use another
communication mechanism.
