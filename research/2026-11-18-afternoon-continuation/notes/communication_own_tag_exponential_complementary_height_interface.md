# OHE30 — A classical own-tag exponential interface with complementary true receiving heights

**18 November 2026, version 1.** A declared auxiliary-law construction and complete exponential interface. It is distinct from CPB's tag-independent folded law. Every estimate below is proved on the new law itself. No occupation estimate or limiting drift is transferred between those two laws.

The construction removes folding from the native receiving increments while keeping the two exact raw own heights complementary. It does not prove a native horizon coercivity theorem. The corresponding general-population native premise remains open.

Sources read: inherited TSC `1e1aabb824239c92006303a1ae982093520012d7`; CER `3497bb3ca7f7c3adcc7d184638f8b8622dd57f94`; CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`; AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`; TLB30 `708bd7a5e10f52a39c3a62922daca86c32b8a112`; NGE30 `747000e8c1389ef9d089da3424450be41b9b50ab`; TLS30 `88e922e890756f21553d2cdbfba50f5104cdb297`; RSD30 `b97930a089b458deb5f6abd4ed54e82bea59f1c8`. The direct classical own-tag specialization was proposed by /root; its precise construction and use-points are verified here.

## 1. Classical input and the explicitly different rows

Fix a physical strip \([0,T_*]\), with its strict future buffer, and one classical sharp-family approximation \(W_j\) from CPB Section 1. It is smooth enough for its ordinary material derivative and full paired velocity generator, is bounded globally by \(C_{T_*}(1+R_j)^\alpha\), and approximates the same ancient sharp field on the \(2R_j\) box.

CPB's pointwise Pucci recovery supplies an algebraic comparison row \(k_j^*\in[\lambda,\Lambda]\) at every interior sending point such that
\[
 {\cal T}W_j+L_{k_j^*}W_j=g_j,\qquad |g_j|\le h_j,\qquad h_j\to0.
 \tag{1}
\]
This use of the recovered row is pointwise algebra, not a new original-law assumption.

Write
\[
 e_i=1-2i,\quad Y_{j,i}=i+e_iW_j,\quad
 D_j(t,z,w)=\delta_w^2W_j(t,z),
\]
\[
 m_0={\Lambda+\lambda\over2},\quad a_0={\Lambda\over2},
 \quad r_0(w)=\min(|w|^2,1),\quad
 \varepsilon(t)={\alpha^2\over(1+t)^2},
 \quad \psi(s)={s\over\sqrt{1+s^2}}.
\]
Define the actual rows on the extended state \((i,z)\) by
\[
 \boxed{\quad
 q_{j,i}(t,z,w)
 =m_0-e_i a_0\psi\!\left({D_j(t,z,w)\over
                                  \varepsilon(t)r_0(w)}\right).
 \quad}                                                   \tag{2}
\]
They are increment-even and continuous in the base for every nonzero mark. They satisfy
\[
 {\lambda\over2}\le q_{j,i}\le\Lambda+{\lambda\over2},
 \qquad q_{j,0}(t,z,w)+q_{j,1}(t,z,w)=\lambda+\Lambda.
 \tag{3}
\]
The last identity is at the SAME phase and mark. It is not an identity between two differently occupied posterior mean rows.

For every \(k\in[\lambda,\Lambda]\), every real \(D\) and \(\delta>0\),
\[
 e_i(q_i-k)D
 \le {\Lambda-\lambda\over2}|D|
       -{\Lambda\over2}|D|\psi(|D|/\delta)
 \le-{\lambda\over2}|D|+{\Lambda\over2}\delta.
 \tag{4}
\]
Here \(x[1-\psi(x/\delta)]\le\delta\) for \(x\ge0\). Pairing the full mark integral in (1) therefore gives
\[
 {\cal T}Y_{j,i}+L_{q_{j,i}}Y_{j,i}
 \le-{\lambda\over4}A_{W_j}(t,z)+e_j(t),
 \quad
 A_{W_j}=\int|\delta_w^2W_j|\,\nu(dw),
 \tag{5}
\]
where
\[
 e_j(t)=h_j+\eta_\alpha(t),\qquad
 \eta_\alpha(t)={\Lambda\over4}\varepsilon(t)
                    \int r_0(w)\nu(dw),
 \quad\int_0^{T_*}\eta_\alpha\le C\alpha^2.
\]
No cusp, branch choice, folded receiver or local-time correction occurs in (5).

## 2. Actual all-birth realization on the extended state

For each fixed \(j,i\), use the positive baseline \(\lambda/2\) and the finite-proposal approximations
\[
 q_{j,i,\rho}
 =\lambda/2+(q_{j,i}-\lambda/2)\mathbf1_{\{|w|>\rho\}}.
\]
Interlacing gives actual full stable paths for every birth. The generator error on each compact smooth phase test is \(O(\rho^{2-\sigma})\), uniformly in the sending phase. The same upper stable bound gives compact containment and the stopping-time increment bound.

Thus the same continuous-generator martingale-problem and all-birth selection argument used in CPB supplies an actual strong Markov family on
\(\{0,1\}\times\mathbb R^{2d}\), with the tag coordinate constant. The phase marginal alone is not asserted to have one tag-independent transition family. Uniqueness of the phase martingale problem is unnecessary.

Choose this family once on the physical strip, with the prescribed initial tagged law. Let \(\tau_j\) be its first exit from the true classical box. It is independent of the prospective observation horizon. Every original stable mark of this DECLARED \(q_{j,I}\) law, including the stopping mark and its unbounded receiver, is retained.

The fixed-\(j\) smooth-field formula and (5) give
\[
 dY_{j,I}=dM_j-dK_j+e_j(t)\,dt,\qquad
 dK_j\ge{\lambda\over4}A_{W_j}(t,Z_t)\,dt
 \tag{6}
\]
up to and including the true stopped endpoint. At this classical stage \(K_j\) can be taken to be the actual nonnegative drift density from (5). Its formula is not copied from the folded process.

AHB's deterministic range envelope and stable maximal moments apply to this law because they use only the common upper stable bound. The usual stopped expectation calculation pays its curvature and raw own-height deficit under this law. We will use the stronger barrier bounds below directly; no CPB clipped-label estimate is needed for the fine face.

## 3. The same time-scaled barrier gives source-free own heights

Use TLB's structural coefficient \(D\), exponent
\(0<\beta<\min(1,\sigma)\), and
\[
 B_\alpha(t,x,v)
 =D\alpha[\log(2+t)+R_t(x,v)^\beta],
\]
with
\[
 R_t^2=1+{|x-tv|^2\over(1+t)^{2+2/\sigma}}
                  +{|v|^2\over(1+t)^{2/\sigma}}.
\]
Assume \(\alpha\le\beta/2\) and \(\alpha\log(2+T_*)\) sufficiently small.

Pointwise \(Y_{j,i}\ge\min(W_j,1-W_j)\). Hence TLB's complete receiving comparison gives, for BOTH colors and all true receiving phases,
\[
 Y_{j,i}+B_\alpha
 \ge d_0\alpha R_t^\beta
       +d_0\alpha\log(2+t)-\delta_j
 \tag{7}
\]
after decreasing the structural positive constant if needed. Outside the approximation box the beta-power barrier dominates the original global cutoff amplitude at fixed alpha.

The barrier generator estimates are uniform for every row in (3):
\[
 {\cal T}B_\alpha\le{D\alpha\over2+t},\qquad
 |L_{q_{j,i}}B_\alpha|
  +\kappa\int|\delta_w^2B_\alpha|\nu(dw)
     \le {C_0D\alpha\over1+t},
 \tag{8}
\]
for one sufficiently large structural \(C_0\) and a fixed
\(0<\kappa\le\lambda/4\).

Use the SAME deterministic subtraction for both tags:
\[
 E_j(t)=\int_0^t e_j(s)\,ds
       +D\alpha\log{2+t\over2}
       +C_0D\alpha\log(1+t),
\qquad
 \widehat Y_{j,i}=Y_{j,i}+B_\alpha-E_j.
 \tag{9}
\]
Then on the actual tag-\(i\) law,
\[
 d\widehat Y_{j,I}
   =d\widehat M_j-d\widehat K_j,\qquad
 d\widehat K_j\ge dK_j,\qquad
 d\widehat K_j\ge
       \kappa\int|\delta_w^2\widehat Y_{j,I}|\nu(dw)\,dt .
 \tag{10}
\]
The last inequality uses
\(|\delta^2Y_{j,i}|=|\delta^2W_j|\) and (8).

There is no ordinary source-gradient debt. The change of row has already been declared in (2), and the entire barrier drift remains in the actual clock. No observation age enters the height, its law, or its clock.

For all sufficiently large classical stages at fixed alpha,
\[
 \widehat Y_{j,i}(t,z)
 \ge d_0\alpha R_t(z)^\beta
       -C_0'\alpha\log(2+T_*)-\delta_j-h_jT_* .
 \tag{11}
\]
The original compact initial law satisfies
\(E[\widehat Y_{j,I}(0)^+]\le C\alpha+o_j(1)\).
At any bounded stopping time of the already box-stopped process, (10)--(11) give
\[
 E\widehat K\le C\alpha[1+\log(2+T_*)]+o_j(1),\qquad
 E(\widehat Y)^+\le C\alpha[1+\log(2+T_*)]+o_j(1).
 \tag{12}
\]
The true receiving values are included. The beta-power growth is integrable under the stable upper bound since \(\beta<\sigma\).

## 4. Exact common-field constraints that folding had removed

For every phase, including every original receiving phase,
\[
 \boxed{\quad
 Y_{j,0}+Y_{j,1}=1,\qquad
 \widehat Y_{j,0}+\widehat Y_{j,1}
     =1+2B_\alpha-2E_j.
 \quad}                                                   \tag{13}
\]
Thus, with \(\delta=c\alpha\) and
\(u_i(z,w)=-\Delta_w\widehat Y_{j,i}(z)/\delta\),
\[
 \boxed{\quad
 u_0(z,w)+u_1(z,w)
       =-{2\Delta_wB_\alpha(z)\over c\alpha}.
 \quad}                                                   \tag{14}
\]
Both identities concern the same base and mark; they cannot be imposed on two independent differently located posterior senders.

The two phase weights obey the exact pointwise product relation
\[
 \Phi_0(t,z)\Phi_1(t,z)
 =\exp[-(1+2B_\alpha(t,z)-2E_j(t))/(c\alpha)],
 \qquad \Phi_i=e^{-\widehat Y_{j,i}/(c\alpha)}.
 \tag{15}
\]
For fixed strip and small alpha this product is exponentially small in \(1/\alpha\), up to the explicitly polynomial-in-horizon factor from \(E_j/\alpha\). Individual weights and individual true receiving increments are still kept in the current.

For two different phases the raw own sum is
\[
 Y_{j,0}(z_0)+Y_{j,1}(z_1)
       =1+W_j(z_0)-W_j(z_1),
 \tag{16}
\]
so the actual sharp modulus remains available for an opposite-color pair. These are useful extra structures, not a proof of a posterior-pair coercivity estimate.

## 5. All no-gray exponential interfaces remain valid

Fix \(c>0\) before alpha. From (11),
\[
 0<\Phi_i(t,z)\le
 C_c(2+T_*)^{C/c}\exp[-d_0R_t(z)^\beta/c].
 \tag{17}
\]
Consequently every polynomial weighted phase moment is bounded by the same polynomial-in-\(T_*\) estimate as NGE.

For each initial tag, the exponential of the source-free own height is a bounded submartingale, including its true box endpoint. Initial Jensen gives a positive weighted color mass independent of \(T_*\). The actual box weight is exponentially small in \(R_j^\beta\). Subtracting that endpoint weight therefore gives a positive live weighted color mass uniformly over the physical strip. A fixed weighted phase core follows exactly as in NGE.

These arguments require the submartingale formula under each conditional tag law, not a tag-independent phase transition.

Use the SAME independent RSD/RPG observation kernel for both colors. The global comparison
\[
 k_\zeta(y-a)\le C\zeta^{-1}(1+|a-b|)^M k_\zeta(y-b)
\]
and the actual weighted phase moments and cores yield NGE's all-output likelihood ratio. The proof is purely measure-theoretic for the two finite weighted priors; it never compares their physical transition kernels. Thus the actual raw-geometric derivatives are bounded globally.

Every true box receipt, including its overshoot, is paid at fixed alpha by its exponentially small weight times that derivative bound. At a population atom one uses the actual finite secant, retaining the post-removal cores and the same global weighted phase-moment estimate for the additional receiving mass. There is no artificial gray or opposite removal.

RSD's rare subdensity bound and its raw-power first-variation payment depend only on the common INDEPENDENT observation kernel and the actual weighted priors. They are unchanged. The required common observation channel is an auxiliary age channel; it does not require equal physical phase generators.

TLS likewise uses, for each color, the actual compressed dual profile, its global likelihood-ratio bound, Gaussian log-semiconvexity, and the original even row bounds. Its native signed-log inequality is valid separately for \(u_i\). It does not require \(u_0=u_1\), a common phase row, or an ordinary-posterior theorem. The same final short-section bound therefore holds.

## 6. The fine face is simpler: no wrong-label class is required

Let \(g=\alpha A\), but place NO stop there. A record is declared bad only in the estimate if its actual own modified height is greater than \(g\), or its independent normalized observation noise is outside the chosen good ball.

A good original color-0 input satisfies
\[
 \widehat Y_{j,0}\le g
 \ \Longrightarrow\ 
 W_j\le g+E_j-B_\alpha\le g+E_j.
\]
A good original color-1 input satisfies
\[
 \widehat Y_{j,1}\le g
 \ \Longrightarrow\
 W_j\ge1-g-E_j+B_\alpha\ge1-g-E_j.
 \tag{18}
\]
These implications hold at every phase, regardless of earlier crossings. There is no need to compare the current folded branch with the immutable tag.

At \(r_f=e^{-\sigma KA}\), two good inputs with a common output and normalized noises of size at most \(A\) have sharp kinetic distance at most \(CAe^{-KA}\). With \(K\) sufficiently large, \(A\gg1+\log(2+T_*)\), and the classical error sent to zero first, the sharp modulus excludes opposite good colors.

The high-own-height weighted mass is at most \(e^{-A/c}\), and the independent bad-noise mass is bounded by the total weighted mass times
\(Ce^{-c_0A^2}+C\zeta/A\).
The actual two-slot geometric fine risk therefore obeys
\[
 \boxed{\quad
 E_{\rm fine}\le C_{T_*,c,p}
       [\,e^{-pA/c}+\zeta^p+e^{-c_0pA^2}\,].
 \quad}                                                   \tag{19}
\]
The \(O(\alpha^p)\) wrong-fold-label term in NGE is unnecessary for this own-tag experiment. All high own heights and all actual jumps nevertheless remain in its native current.

For gamma zero, fixed \(c,B>0\), \(\zeta=e^{-BA}\), and
\(A=\sqrt{\log(1/\alpha)}\), every term in (19) vanishes. The coarse initial face, complete seed term, true box receipts and final short section have the same paid parameter order as EHC.

## 7. Exact native ledger and the remaining premise

Let \(\mu_i(t)\) be the actual tag-\(i\) population of the extended law before its original box exit, and \(\nu_i=\Phi_i\mu_i\). At an observation age \(r\), put
\[
 Q_i(y)=\int K_r(y-M_rz)\nu_i(dz),\quad
 F=Q_0^{1-p}Q_1^p,\quad
 b_i=F/Q_i,\quad
 G_i(z)=\int K_r(y-M_rz)b_i(y)\,dy.
\]
The actual native current is
\[
 \sum_i\omega_i\int\nu_i(dz)\int q_{j,i}(t,z,w)
       [\,e^{u_i(z,w)}G_i(z_w)-G_i(z)-u_i(z,w)G_i(z)\,]\nu(dw),
 \tag{20}
\]
plus the favorable actual clock
\[
 \sum_i\omega_i\int\Phi_iG_i\,d\widehat K_{j,i}/(c\alpha).
 \tag{21}
\]
Every row, receiving own height and clock is the declared one above. Finite regularizations precede full-mark limits; genuine box secants are subtracted only in the complete paid ledger.

An EN0-type integrated native-minus-Gaussian-copy bound FOR THIS EXPERIMENT would close the same conditional EHC argument, with the improved fine estimate (19). Folded EN0 is not automatically the own-tag statement, because both the phase law and the receiving height have changed.

No tag-independent physical Markov family, OPS continuation theorem, likelihood transfer from CPB, or equality of differently occupied mean rows is used in the proved interfaces. The new opportunity is the exact complementary common-field structure (13)--(16), together with the explicit monotone rows (2), in the still-unproved actual native horizon comparison.
