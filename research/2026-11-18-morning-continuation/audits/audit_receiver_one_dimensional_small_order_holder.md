# Independent review of the one-dimensional small-order theorem

**Reviewed source** LSH29 v1, native_one_dimensional_small_order_holder.md, Git blob 5b3a20ebd10a09d3156d6537ac6a3980051d7b89. **Disposition** NO_GAP_FOUND for its stated classical theorem. For each fixed pair \(0<\lambda\le\Lambda\), it proves the exact estimate in one dimension for all sufficiently small positive \(\sigma=2s\). All constants below written \(C\) are uniform on \(0<\sigma\le1/2\), apart from displayed parameters.

## From failure to two actual clocks

At a fixed tuple, STF2--5 (13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43) reduce failure of the classical target to an ancient homogeneous viscosity profile for each sufficiently small fixed \(\alpha\). The same-time eighth-power gauge has constant one and the two anchors attain a unit difference at unit separation. Reflections in time and space together give the backward-age convention \(X'=V\). A common Galilean change gives \(z_0=0\), \(|x_1|,|v_1|\le1\). Choose, for example, \(\beta=\sigma/2\) in MRP1 (24bf43568433987c8b6f000bae1ca60d227d8b25), and \(0<\alpha\le\min(\sigma/32,\sigma^2/2)\). The initial discrepancy in MRP is exactly zero at both anchors. Each own law has the required true \(U\)-martingale and actual predictable even jump compensator. Its construction permits a different admissible row on the other law. The physical measure in the marked target is \(|w|^{-1-\sigma}dw\).

Write \(p=1+\sigma\), \(d=(|V|^8+|Y|^{8/p})^{1/8}\), and \(B=\exp(\alpha\ell(d))\) as in LSH29. The cutoff can be fixed once over this range. Anisotropic homogeneity on the unit annulus gives
\[
 |\partial_V B|\le C\alpha d^{\alpha-1},\qquad
 |\partial_Y B|\le C\alpha d^{\alpha-p}
 \quad(d\ge1).
\]
The analogous second derivative bounds and the constant core imply \(\|D^2B\|_\infty+\|V\partial_YB\|_\infty\le C\alpha\). These estimates are uniform because \(8/p\ge16/3\) and \(d\) stays bounded below on the transition annulus. For simultaneous marks \((aw,w)\), \(|a|\le1\), the paired small increment is at most \(C\alpha|w|^2\). For \(|w|=l\ge1\) the ordinary increment is at most \(C\alpha(1+\log l)l^\alpha\). Indeed when \(d\le C_0(1+l)\) compare both powers to one by the exponential mean value inequality. Otherwise the entire segment stays at gauge comparable to \(d\), since changing \(Y\) by \(\le l\) changes \(|Y|^{1/p}\) by at most \(l^{1/p}\le l\). Integrating the derivative bound gives \(C\alpha l d^{\alpha-1}\le C\alpha l^\alpha\). The absolute generator cost is therefore bounded by
\[
 C\Lambda\alpha\{(2-\sigma)^{-1}
                  +(\sigma-\alpha)^{-1}+(\sigma-\alpha)^{-2}\}.
\]
This includes both the forecast and physical generators in MAP29 (e9f02d2a93d73c5b5c2eb4af031deccbac603d63).

For each deterministic terminal time \(t\), the forecast \((X_s+(t-s)V_s,V_s)\) has zero transport and the preceding coupled marks. The opposite martingale at \(s=t\), the exact same-time modulus and \(B\ge d^\alpha\) give the two deterministic bounds of LSH29 (1), with \(D_\sigma\le C(1+\Lambda)/\sigma^2\). On its own law the sign-chosen term in \(U\) is a true martingale, and the remaining transport is the bounded \((v-v_{1-i})\partial_x B\). The zero initial slack, an upper drift bound \(2D_\sigma\alpha\) and uniform integrability give the upper \(C(1+\Lambda)\alpha H/\sigma^2\) at every true own stop. The slacks are nonnegative at every phase by the opposite-law comparison. This is what permits using a strict submeasure of a stopped marginal in the lower estimate. Structural moments stricter than \(\alpha\) justify localization for each fixed order.

## Uniform free-characteristic estimate

Split a genuine even law at \(|w|=y/2\). Its probability of any larger jump by age \(a\) costs \(2^{1+\sigma}\Lambda a\,y^{-\sigma}/\sigma\). Its remaining martingale has predictable second moment at most \(2\Lambda a(y/2)^{2-\sigma}/(2-\sigma)\). The truncated compensator has zero vector drift by evenness, so the maximal inequality proves (3). With \(Y=a^{-1/\sigma}\sup|V-V_0|\), the endpoint gauge divided by \(a^{1/\sigma}\) is at most \(2^{1/8}\max(1,Y)\). Integrating the tail at \(K_\sigma^{1/\sigma}\), for \(K_\sigma=\max(1,C\Lambda/\sigma)\), gives
\[
 \mathbb E \max(1,Y)^\alpha
   \le K_\sigma^{\alpha/\sigma}
       +\frac{\alpha K_\sigma}{\sigma-\alpha}
                          K_\sigma^{\alpha/\sigma-1}
   =\frac{K_\sigma^{\alpha/\sigma}}{1-\alpha/\sigma}.
\]
MRP2--5 obtain the martingale identity for a deterministic start from compact approximation, structural moments and vanishing stopped source alone. The initial bit and its small discrepancy are used to bound the subsequent energy, after that identity. Starting at another fixed finite phase and time therefore gives the expectation identity needed here. Its localization constants may depend on that start. Neither (3) nor the same-time modulus depends on it. Since \(2^{\alpha/8}/(1-\alpha/\sigma)\le e^{3\alpha/\sigma}\), (5) follows with the stated near-one power.

There is also a deterministic proof of the required scale estimate which bypasses every arbitrary-start law. Return to the original increasing PDE time and choose a free flight starting at \((y_*,v_*)\). Put \(h=t-t_*\). For \(r>0\) take the spatial part of the upper barrier to be
\[
 \Phi_r(h,y,v)=r^\alpha B\bigl((y-y_*-hv_*)/r^p,(v-v_*)/r\bigr).
\]
The exact same-time modulus gives \(u(t_*,y,v)\le u(t_*,y_*,v_*)+\Phi_r(0,y,v)\). By the transport and generator estimates above,
\[
 |T\Phi_r|+\sup_{q}|L_q\Phi_r|
     \le C(1+\Lambda)\alpha\sigma^{-2} r^{\alpha-\sigma}.
\]
Adding this constant times \(h\) makes an upper barrier on the whole phase strip. For precise global comparison add \(\delta\) times
\[
 (1+|v|^2)^{\beta/2}
 +(1+|y-hv|^2)^{\beta/(2p)}
 +C_{\sigma,\beta}h .
\]
The first two terms have zero transport and bounded mark generator uniformly for \(0\le h\le1\), by their bounded second derivatives and sub-\(\sigma\) increments at infinity. Their growth confines every maximizing contact of \(u\) minus the barrier on compact time strips, since \(\beta>\alpha\). The viscosity upper test at a global spatial contact can use the global barrier at all receivers. The scalar maximum has nonpositive time derivative in the viscosity sense. Strict time regularization and then \(\delta\downarrow0\) give comparison through the terminal trace. Apply the same argument to \(-u\). On the free line \(B(0)=1\), hence
\[
 |\Delta u|
 \le r^\alpha\left[1+
        \frac{C(1+\Lambda)\alpha h}{\sigma^2 r^\sigma}\right].
\]
For \(h>0\), take \(r^\sigma=C(1+\Lambda)h/\sigma\), and use \(1+\alpha/\sigma\le e^{\alpha/\sigma}\). This independently gives \(|\Delta u|\le[C'(1+\Lambda)h/\sigma]^{\alpha/\sigma}\) for all endpoints on a common free line. Joint time and space reflection preserves that line. This proof gives the same polynomial threshold \(M\) needed in (10).

## Marked lower measure and subcoupling

Fix \(H=\sigma/[A(1+\Lambda)]\le1/16\) with \(A\) large enough that (3) gives \(P_i(E_i)\ge3/4\). A genuine mark at sender velocity \(|V_{t-}|\le2\) has postvelocity density at least \(\lambda(c+2)^{-1-\sigma}\) for \(c\ge c_0=16/H\). This dominates \(j(c)=(\lambda/4)c^{-1-\sigma}\). Independent uniform marks thin the original finite-rate tail by the predictable ratio of \(j(c)\) to its actual intensity. The original path law and the own \(U\)-martingale are preserved. The quiet prehistory and first-receipt survival can be read just before each proposal.

For any nonnegative test \(F(t,b,c)\), the first-receipt expectation is the integral of \(j(c)F(t,X_t-ct,c)\) with the genuine predictable gates. On the retrospective event \(E_i\), the entire path stays at \(|V|\le2\), hence has passed the sender gate and has no former recorded postvelocity. Replacing the gates in that expectation by \(\mathbf1_{E_i}\) gives a lower bound. This inequality occurs after first-point compensation and applies to the full triple \((t,b,c)\).

On a quiet path \(b_c(t)=X_t-ct\) is absolutely continuous with speed between \(c-2\) and \(c+2\) in absolute value, strictly decreasing. It covers \(I_c=[-3cH/4,-cH/2]\), since \(x_i\in[0,1]\) and \(cH\ge16\). Time pushed forward by this monotone map dominates \(db/(c+2)\) on \(I_c\). Using \(P_i(E_i)\ge3/4\) gives both \((b,c)\) marginals at least
\[
 m(db,dc)=(\lambda/16)c^{-2-\sigma}
               \mathbf1_{c\ge c_0,\ b\in I_c}\,db\,dc.
\]
Disintegrate the full smaller triple measures over \((b,c)\), multiply both disintegrations by this same \(m\), then use a product of the two conditional time distributions. Domination by each genuine first-receipt marginal persists, including the support \(|X_{t_i}-x_i|\le2H\) of its smaller triple measure. Thus the verified receivers have precisely the same \(c,b\), with positions \(b+ct_i\) and time difference at most \((1+4H)/c\le2/c\). The underlying own stops are first marks or \(H\), and the coupling is applied to their laws afterward. No simultaneous jump requirement or anticipative stopping is introduced.

## Contradiction and exact scope

At those genuine receivers the opposite barrier has velocity argument of size \(\ge c-1>1\) and therefore is \(\ge1\). The sum of the two nonnegative slacks is bounded below by \([1-(M/c)^{\alpha/\sigma}]_+\), with \(M=\max(16/H,2e^3K_\sigma)\le C_1(1+\Lambda)/\sigma\). Integrating \(m\) over \(I_c\) gives \((\lambda H/64)c^{-1-\sigma}\,dc\). Direct evaluation yields
\[
 \int_M^\infty [1-(M/c)^{\alpha/\sigma}]c^{-1-\sigma}dc
   =M^{-\sigma}\left(\frac1\sigma-\frac{1}{\sigma+\alpha/\sigma}\right)
   =\frac{\alpha M^{-\sigma}}{\sigma(\sigma^2+\alpha)}.
\]
For \(\alpha\le\sigma^2\) this is at least \(\alpha M^{-\sigma}/(2\sigma^3)\). Applying the two genuine stopped upper bounds and cancelling positive \(H\alpha\) forces (11). At each fixed ellipticity pair the factor \([C_1(1+\Lambda)/\sigma]^{-\sigma}\) tends to one, so (11) is impossible for every sufficiently small positive \(\sigma\). This contradicts the fixed-tuple sharp failure, then STF2 gives the classical bounded-source Euclidean estimate in the target interior. The absence of a cap on the true postvelocity and the common scalar interval on every \(c\)-fiber are used essentially. The conclusion covers every prescribed measurable increment-even row at the indicated tuples. This audit provides no extension to intermediate orders or higher dimensions.
