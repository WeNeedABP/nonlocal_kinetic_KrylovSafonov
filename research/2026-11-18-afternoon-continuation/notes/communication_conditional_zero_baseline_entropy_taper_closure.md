# CET30 — Conditional early-taper closure for a zero-baseline bounded-gradient entropy

**Version 2, 18 November 2026.** This note verifies the live-height source, two-endpoint native Bregman, true receiving, and fine-face ledger under a precise frozen Fisher-coercivity premise. The premise is NOT proved here.

**Current status of the proposed abrupt cap.** CPC30, frozen blob `288e680f38220506d5d708f96c0d6e0f999a1368`, refutes the uniform small-power frozen clock for the linear-through-origin cap of the geometric binary entropy. The abrupt cap is a refuted auxiliary candidate, not an instance of the hypothesis below. The conditional theorem is reusable only if another entropy family actually satisfies the displayed frozen estimate.

## 1. Native sharp-sequence setting

Use the original sharp-field contradiction sequence and the common CPB/RHI law, with immutable bit \(I=0,1\), actual original marks, and an early own-gray stop at height \(g\). The same path law and stop are used for every observation horizon. The classical approximation and true-box limits are taken at fixed sharp parameter \(\alpha\) before \(\alpha\downarrow0\).

The own folded height obeys
\[
 dH=dM-dK+e_j\,dt,\qquad dK\ge0,\qquad
 0\le e_j\le o_j(1)+C\alpha^2 .
                                                               \tag{1}
\]
All true stopping values are retained. Let
\[
 g=\alpha A,\qquad A\to\infty,\qquad
 A=o(\log(1/\alpha)).
                                                               \tag{2}
\]
A fixed honest phase fence may be chosen at radius \(\exp(M_*A)\), with \(M_*\) fixed sufficiently large. The actual negative overshoot moments give
\[
 \mathbb E(1+O_*/g)^k\le C_k
\]
for every fixed power used below.

Fix an integer \(m\ge2\) and put
\[
 \tau(H)=((g-H)_+/g)^m.
\]
Then \(\sqrt{\tau}\) is convex, \(-\tau'\ge0\), and the complete receiving Bregman remainder
\[
 B_\tau(H,H')=\tau(H')-\tau(H)-\tau'(H)(H'-H)
\]
satisfies the true native budget
\[
 \mathbb E\int_0^S\!\int B_\tau(H,H')q_t(w)
       \frac{dw\,dt}{|w|^{d+\sigma}}
 \le C_m\alpha/g.
                                                               \tag{3}
\]
This is a specialization of the universal convex budget: \(\tau''\) is bounded by a fixed multiple of the universal \(\Psi_{m-2,g}''\). In particular, (3) includes arbitrarily large actual receiving marks and the affine-tail cost when \(H'>g\). No first absolute height-increment estimate is used.

The tapered immutable colored priors at physical time \(s\) are
\[
 d\mu_i(s)=\tau(H_s)1_{\{I=i,\ s<S\}}\,d\mathbb P.
\]
They are observed with the exact backward Gaussian covariance of DFG28,
\[
 \Gamma(s,T)=2\theta\int_s^T(T-u)^{a_0}L_uL_u^T\,du,\quad
 L_u=(-uI,I)^T,\quad a_0=(2-\sigma)/\sigma,\quad r=T-s.
                                                               \tag{4}
\]
Its exact leverage is
\[
 \kappa_G^2=\|\Gamma(s,T)^{-1/2}L_s\|^2
       =(a_0+2)\theta^{-1}r^{-2/\sigma}.
                                                               \tag{5}
\]

## 2. The actual entropy hypothesis needed

For every \(A\), let \(h_A:[0,1]\to[0,\infty)\) be symmetric and concave, \(C^1\) up to the endpoints and smooth on the interior. Assume
\[
 h_A(0)=h_A(1)=0,\qquad h_A(1/2)\ge c_*>0 .
                                                               \tag{6}
\]
The degree-one risk is
\[
 F_A(P_0,P_1)=P h_A(u),\qquad P=P_0+P_1,\quad u=P_1/P,
 \qquad E_A=\int F_A\,dy .
\]
Its nonnegative first variations are
\[
 f_0=h_A(u)-u h_A'(u),\qquad
 f_1=h_A(u)+(1-u)h_A'(u).
\]
Assume
\[
 0\le f_i\le D_A,\qquad D_A=o(A).                             \tag{7}
\]
The endpoint zero and finite derivatives are essential: a pure-color receiving loss is exactly zero, while any other receiving loss is at most \(D_A\).

For positive Gaussian convolutions define the nonnegative heat Fisher form
\[
 {\cal V}_{L_s}
 =-\int\sum_{i,j=0}^1
   \partial_{ij}F_A(P_0,P_1)
   [L_s^T\nabla P_i]\cdot[L_s^T\nabla P_j]\,dy .
                                                               \tag{8}
\]
The actual Gaussian covariance derivative contributes exactly
\[
 (dE_A/ds)_{\rm copy}=-\theta r^{a_0}{\cal V}_{L_s}.
                                                               \tag{9}
\]

The REQUIRED frozen hypothesis is a uniform retained-Fisher estimate:
for every finite colored prior, every genuine increment-even sender row in the declared ellipticity range, and the same actual Gaussian covariance,
\[
 \boxed{\quad
 {\cal J}_{\rm frozen}
 \ge c_0\kappa_G^{\sigma-2}{\cal V}_{L_s}
       -a_* C_0\kappa_G^\sigma E_A .
 \quad}                                                     \tag{10}
\]
Here \(c_0,C_0\) are structural and independent of \(A\). The number \(a_*>0\) can be chosen sufficiently small, also independently of \(A\), so that Section 5 produces an exponent below one. A bound only for
\({\cal J}_{\rm frozen}-{\rm Dil}\) with no spare Fisher coefficient is not the stated hypothesis.

The same legal full-mark and Gaussian differentiation limits must hold for (10). If a nonsmooth entropy is proposed, it needs a smooth approximation satisfying (6)–(10) uniformly; an unspecified supergradient at a positive-measure corner is not a substitute.

For the original unmodified geometric entropy, DFG supplies a bound of form (10) with \(a_*=p\), but its first variations are unbounded. The proposed abrupt cap would have bounded derivatives and exact pure zero, but CPC30 refutes its claimed uniform small-power version of (10).

## 3. Exact two-endpoint live-height inequality

At one genuine mark, write \(G'=G(y-L_sw)\), \(G=G(y)\), \(H'\) for the true receiving height, and
\[
 J_G=\frac{(G'-G)^2}{G'+G}\ge0.
\]
For every \(0<\eta<1\), convexity of \(\sqrt{\tau}\) gives the pointwise inequality
\[
 \boxed{\begin{split}
 G'\tau(H')-G\tau(H)-G\tau'(H)(H'-H)
 \ge{}&\tau(H)(G'-G)-\eta\tau(H)J_G\\
 &-\eta^{-1}(G+G')B_\tau(H,H').
 \end{split}}                                               \tag{11}
\]
For a direct proof put \(a=\sqrt{\tau(H)}\), \(b=\sqrt{\tau(H')}\). Then
\(\tau'(H)(H'-H)\le2a(b-a)\) and
\(B_\tau(H,H')\ge(b-a)^2\).
The mixed term \(2(G'-G)a(b-a)\) is bounded by Young's inequality with denominator \(G+G'\), giving (11).

Multiply (11) by the CURRENT actual first variation \(f_i(y)\ge0\), then integrate the original colored senders and all original marks. The coefficient is held fixed only during the ordinary envelope calculation. No foreign optimized decision is differentiated.

The two endpoint kernels in the last term both normalize to one. Therefore (7) and (3) give its complete native mass bound
\[
 \mathbb E\int\!\!\int f_i(y)(G+G')B_\tau\,dy\,q_t(w)
                 \frac{dw\,dt}{|w|^{d+\sigma}}
 \le2D_A\,\mathbb E\int B_\tau q\nu\,dt
 \le C D_A\alpha/g.                                         \tag{12}
\]
This is a linear first-variation bound. It does not raise a fragmented exit or source measure to a sublinear power.

## 4. Gaussian opposite-mark contrast retains the physical current

Let \(R_\pm=G(y\pm L_sw)/G(y)\) and
\(b=w^TL_s^T\Gamma^{-1}L_sw\). The exact Gaussian product identity is
\[
 R_+R_-=e^{-b}.
\]
With \(j(R)=(R-1)^2/(R+1)\), elementary algebra gives
\[
 j(R_+)+j(R_-)
 =R_++R_--2+
   \frac{4(1-e^{-b})}{1+R_++R_-+e^{-b}}.
                                                               \tag{13}
\]
Pair the same original increment-even row. The last term is bounded by \(4\min(b,1)\), whose stable integral is \(C\kappa_G^\sigma\). Thus, at every sender,
\[
 \int J_G q\nu
 \le {\cal L}_{q,L_s}G+C_{\rm con}\kappa_G^\sigma G .
                                                               \tag{14}
\]
Multiply by the same \(\tau(H)f_i(y)\) and integrate. The first term is exactly the frozen physical risk current. The second uses Euler homogeneity,
\(\sum_iP_if_i=F_A\), and equals at most
\(C_{\rm con}\kappa_G^\sigma E_A\). Consequently the full tapered jump current is bounded below by
\[
 (1-\eta){\cal J}_{\rm frozen}
 -\eta C_{\rm con}\kappa_G^\sigma E_A
 -\eta^{-1}{\cal B}_A ,
                                                               \tag{15}
\]
where the total mass of \({\cal B}_A\) is bounded by the right side of (12).

The factor \((1-\eta)\) on the ENTIRE frozen physical current is retained. Taking \(\eta\) as a fixed numerical constant would add an adverse clock with no small \(a_*\) factor. We instead choose \(\eta\) proportional to \(a_*\).

## 5. Conditional absorption of the actual Gaussian derivative

Choose \(\eta=a_*\le1/4\). First choose \(\theta>0\), structurally, so small that
\[
 \frac34c_0(a_0+2)^{(\sigma-2)/2}
       \theta^{(2-\sigma)/2}\ge2\theta .
                                                               \tag{16}
\]
Then (5), (9), (10), and (15) leave a nonnegative Fisher term and an adverse clock bounded by
\[
 \gamma\,E_A/r,\qquad
 \gamma=
 a_*(C_0+C_{\rm con})
 \left(\frac{a_0+2}{\theta}\right)^{\sigma/2}.
                                                               \tag{17}
\]
The hypothesis requires that \(a_*\) can be chosen so small that
\[
 0<\gamma<1.
\]
All parameters in (16)–(17) are fixed before \(A\to\infty\).

The actual live identity now has the conditional inequality
\[
 dE_A
 \ge d{\cal C}_{K,A}
       +\theta r^{a_0}{\cal V}_{L_s}\,ds
       -\frac{\gamma E_A}{r}\,ds
       -\eta^{-1}d{\cal B}_A
       -d{\cal S}_A-dD_A^{\rm true},
                                                               \tag{18}
\]
where
\[
 d{\cal C}_{K,A}
 =\mathbb E\int G f_I[-\tau'(H)]\,dy\,dK\ge0.
\]
The actual height source has total mass
\[
 \|{\cal S}_A\|\le C D_A\alpha^2/g.
                                                               \tag{19}
\]
There is no altered physical row and no auxiliary continuation. The covariance derivative is the exact one in (4), and has already been absorbed.

## 6. Horizon averaging pays every native source and true sink

Multiply (18) by \(r^{-\gamma}\). Since \(dr/ds=-1\), the derivative of the weight cancels the adverse clock exactly:
\[
 d(r^{-\gamma}E_A)
 \ge-r^{-\gamma}\big[
       \eta^{-1}d{\cal B}_A+d{\cal S}_A+dD_A^{\rm true}
       \big].
                                                               \tag{20}
\]
Retaining the two nonnegative terms would only improve this inequality.

Now integrate terminal horizon \(T\) over a fixed bounded interval with positive lower endpoint. The original stopping rule, height, mark measure, and source do not depend on \(T\). For any actual event at physical time \(s\),
\[
 \int_{\{T>s+r_f\}}(T-s)^{-\gamma}\,dT
 \le\frac{C}{1-\gamma}.                                      \tag{21}
\]
Thus (12) and (19) give
\[
 \int_T\int r^{-\gamma}
        [\eta^{-1}d{\cal B}_A+d{\cal S}_A]
 \le C_\eta D_A\left(\frac{\alpha}{g}
                         +\frac{\alpha^2}{g}\right)
 =O(D_A/A)=o(1).
                                                               \tag{22}
\]
There is NO additional age factor \(r^{-1}\) attached to this native measure.

At a true middle-gray receiver, \(\tau(H')=0\) exactly, so its receiving colored mass and its loss are zero. At an opposite or phase/box receiver, the actual first variation is bounded by \(D_A\), hence the full receiving debit is at most
\(D_A\tau(H')\). Raw moments give the usual
\(C D_A\sqrt{\alpha}\) opposite price; the honest phase and true-box probabilities are chosen to make their analogous raw-moment prices vanish. Equation (21) pays their complete horizon weights.

This remains valid for finite population removals. The degree-one concave risk has globally bounded nonnegative first variations, so its exact finite secant is bounded by \(D_A\) times the removed tapered mass. There is no rare-output inverse, no unbounded derivative, and no sum of fractional powers of separate deaths. Initial and deterministic-time removal atoms use these exact secants.

## 7. Fine pure zero and coarse positivity

Take the fine age
\[
 r_f=e^{-\sigma K_*A}
\]
with a fixed sufficiently large \(K_*\). On the good Gaussian-noise event, normalized noise is at most \(e^{kA}\), where \(0<k<K_*\) is fixed. The corresponding fine kinetic phase distance is at most \(C e^{-(K_*-k)A}\). Choose the strict margin so that its \(\alpha\)-power is less than \(1-2g\), after the already authorized fixed-\(\alpha\) classical limit.

Two original live colors then cannot contribute GOOD inputs to the same fine output: their own field values differ by more than \(1-2g\). With only one good color, (6) gives an EXACT pure-color zero. The bad Gaussian-noise mass is at most
\(\exp[-c e^{2kA}]\), and the fixed raw taper moments remain bounded. The bounded first variations therefore give
\[
 E_A(T-r_f,T)\le C D_A e^{-c e^{2kA}}+o_j(1),
\]
hence
\[
 r_f^{-\gamma}E_A(T-r_f,T)\longrightarrow0.                  \tag{23}
\]
There is no additive regularization baseline or noisy-label entropy floor.

At a coarse horizon in a fixed positive interval, the two original near-bit anchors have a fixed Gaussian overlap, and \(\tau(H_0)\to1\). Symmetry, concavity, and \(h_A(1/2)\ge c_*\) give a uniform positive coarse risk on a fixed overlap portion. Thus
\[
 \int_T T^{-\gamma}E_A(0,T)\,dT\ge c_0'>0
                                                               \tag{24}
\]
for sufficiently small \(\alpha\).

Equations (20)–(24) contradict one another. Therefore the established sharp-sequence reduction would prove the desired interior Hölder estimate IF an entropy family satisfying (6)–(10) exists for every fixed ellipticity tuple.

## 8. What is proved and what is not

The native early-taper source/receiver ledger is complete under the retained-Fisher premise (10). In particular it verifies:

1. the actual two-endpoint Bregman price \(D_A\alpha/g\);
2. the need to choose the GBC contrast parameter proportional to the small frozen clock parameter;
3. the exact covariance derivative and the remaining Fisher margin;
4. horizon averaging with no extra singular age factor;
5. literal zero at true gray receivers;
6. linear full receiving prices for all other true exits and population atoms;
7. an exact pure-color fine zero and a positive coarse face.

For an abrupt cap at posterior \(\epsilon=A^{-b}\), its formal derivative scale would be \(D_A\asymp A^{b(1-p)}\), so the live ledger requires only \(b(1-p)<1\). This attractive arithmetic does NOT establish its frozen coercivity. CPC30 proves the obstruction caused by its junction curvature; no uniform small-\(p\) current should be attributed to that abrupt cap.

The remaining mathematical obligation is exactly to prove (10), with bounded first variations and exact endpoint zero, for an admissible entropy family — or to replace it by a field-dependent frozen estimate whose additional error is actually paid in the native ledger. The unrestricted target remains unresolved here.

### Provenance

DFG28 frozen retained-Fisher source:
`6c45f5ef67f64b5b5614a29d4c998a536cff4dde`.

GBC30 two-endpoint and Gaussian opposite-ratio identity:
`75938f0c5391498ee283f78d9a18ec1b32963c8e`.

ETP30 early-gray taper and fine geometry:
`20486e40ead791c69f849ca896fa73d73ca697d1`.

The capped zero-baseline entropy proposal was made by the root branch in this window. Its frozen premise is separate from the conditional live ledger proved in this note.

Version 2 changes only the cap-candidate status and adds the frozen CPC obstruction reference. The conditional native proof is unchanged from v1 and is covered by audit `4454485ebdebb908c44a540d59e3cfd72948c670`.
