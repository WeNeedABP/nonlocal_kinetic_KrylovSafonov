# True terminal velocity avoids rough spatial graphs at the kinetic critical exponent (GVC29)

Let \((X,V)\) be any actual conservative original kinetic law with
\(X'=V\), no continuous velocity martingale, zero velocity drift for
symmetric truncation, and predictable increment-even kernel between
\(\lambda |w|^{-d-\sigma}\) and \(\Lambda |w|^{-d-\sigma}\).
Its initial law is arbitrary. For every unit vector \(e\), every
deterministic \(0<T\le1\), and every scalar function \(b\) with
\[
         |b(x)-b(y)|\le L|x-y|^\kappa,\qquad
                       1/(1+\sigma)\le\kappa\le1,                    \tag{1}
\]
there exist \(C<\infty,\beta>0\), depending only on
\(d,\sigma,\lambda,\Lambda,L,\kappa\), such that
\[
 P\bigl(|e\cdot V_T-b(X_T)|\le r\bigr)
               \le \min\{1,C(r/T^{1/\sigma})^\beta\}.               \tag{2}
\]
There is no bound on the additive constant in \(b\).
The same assertion holds conditionally on the starting history of a
segment with deterministic or stopping base, elapsed time \(T\), and
a direction and function known at that base. In particular in (2)
one may use unrelated deterministic \(e(T),b(T,\cdot)\) at each
observation time. No temporal modulus is required.

A logarithmically weaker spatial modulus still excludes exact graph
mass. More precisely, if at short distances \(h\)
\[
 |b(x)-b(y)|\le L h^{1/(1+\sigma)}
       [\log(e/h)]^\delta,\qquad 0\le\delta\le 1/(1+\sigma),        \tag{3}
\]
then \(P(e\cdot V_T=b(X_T))=0\). For positive \(\delta\) this
second statement does not assert the power in (2).

## 1. Keep one forecast and graph through the backward scales

Fix \(T\). Put
\[
       F_s=X_s+(T-s)V_s,\qquad Z_s=e\cdot V_s-b(F_s).
\]
Integration by parts gives \(dF_s=(T-s)dV_s\). In particular,
on a segment \([u,s]\) of length \(h\), writing \(k=T-u\),
\[
 \sup_{l\in[u,s]}|F_l-F_u|
              \le (k+h)\sup_{l\in[u,s]}|V_l-V_u| .                 \tag{4}
\]
The original conditional maximal bound for the latter supremum at
threshold \(D\) is \(C hD^{-\sigma}\), by splitting outer jumps and
using the compensated inner second moment. These estimates are for
the actual predictable row.

Consider \(r\le1,\ h=r^\sigma,\ u=s-h\ge0\), with the remaining
lag \(T-s\le c_0 r^\sigma\), where \(c_0>0\) will be small.
There is a fixed conditional probability \(p>0\) that
\(|Z_s|>r\), regardless of \(Z_u\). Choose the sign of a proposed
jump near \(4r e\) or \(-4r e\) to point away from zero for \(Z_u\).
Select the two symmetric small balls of marked increments around
these vectors with a fixed lower density supplied by \(\lambda\).
Require exactly one selected jump, of the chosen sign, in the last
\(c_0h\) of the segment and no other selected marks. Require also
that the remaining velocity fluctuations have supremum at most
\(\eta r\). On this event the chosen mark changes \(F\) by at most
\(C c_0 r^{1+\sigma}\), and the rest changes it by at most
\(C\eta r^{1+\sigma}\), by integration by parts on the remaining
martingale. Since \(\kappa(1+\sigma)\ge1\), choose \(c_0,\eta\)
from \(L,\kappa\) so (1) bounds the total change of \(b(F)\) by
\(r/2\). A sufficiently small fixed relative radius of the selected
balls gives the required escape.

For general predictable rows the probability claim can be obtained
directly on the original paths as in FCR2 (blob
\(775a04e4550b65c10e010bb23cd901c08bf592b7\)). Independently mark
the original jumps to extract the deterministic even selected
subchannel. Suppress the other actual jumps with \(|w|>\varepsilon r\)
under the mean-one finite-count likelihood
\(\exp(\int\ell_q\,dq)1_{\{\text{none of these jumps}\}}\),
where \(\ell_q\) is their predictable rate. Its density is bounded
above by \(\exp(C h(\varepsilon r)^{-\sigma})\).
The selected marks retain their deterministic Poisson compensator.
Their prescribed event thus has some \(p_1>0\) independent of
\(\varepsilon\). The remaining small even martingale satisfies a
conditional maximal second moment bound
\(C h(\varepsilon r)^{2-\sigma}=C\varepsilon^{2-\sigma}r^2\).
Choose \(\varepsilon\) so its probability of violating the small
bound is below \(p_1/2\). Union bound under the changed law and its
bounded likelihood give the claimed original \(p>0\). No
independence of the selected skeleton and the actual residual
histories is assumed.

Independently of the escape event, on
\(A<|Z_u|\le2A\) with \(A=2^j Rr\), \(R\ge2\), a return to
\(|Z_s|\le r\) needs either a velocity displacement of size \(cA\)
or a forecast displacement of size \((cA/L)^{1/\kappa}\).
Use (4), \(k+h\le3r^\sigma\), and the maximal bound. The conditional
return probability is at most
\[
 C[ (2^jR)^{-\sigma}
    + L^{\sigma/\kappa}(2^jR)^{-\sigma/\kappa}
                    r^{\sigma(1+\sigma)-\sigma/\kappa}]
                       \le C_L (2^jR)^{-\sigma}.                    \tag{5}
\]
Omit the second term for \(L=0\). The power of \(r\) is nonnegative
including at the critical exponent.

Write \(Q(s,r)=P(|Z_s|\le r)\) for this particular fixed \(T,b,e\).
The near/far splitting just proved gives
\[
 Q(s,r)\le(1-p)Q(u,Rr)+
    C_L R^{-\sigma}\sum_{j\ge0}2^{-j\sigma}Q(u,2^{j+1}Rr).        \tag{6}
\]
Choose \(R\) large so \((1+c_0)\le c_0 R^\sigma\) and the sum of
far coefficients is less than \(p/4\). Each right-hand term is
eligible for the same *terminal* graph since \(T-u\le
(1+c_0)r^\sigma\le c_0(Rr)^\sigma\). This eligibility would
generally fail for an ordinary graph simply evaluated on \(X_u\).

For clarity the usual ratio induction for (6) now applies to
*all* eligible \(s,r\). If \(r/s^{1/\sigma}\ge2^{-1/\sigma}\),
the trivial bound suffices. Otherwise \(u\ge s/2\). For a small
\(\beta>0\) the coefficient after substituting
\(Q(u,q)\le C(q/u^{1/\sigma})^\beta\) is at most
\[
 2^{\beta/\sigma}
 \left[(1-p)R^\beta+
       C_L\,2^\beta R^{\beta-\sigma}/(1-2^{\beta-\sigma})\right]<1
\]
by its value at zero. Each right-hand radius-to-time ratio is at
least \(Rr/s^{1/\sigma}\), so induction over decreasing ratio
bands justifies that substitution. Radii above one are already in
the trivial case when \(s\le T\le1\). Taking \(s=T\) proves (2).
The same compensator and probability estimates after conditioning
prove the stated segment version.

## 2. Nonatomicity at a logarithmically rougher graph

Let \(D=\delta(1+\sigma)\le1\). Pick \(K>0\) with \(K\sigma>2\)
and a small \(r_1\). Use \(r_{j+1}=r_j(j+2)^{-K}\), so
\(\log(1/r_j)\) is comparable to \(j\log(j+2)\) for large \(j\).
Let \(p_j=[\log(e/r_j)]^{-D}\) and \(h_j=c p_j r_j^\sigma\), with
\(c>0\) small. Run consecutive disjoint intervals of these lengths
ending at times \(s_j=T-\sum_{k>j}h_k\); take \(r_1\) so the entire
chain fits. The remaining lag after each interval is at most
\(C h_{j+1}\). From (3) the modulus at distance \(C h_j r_j\)
is at most \(r_j/2\) after reducing \(c\), uniformly in \(j\).
This uses \(\log(1/(h_jr_j))\le C\log(e/r_j)\).

On the \(j\)-th interval prescribe one actual selected jump near
\(\pm4r_j e\) pointing away from \(Z_{s_{j-1}}\), as above, and
keep the residual fluctuation within \(\eta r_j\). Its conditional
probability is at least \(c_1p_j\). Indeed the selected finite clock
has integrated rate comparable to \(h_j r_j^{-\sigma}=c p_j\), so
the prescribed one-mark probability is bounded below by a fixed
multiple of \(c p_j\). The small-residual failure probability is
at most \(C c p_j\varepsilon^{2-\sigma}/\eta^2\); one fixed
\(\varepsilon\) makes this smaller than half that probability at
all scales. The suppressing likelihood is uniformly bounded. Here
even the full selected jump changes the forecast by at most
\(C h_jr_j\), since the interval and all its remaining lag have this
time size. Consequently the observable event
\(E_j=\{|Z_{s_j}|>2r_j\}\) has the same conditional lower bound,
in the original filtration. The preceding interval start for \(j=1\)
means \(T-\sum_{k\ge1}h_k\).

The series \(\sum_j p_j\) diverges, including its endpoint
\(\sum 1/(j\log(j+2))\). Iterating the conditional failure bound
over any finite tail therefore shows \(E_j\) happens infinitely
often almost surely. On the other hand
\[
 P\{\sup_{s_j\le l\le T}|V_l-V_{s_j}|>r_j/4\}
       \le C h_{j+1}r_j^{-\sigma}\le C(j+2)^{-K\sigma}.
\]
Outside finitely many such events the final velocity change is at
most \(r_j/4\), and (4) bounds the forecast change by
\(C h_{j+1}r_j\). The modulus (3) again makes its graph-value
change at most \(r_j/2\). On \(Z_T=0\) this would force
\(|Z_{s_j}|<r_j\) eventually, a contradiction.

In particular (2) gives a time-integrated power on every buffered
ordinary physical-time strip for temporal families with fixed
spatial modulus, and (3) gives zero occupation on each such exact
graph. Countably many exact graphs may be combined by a null union.
The argument supplies a bound on the **joint** gap under the true
law; it does not assert a power conditional on each precise \(X_T=x\).
Arbitrary Borel velocity graphs and unrestricted spatial occupation
remain outside these conclusions.
