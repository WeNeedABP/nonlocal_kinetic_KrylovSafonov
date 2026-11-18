# TNC30 — A full-stable instantaneous cancellation test for the positive-height TPG sector

Date: 2026-11-18 UTC. Author: /root/repository_identity.
Status: rigorous local-current calibration with one smooth common height field and one constant even stable row. **This is not a counterexample to the repository's target, to a full ancient native field, or to a same-law horizon-averaged criterion.**

Inputs compared: TPG30 `8c71fd220d143c1c69d4d6821e0a279fa8c14284`, EXF30 `6fe0555e0dee5c89d2d8d5bba56a63417317ba65`, SCF30 `3401120582cbbfda9dae3f79984671181e4d4796`, and HAC30 `c2fe564e6dccbd79b345dd53fe6240a75e1872eb`.

The point is precise: a universal instantaneous native Gaussian lower bound with only an \(O(1)/r\) relative clock cannot follow from the same-time sharp modulus, the sending curvature/fold work, and the local equation at the sending support. Genuine future-field or integrated-law information is necessary.

## 1. One bounded smooth field and genuine stopping

Work in \(d=1\), \(0<\sigma<2\), with a constant even row \(q_0>0\). Let \(B\in C^\infty(\mathbb R;[0,1])\) be nondecreasing, equal to zero on \(x\le0\), equal to one on \(x\ge1\), and Lipschitz with fixed constant \(L\).

Fix
\[
c=\frac34,\qquad a=\frac3{10},\qquad
0<g<\frac1{10},\qquad k>0,
\]
and define the time-independent common field
\[
W(x,v)=cg+(1-2cg)B(x)+ag\tanh(kv).
\tag{1}
\]
It takes values in
\[
[(c-a)g,\,1-(c-a)g]\subset(0,1).
\]
Start equal positive colored masses at
\[
z_0=(0,0),\qquad z_1=(1,0).
\]
Their raw own heights are both \(cg\). Use the actual kinetic stable law and the honest own-height stop
\[
S_i=\inf\{t\ge0:Y_i(X_t,V_t)\ge g\},
\quad Y_0=W,\quad Y_1=1-W.
\tag{2}
\]
No row or future path is changed.

At either sending atom, all velocity receivers remain on the same fold branch, because \(cg\pm ag\subset(0,1/2)\) and its reflected interval is above \(1/2\). The actual receiving own heights are
\[
Y_0(0,w)=g[c+a\tanh(kw)],\qquad
Y_1(1,w)=g[c-a\tanh(kw)].
\tag{3}
\]
Every marked receiver above the threshold in (2) is a genuine zero-loss gray receiver. At these senders,
\[
\delta_w^2W=0,\qquad \delta_w^2H=0,\qquad R_w=0
\quad\text{for EVERY }w,
\tag{4}
\]
and
\[
(\partial_t+v\partial_x)W=L_{q_0}W=0.
\tag{5}
\]
Thus the original absolute curvature, paired fold work, and local equation residual all vanish at the sending support. This does not say that \(W\) solves the kinetic equation away from that support.

## 2. The actual TPG loss reduces exactly to a tapered raw risk

Fix integers \(m\ge3,\ell\ge\max(3,m-1)\), and \(0<p<1/2\). Since every receiving own height in (3) is positive, the TPG loss is exactly
\[
L_b(H/g)=b^m(1-H/g)_+^\ell .
\]
At a killed gray receiver this is zero for every \(b\). Therefore the real stopped receiving multiplier for color zero, relative to its sending multiplier, is
\[
A_\ell(kw)
=\left[1-\rho\tanh(kw)\right]_+^\ell,
\qquad
\rho=\frac{a}{1-c}=\frac65.
\tag{6}
\]
For color one it is \(A_\ell(-kw)\). In particular, it is identically zero for
\(kw\ge s_*=\operatorname{arctanh}(5/6)\); it is bounded by \((1+\rho)^\ell\) on the negative half-line.

Observe the two atoms with the compatible pure Gaussian at age \(r\):
\[
\Omega_r=2\theta r^{b}
\begin{pmatrix}
r^2/(b+2)&r/(b+1)\\
r/(b+1)&1/b
\end{pmatrix},
\qquad b=2/\sigma,\quad \theta>0.
\tag{7}
\]
The free-chart separation is \(L_0=(1,0)\), and a real velocity mark shifts the observation signal by \(D_rw=(rw,w)\).

Let \(f_i\) be the two unweighted observed Gaussian densities, including their equal masses, and put
\[
R_p(f_0,f_1)=(f_0+f_1)^{1-2p}f_0^pf_1^p.
\]
The initial optimized TPG risk is exactly
\[
E=(1-c)^\ell\int R_p.
\tag{8}
\]
The power \(m\) cancels from this positive-height variational formula.

## 3. Exact first-variation ratios and all stable marks

Write \(s=\log(f_1/f_0)\). The color-zero first variation is
\[
R_{p,0}
=\chi_p(s)
=e^{ps}(1+e^s)^{-2p}\bigl[(1-p)+pe^s\bigr].
\tag{9}
\]
The color-one derivative is \(\chi_p(-s)\). Direct differentiation, or concavity and Euler homogeneity, gives
\[
0\le(\log\chi_p)'(s)\le1,\qquad
|(\log\chi_p)''(s)|\le C
\tag{10}
\]
uniformly for \(0<p\le1/3\). For example,
\[
(\log\chi_p)'=
p-\frac{2pe^s}{1+e^s}
+\frac{pe^s}{(1-p)+pe^s},
\]
whose nonnegative numerator after division by \(p\) is
\((1-p)+2pe^s+(1-p)e^{2s}\).
The second logarithmic derivative is a sum of two bounded logistic derivatives.

Define the actual observation score
\[
d_r=D_r^{\mathsf T}\Omega_r^{-1}L_0
=\frac{(b+1)(b+2)}{2\theta}\,r^{-b-1}>0,
\tag{11}
\]
and choose the one native field parameter \(k=d_r\) for this single-age test.

Changing the receiving output variable in the exact held-optimizer current gives the color-zero factor
\[
F_{p,s}(u)
=A_\ell(u)\frac{\chi_p(s+u)}{\chi_p(s)},
\qquad u=d_rw.
\tag{12}
\]
For color one use the reflected expression. The same original field and row are retained.

For \(u\le0\), monotonicity in (10) gives
\(F_{p,s}(u)\le(1+\rho)^\ell\).
For \(0\le u\le s_*\), the ratio is at most \(e^{s_*}\); for \(u\ge s_*\), the factor is zero. Thus \(F\) is uniformly bounded. On \(|u|\le1\), (10), the fixed smooth taper, and \(\ell\ge3\) give \(|F''|\le C_\ell\). Since \(F(0)=1\),
\[
|F(u)+F(-u)-2|
\le C_\ell\min(u^2,1).
\tag{13}
\]
This is a full even-mark estimate, with no surviving-tail truncation.

Integrating (13) against \(q_0|w|^{-1-\sigma}dw/2\) and using Euler's identity
\[
R_{p,0}f_0+R_{p,1}f_1=R_p
\]
proves the complete physical-current bound
\[
|J_{\rm native}|
\le C_{\ell,\sigma,q_0}|d_r|^\sigma E.
\tag{14}
\]
The original receiving term, the true zero gray loss, and the original paired stable tail are all included.

## 4. The actual Gaussian copy is much larger at small age

Let
\[
z_r^2=L_0^{\mathsf T}\Omega_r^{-1}L_0
=\frac{(b+2)(b+1)^2}{2\theta}\,r^{-b-2}.
\tag{15}
\]
For the equal-mass raw Gaussian risk, the audited SCF identity gives
\[
\frac{Q(z)}{z^2}\in[p/2,p(1-p)],
\qquad Q(z)=-z\,\partial_z\log\int R_p.
\tag{16}
\]
Here both physical sending velocities are zero, so the free-chart separation stays \(L_0\) under the deterministic motion at the evaluation time. The actual covariance derivative therefore yields
\[
J_{\rm copy}
=-\left(1+\frac1\sigma\right)\frac{Q(z_r)}rE
\le
-\frac p2\left(1+\frac1\sigma\right)\frac{z_r^2}{r}E .
\tag{17}
\]

The ratio of the positive upper bound in (14) to the magnitude in (17) tends to zero:
\[
\frac{|d_r|^\sigma}{z_r^2/r}
=C_{\sigma,\theta}\,
 r^{\,1+2/\sigma-\sigma}\longrightarrow0,
\tag{18}
\]
because \(1+2/\sigma-\sigma=(2-\sigma)(1+\sigma)/\sigma>0\).
Consequently, for every fixed proposed relative clock constant \(\Gamma\), sufficiently small \(r\) gives
\[
J_{\rm native}+J_{\rm copy}<-\frac{\Gamma}{r}E.
\tag{19}
\]
This also refutes a universal instantaneous retained-frozen-Fisher claim for this local class. Increasing the fixed polynomial power \(m\) does not alter (18).

## 5. The calculation can be made on an actual stopped law

The test is not an independently assigned receiver table. The smooth common field (1), one constant-row kinetic stable process, and the genuine stop (2) define all receivers.

For a live color-zero record, \(B\ge0\) implies
\(V\le s_*/k\), and the stop condition also bounds \(B(X)\) strictly away from one, hence bounds \(X\) from above. For color one, \(B\le1\) gives the reflected lower bounds on \(V\) and \(X\). At the evaluation age, the scalar score of the free-chart signal is
\[
L_0^{\mathsf T}\Omega_r^{-1}(X+rV,V),
\]
whose coefficients of both \(X\) and \(V\) are positive. Thus the relevant growing first-variation direction is bounded on each live region. The held decision functional is integrable; it can equivalently be computed first on finite annuli and compact localizations and then passed using (13).

At time zero, the exact held-optimizer derivative is (14) plus (17), because the height material tangent and drift in (5) vanish. Concavity of the envelope gives the corresponding upper Dini derivative bound for the optimized risk. One may also restrict this conclusion to the explicitly computed instantaneous held-optimizer block; inequality (19) already rules out a lower estimate on that block.

This actual stopped experiment still is NOT a CPB sharp-failure law on an entire future strip: the field (1) has not been asserted to solve the kinetic equation away from the two sending states.

## 6. Compatibility with a sharp same-time modulus and small ordinary native input

Let \(\beta=\alpha/(1+\sigma)\) and
\[
\rho((x,v),(x',v'))
=\max(|v-v'|,|x-x'|^{1/(1+\sigma)}).
\]
Since \(B\) is bounded by one and Lipschitz with constant \(L\), its beta-Hölder seminorm is at most \(L^\beta\). The alpha-Hölder seminorm of \(\tanh(kv)\) is at most \(2^{1-\alpha}k^\alpha\). Therefore
\[
[W]_{C^\alpha_\rho}
\le(1-2cg)L^\beta+ag\,2^{1-\alpha}k^\alpha.
\tag{20}
\]
Choose \(g=\alpha A\), \(A\to\infty\), \(\alpha A\to0\), and \(r=e^{-KA}\) with fixed \(K>0\). Then \(k^\alpha\to1\), so eventually it is at most two, and the right side of (20) is
\[
\le1-\frac3{10}g+C\alpha\le1.
\]
The sending pair has near-contact deficit \(2cg\to0\). Equations (4)--(5) still hold exactly. The field takes values in \((0,1)\), so no range overshoot is used.

If desired, scale the total live mass to \(A^{-1}\). Its ordinary own-height first moment is then \(cg/A=c\alpha\), while every relative current ratio above is unchanged by homogeneity. This is a subprobability local calibration; no claim is made that this precise population is reached from the prescribed sharp-anchor initial law.

There is no full ancient spacetime modulus or global homogeneous PDE claim in this construction.

## 7. What the test rules out, and what it leaves open

The full stable physical block can be finite and much smaller than the true backward Gaussian copy even with a common smooth height field, one constant even row, honest zero-loss gray receivers, a sharp same-time modulus, and zero sending curvature/fold work. Therefore a proof of an instantaneous native Fisher inequality needs more than those local inputs.

The construction selects the native velocity scale for one observation age. It does not refit that scale within one horizon average, and it does not contradict HAC's absolute far-separation budget or a same-law integrated criterion. Nor does it treat the rare-seed kernel automatically: that requires its own complete signed-current limit.

The exact unrestricted Hölder target remains open. A valid route may use the entire genuine future-field equation, actual attainable occupation, or an integrated common-horizon reserve in a way that is absent from this diagnostic.
