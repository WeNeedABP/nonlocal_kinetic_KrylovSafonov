# An exact-contact pair with a linear short-time deficit

**ECP29 v1, 18 November 2026.** From the exact equal-time contact one can construct a nonnegative genuine pair process with initial mean at most \(C\alpha H\) on a time interval of length \(H\). This uses the pair in the original phase space and full stable jumps. The resulting stopping estimate includes contacts with nonzero spatial separation. The available coupling at a macroscopic spatial separation does not currently violate that estimate.

## 1. Native pair and smooth upper support

Use the normalized STF field \(U_\alpha\), reflected so \(X'=V\), and the exact unit anchors with value difference one at time zero. Let \(Z^0,Z^1\) be independent MRP realizations from the respective deterministic anchors. MRP permits these initial laws. The two fields evaluated on their own processes are true martingales in the product filtration. Write \(D=X^1-X^0\), \(W=V^1-V^0\), \(M=U_\alpha(t,Z^1)-U_\alpha(t,Z^0)\), \(p_0=8/(1+\sigma)\), and
\[
             \rho(D,W)=(|W|^8+|D|^{p_0})^{1/8}.
\]
Thus \(M_0=\rho(D_0,W_0)=1\), and \(M_t\le\rho(D_t,W_t)^\alpha\) everywhere by the sharp same-time modulus. The relative phase has transport \(D'=W\), no continuous velocity martingale part or symmetric-truncation drift, and even velocity multiplier \(q_1(t,w)+q_0(t,-w)\in[2\lambda,2\Lambda]\) on the product history. Independence and the absolutely continuous time compensators give no simultaneous jumps.

Choose a smooth cutoff \(\chi=0\) on \([0,1/4]\), \(\chi=1\) on \([1/2,\infty)\), \(0\le\chi\le1\), and set \(\ell(r)=\chi(r)\log r\), with \(\ell(0)=0\). Define \(\Phi_\alpha=e^{\alpha\ell(\rho)}\). Then \(\Phi_\alpha\ge\rho^\alpha\), \(\Phi_\alpha(D_0,W_0)=1\), \(\Phi_\alpha=1\) on the inner quarter ball, and \(\Phi_\alpha\ge4^{-\alpha}\) everywhere. In particular it need not be everywhere at least one. Replacing this smooth modification by \(\max(1,\rho^\alpha)\) would introduce a cusp exactly at the unit contact.

For \(0<\alpha\le\min(1,\sigma)/4\) the following entire generator bound holds:
\[
 |W\cdot\nabla_D\Phi_\alpha|
  +\int_{\mathbb R^d}
  |\Phi_\alpha(D,W+w)+\Phi_\alpha(D,W-w)-2\Phi_\alpha(D,W)|
                             |w|^{-d-\sigma}dw \le C\alpha .       \tag{1}
\]
Indeed with \(A=\max(1,\rho)\), the kinetic homogeneity and the cutoff give velocity derivatives of order \(j=1,2\) bounded by \(C\alpha A^{\alpha-j}\), and \(|W\cdot\nabla_D\Phi_\alpha|\le C\alpha A^{\alpha-\sigma}\). On a sufficiently small fixed multiple of the mark ball \(A\), \(A\) is comparable along the segments (the velocity part of \(\rho\) is Lipschitz in \(W\)). Taylor's theorem pays \(C\alpha A^{\alpha-\sigma}\) on that ball. On its complement, use the elementary exponential difference bound to dominate each one-sided difference by \(C\alpha\log(2+A+|w|)(2+A+|w|)^\alpha\). Its tail integral is at most \(C\alpha A^{\alpha-\sigma}\log(2+A)\le C'\alpha\). The bound at large marks is absolute. Here \(p_0>2\), and the inner cutoff removes the only joint origin singularity.

## 2. True stopping bound

Let \(0<H<\infty\) be a fixed horizon and take \(C_0\) to dominate the upper drift from (1) for the full relative row. Then
\[
       g_t=\Phi_\alpha(D_t,W_t)-M_t+C_0\alpha(H-t),
       \qquad 0\le t\le H,                                      \tag{2}
\]
is a nonnegative supermartingale with \(g_0=C_0\alpha H\). Localized change of variable for the smooth upper support and the genuine martingale for \(M\) prove the local upper drift. Nonnegativity gives a true supermartingale; MRP's stable moments also give integrability of each term. The result is valid as well for any alternative actual joint couple whose marginal fields are martingales in the joint filtration and whose upper drift of \(\Phi_\alpha\) is bounded by \(C_0\alpha\). An arbitrary anticipative endpoint coupling has not been put into this optional assertion.

On any actual phase entrance to \(\rho\le\delta\le1/4\), \(\Phi_\alpha=1\) and \(M\le\delta^\alpha\). Therefore
\[
 \mathbb P\{\exists\,t\le H:\rho(D_t,W_t)\le\delta\}
       \le {C_0\alpha H\over 1-\delta^\alpha}.                    \tag{3}
\]
Equivalently one may apply the maximal inequality for the nonnegative càdlàg \(g\); approximation by lower open thresholds handles possible inaccessible first closed-face representatives. In particular (3) is \(O(H/|\log\delta|)\) when \(\alpha|\log\delta|\le1\), uniformly over the stipulated initial contacts. One may always cap the bound by one.

For \(r=R\alpha>0\), the actual bounded coordinate \(u_t=(r-g_t)_+/r\) is a submartingale by convexity and monotonicity in \(-g\). Its initial deficit is \(\min(1,C_0H/R)\), and its true positive states satisfy
\[
        M_t>\Phi_\alpha-r \ge 1-(R+\log 4)\alpha .
\]
Consequently for fixed \(R\) and \(\alpha(R+\log4)\le1/2\), positive states have \(\rho\ge e^{-2(R+\log4)}\). A signed receiving field may observe only \((D,W)\) while retaining the two separate latent mark channels; for the negative axis its observable displacement is \(-w\). The nonlinear true jump of \(u\) still refers to its full pair at that physical event. Any continuous martingale part of the evaluated nonsmooth \(M\) has favorable sign under the increasing convex transformations used here.

This supplies a pair-native input to the inverse-power marked entropy estimate MSE29. At a fixed small \(H\), its initial normalized error is \(O(H/R)\); at varying \(H\) the resulting logarithmic scale is \(\log(R/H)\) whenever \(C_0H/R\) is small. Applying the synthetic MSE current still requires its own declared positive observer and realization assumptions. No common full-phase meeting entropy is deduced just from (2).

As a check, PVT's independent residuals and one finite joint match channel at a pure-velocity contact have an \(O(\alpha)\) capped-gauge drift while on the unit good annulus before the first marked or exit time. That proof obtains \(O(H)\) matched mass at terminal relative radius \(O(H^{1/(1+\sigma)})\) in its moment sense, enough to contradict an exact pure-velocity contact. DSC3 already excludes such contacts and supplies a positive lower bound for the original spatial gap. For a normalized macroscopic spatial gap, (3) identifies the remaining quantitative goal: a genuine admissible joint experiment reaching fine phase separation with a probability larger than the right side at that same \(H,\delta\). A raw positional crossing without a matched contemporaneous velocity does not make the event in (3).

Exact inputs: STF 13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43, MRP 24bf43568433987c8b6f000bae1ca60d227d8b25, and DSC3 in research/legacy-root/notes/2026-10-27a/direct_same_time_contact_overlap_reduction_20261027a.md. PVT, research/2026-11-02-evening/trace_terminal_velocity_contact_coupling.md, gives the preexisting pure-velocity special case. MSE29 0f83f2cdf129b3623345080bbadf53f3dff3da05 and its independent audit ea87d71bd808db3d9dc98836b731d4578bb38489 give the optional marked-steering use.
