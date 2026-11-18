# Common physical mark labels under two different joining conventions

**JMR29 v1, 18 November 2026.** In a joint filtration preserving the genuine marginal velocity-mark compensators, postvelocity labels of distinct-time recorded jumps cannot coincide. Equal-time common characteristic records have to occur after positive earlier occupation of the same full phase. On the broader class of joinings of true path marginals used in CFP29, even the constant isotropic admissible row has an exactly synchronous common-record component with positive mass after a large preflight, giving an infinite ungated logarithmic aperture moment.

## What joint predictability forces

Let \(Z^i=(X^i,V^i)\), \(X^i_t=x^i_0+\int_0^t V^i_u du\), be two adapted kinetic processes in a **common** usual filtration. Assume the actual tagged outgoing velocity compensator of each margin in this filtration, before its first tag, is \(j_i(s,\omega,w)\,dw\,ds\), with \(\int j_i\,dw\le\rho\). This includes the finite deterministic tag \(j\) of CFP29. On its first physical record at \(\tau_i\), put \(c_i=V^i_{\tau_i}=V^i_{\tau_i-}+w\), \(b_i=X^i_{\tau_i}-\tau_i c_i\). Unsuccessful infinite times are excluded. For a finite horizon \(H\),
\[
              P\{\tau_0,\tau_1\le H,\ \tau_0\ne\tau_1,\ c_0=c_1\}=0. \tag{1}
\]
Indeed the ordered event with \(\tau_0<s=\tau_1\) is counted by testing the second tag at the singleton \(w=c_0-V^1_{s-}\). On \(\{\tau_0<s\}\) the first received label is known before \(s\); its stopped variable can be written as the adapted left-continuous process \(v\mapsto c_0{\bf1}_{\{\tau_0<v\}}\), with a harmless prescribed value before the record. Thus the test is predictable in the *joint* filtration. Its mark integral vanishes by diffuseness. Exchange the roles for the opposite orientation. The same exact exclusion holds for ordered pairs drawn from countably many genuine recorded physical jumps of diffuse compensators, upon enumerating the finite size truncations. Subsequent selection of which records to display does not change the null event.

If additionally \(j_i\le J\) pointwise, then for \(0<h\le H\) and \(\ell>0\),
\[
 P\{0<|\tau_1-\tau_0|\le h,\ \max_i\tau_i\le H,\
                  |c_1-c_0|\le\ell\}
             \le 2\rho H\,h\,J|B_1|\ell^d .                           \tag{2}
\]
After the earlier tag, use its predictable velocity ball of radius \(\ell\), the available time window of length at most \(h\), and the earlier tag probability at most \(\rho H\) on each ordering. One may cap each probability by one. Dropping any intercept or preflight condition is harmless in this upper. When \(H\le1\), integrating in the later time gives a bound \(C\rho J |B_1|\ell^d H^2(1+|\log H|)\) for the off-diagonal log aperture moment on this approximate-velocity event.

Now put \(D=X^1-X^0,\ W=V^1-V^0\), and let
\[
                         A_s=\int_0^s{\bf1}_{\{D_u=W_u=0\}}du .
\]
If both records are at the same time \(s\), then equal \(b,c\) require \(D_s=0\). The derivative of an absolutely continuous vector function vanishes Lebesgue-a.e. on its zero set, by the ordinary differentiation theorem applied componentwise. Here \(D'=W\) and \(W_{s-}=W_s\) for Lebesgue-a.e. \(s\). The indicator of \(D_s=0\) is predictable since \(D\) is continuous. Compensation of either true tag consequently gives, for the entire common-record event in (1)'s setting,
\[
 P\{\tau_i\le H,\ (b_0,c_0)=(b_1,c_1)\}
                    \le \rho\,E A_H.                                 \tag{3}
\]
Moreover, the common-record event with \(A_s=0\) at its actual record time has probability zero. Pathwise \(\int{\bf1}_{\{A_s=0\}}dA_s=0\), and the same predictable tagged-intensity bound applies. Thus a finite genuine tag cannot produce this exact synchronous equality as a first mechanism before the paths have already spent positive time at the same phase.

Under the exact unit native contact and joint drift/martingale hypotheses of ECP29, \(P\{\exists\,t\le s:D_t=W_t=0\}\le C_0\alpha s\). This follows by applying ECP29 with horizon \(s\) to each \(\delta>0\) and sending \(\delta\) to zero in its upper bound; the exact entrance event is included in every small-radius event. Integrating in \(s\) in (3) yields \(P(\text{common record})\le\rho C_0\alpha H^2/2\). This use also requires the jointly predictable diffuse tag intensity above. Each individual stopped path being a correct marginal outside that filtration would not imply it.

## A positive synchronized component for an arbitrary marginal joining

Use a common constant multiplier \(m\in[\lambda,\Lambda]\), two deterministic compact initial phases with spatial separation \(D\ge d_*>0\), and \(0<H\le H_0\) small. In each original independent-increments path extract the same finite even tag density
\[
                         j(w)=j_*(1+|w|)^{-d-\sigma},\qquad j_*>0,
\]
with \(j_*\) small enough that the deterministic untagged residual density \(m|w|^{-d-\sigma}-j(w)\) remains bounded below by \(\lambda|w|^{-d-\sigma}/2\). The tagged and residual Poisson drivers on this one original margin are independent. Write \(\rho_j=\int j\), and let \(p^r_t\) be the residual full kinetic phase density at age \(t\) from zero. Its existence follows, for example, by splitting off a constant positive stable component; only the positive full-phase density component below is needed. The genuine first record of margin \(i\), in variables \((t,x,c)\), has density
\[
 R_i(t,x,c)=e^{-\rho_jt}\int
 p^r_t(x-x_0^i-tv_0^i,v-v_0^i)\,j(c-v)\,dv .                        \tag{4}
\]
The preflight integrates the residual velocity \(v\); the marked receiving phase uses the same continuous position \(x\) and true postvelocity \(c\).

On \(t\in[H/3,2H/3]\) and fixed bounded \(x,c\) balls, (4) is at least \(C H^{d+2\sigma+2}\) uniformly for the stipulated anchors. Restrict \(v\) to a fixed ball, where \(j(c-v)\) has a positive infimum. For completeness, in the kinetic scaling \((t^{1+1/\sigma},t^{1/\sigma})\), split from the residual two independent finite smooth packet channels of density proportional to \((1+|w|^2)^{-(d+\sigma)/2}\), in the first and last normalized time quarter. With fixed positive probability each has exactly one packet, and the independent remainder lies in a fixed normalized compact. The two actual timestamp slopes differ by at least \(1/2\), so the linear transformation from their marks to the two phase blocks has uniformly bounded inverse and determinant. It gives normalized density at least \(C(1+|x|+|v|)^{-2(d+\sigma)}\). Physical compact displacements then cost at most \(t^{2(d+\sigma)(1+1/\sigma)}\) times the Jacobian factor \(t^{-d(1+2/\sigma)}\), as in MEW29. The kinetic transport from a nonzero initial velocity is precisely the translation in (4).

Consequently the two **genuine** record laws both dominate a common submeasure on these same \((t,x,c)\) coordinates of mass at least \(C H^{d+2\sigma+3}>0\). Disintegrate each original stopped marked path over this common submeasure, using its remaining marginal to fill the unselected mass. On the common portion the two honest recorded times are *exactly* equal, \(x,c\) agree and so do \(b=x-tc\). There is no joint-filtration martingale or predictable-intensity premise in this construction. Its ungated integral of \(1+\log^+(1/|\tau_1-\tau_0|)\), with value \(+\infty\) at zero, is infinite at each positive \(H\). A logarithm truncated at \(L\) has contribution at least \(CL H^{d+2\sigma+3}\) from that portion.

At least one of the two continuous preflight positions has moved by \(D/2\) before the common record. That margin has preflight speed supremum at least \(D/(2H)\), while its true postvelocity \(c\) is bounded on the selected compact. With harmless strict smaller thresholds this is exactly the large-speed-then-return branch of CFP29 (6). The construction respects that probability bound and shows why it cannot be multiplied by an unbounded logarithm. Results (1)–(3) do not assert that every synchronized marginal joining is necessarily noncoadapted: coadapted paths which have previously coalesced could also have common records. They identify the exact joint information that a disintegration of marked marginals does not supply.

Dependencies: CFP29 v1 fc56406c64a6dce38fde65b0aac2495159c26dc4, audit f416db84508f45a85001bdb29f2dbcf106fd5895; ECP29 v1 8f7aa8f37b533f560db019d4e0947e0b87cd16aa, audit c942910a0f209fbeebab6d3dc4eea9a5ed11cb0b; MEW29 v1 6369506fdb189853fd09a805209080c1a8d698f6, audit d5c8702f60b9a9679516020f82362fa88f5a6bc1. These statements compare record-joining scopes and do not assert the unrestricted classical target.
