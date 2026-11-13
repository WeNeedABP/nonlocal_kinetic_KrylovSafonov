# Product-birth calibration: receiving loss does not control raw polynomial multiplication

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **PBC**, version 1.
Status: exact auxiliary calibration, not a target counterexample.

This records the limit of one tempting use of SPC's retained receiving form.
Even at a genuine product birth and a constant original row, that form plus
the small physical energy cannot uniformly control multiplication by velocity
on all polynomials. This does not refute an estimate for the ACTUAL optimal
regression or for its score-weighted raising current.

## 1. An exact admissible product-birth calculation

Work in dimension one, fix 0<sigma<2, m=1+sigma, and 0<beta<1.
Take the original even row q=1 (any fixed positive constant only changes
constants), original receiver
\[
 r_0(v)=c_0\langle v\rangle^{-m},\quad
 g(v)=e^{-\langle v\rangle^\beta},\quad
 \eta_g(v)=a_0^{-1}r_0(v)g(v),\quad a_0=\int r_0g.
\]
This is the same type of genuine original product receiver and its
endpoint-weighted version used in SPC/SPC-G. The natural row is
\(Q(v,w)=g(v+w)/g(v)\).

Freeze any artificial Y at zero for this raw velocity graph test.
For label i=0 and an arbitrary polynomial P, the integrated retained
large receiving form is exactly
\[
 \begin{split}
 {\mathscr R}_{lg}(P)
 &=\int\eta_g(v)dv\int_{|w|>1}
                  Q(v,w)|P(v+w)|^2|w|^{-m}dw\\
 &=a_0^{-1}\int g(y)|P(y)|^2
                  (r_0*j)(y)dy,\qquad
 j(w)=1_{\{|w|>1\}}|w|^{-m}.
 \end{split}
 \tag{PBC1}
\]
Both r0 and j are integrable. There are fixed positive constants with
\[
 c r_0(y)\le(r_0*j)(y)\le C r_0(y)\quad\hbox{for all }y.
 \tag{PBC2}
\]
For the upper bound at large |y| split the convolution into
|v|>=|y|/2 and its complement. In the first part
r0(v)<=C r0(y) and j is integrable; in the second part
|y-v|>=|y|/2, so j(y-v)<=C r0(y) and r0 is integrable.
On a compact y set use bounded r0 and its positive compact minimum.
For the lower bound at large |y| restrict |v|<=1; on a fixed compact
y set restrict w to a fixed far annulus. All receivers remain literal.

Consequently
\[
 c\|P\|_{L^2(\eta_g)}^2
 \le {\mathscr R}_{lg}(P)
 \le C\|P\|_{L^2(\eta_g)}^2
 \tag{PBC3}
\]
with constants independent of polynomial degree.

## 2. Monomials separate multiplication from both favorable forms

Put \(P_N(v)=v^N\) and \(M_k=\int|v|^k\eta_g(v)dv\).
Elementary Laplace asymptotics give
\[
 M_k\sim \frac{2c_0}{a_0\beta}
          \Gamma\!\left(\frac{k-m+1}{\beta}\right)
 \quad(k\to\infty).
 \tag{PBC4}
\]
Indeed r0(v)/(c0|v|^(-m)) tends to one, while
\(\langle v\rangle^\beta-|v|^\beta\to0\). The compact-velocity part
is negligible as k grows. On the tail the substitution u=v^beta
gives the gamma integral. The ratio asymptotics follow either from
that same Laplace concentration at \(v\sim(k/\beta)^{1/\beta}\)
or from Stirling's formula:
\[
 \frac{M_{2N+2}}{M_{2N}}\sim (2N/\beta)^{2/\beta}\to\infty,\qquad
 \frac{M_{2N-2}}{M_{2N}}\sim (2N/\beta)^{-2/\beta}.
 \tag{PBC5}
\]

The integrated small physical energy satisfies
\[
 \begin{split}
 {\mathscr D}_{sm}(P_N)
 &=\int\eta_g(v)dv\int_{|w|\le1}
        Q(v,w)|(v+w)^N-v^N|^2|w|^{-m}dw\\
 &\le C N^2\int (|v|+1)^{2N-2}\eta_g(v)dv .
 \end{split}
 \tag{PBC6}
\]
Here g(v+w)/g(v) is uniformly bounded on |w|<=1, and
\(|(v+w)^N-v^N|\le N|w|(|v|+1)^{N-1}\).
The remaining stable second moment is finite since sigma<2.

For completeness the unit shift does not spoil the large-degree scale.
Choose any a with 1<a<1/beta. On |v|>=N^a,
\[
 (|v|+1)^{2N-2}
 \le |v|^{2N-2}e^{2N/|v|}
       =(1+o(1))|v|^{2N-2}.
\]
On |v|<N^a its integral is at most (N^a+1)^(2N-2), which is
exponentially negligible compared with M_(2N-2), by PBC4 and a<1/beta.
Thus PBC5--6 give
\[
 \frac{{\mathscr D}_{sm}(P_N)}{\|P_N\|_{L^2(\eta_g)}^2}
       \le C N^{\,2-2/\beta}(1+o(1))\longrightarrow0.
 \tag{PBC7}
\]
In contrast
\[
 \frac{\|vP_N\|_{L^2(\eta_g)}^2}
      {\|P_N\|_{L^2(\eta_g)}^2}
       \sim(2N/\beta)^{2/\beta}\longrightarrow\infty.
\]

It follows that there is NO degree-independent constant C for
\[
 \|vP\|_{L^2(\eta_g)}^2
 \le C\{\|P\|_{L^2(\eta_g)}^2
              +{\mathscr D}_{sm}(P)+{\mathscr R}_{lg}(P)\}
 \tag{PBC8}
\]
over all polynomials, even in this constant-row genuine product-birth
calibration.

## 3. Exact scope

PBC8 tests a GENERIC raw multiplication graph bound. It does not identify
P_N with the conditional least-squares predictor of a bounded native bit,
does not omit the actual observation score from a claimed transport
formula, and is not a counterexample to the original Hölder target.

In particular the exact RGT transport pairs the raising term with
\(S^\rho=\tau^{-1}\nabla\log\rho(Y)\). The score may decay where a raw
multiplication norm grows. An estimate using this actual correlation,
degree gains, source labels, or the special regression normal equations
is not contradicted by PBC. Those are the remaining plausible routes.

Sources reconstructed directly:
- SPC 1e1b06e24fc87de902e1325ee228a517ba72051d and its audit
  3a29c1e0905034fa5076f0f29f3d6a774a54cfdd.
- SPC-G e489322fab3867442e0928e481de3d1d6f650e41, for the exact
  retained forms; no unproved global identity is used in this calibration.
- RGT ce5264a2e26769d4514cd6e10f24a6d9eeaa38ff, only for the scope
  distinction in this final paragraph.
