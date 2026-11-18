# NGE30 — No gray stop: weighted phase moments, legal box receipts, and a pure-color fine face

**18 November 2026, version 1.** Proposed complete exponential interface; independent audit requested. The only death is the original genuine classical box exit. All gray and opposite jumps remain in the original native current. This removes the artificial gray-receipt parameter condition from EPR30, but does not prove general-population native horizon coercivity.

Sources: CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`, especially CPB11--12; AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`; TLB30 `708bd7a5e10f52a39c3a62922daca86c32b8a112` and independent review `02b0261c001fc09d9aa210495387f45a8db8b87d`; LAB30 `537b1de9aae40b7577f352c5d6d2f5edbd1eeda6`; RSD30 `b97930a089b458deb5f6abd4ed54e82bea59f1c8`; EPR30 `22e95d47ac3da2c5960677cf964a88578719cc61`. Root proposed removing the gray stop and replacing compact support by the coercive exponential weight; the exact prior-ratio and fine-face proof is written here.

## 1. Same original law and only its true classical box exit

Use TLB's actual modified folded height
\[
 \widehat H_j=H_j+B_\alpha-E_j,\qquad H_j=\min(W_j,1-W_j),
\]
on the original common CPB law, before its true box exit \(\tau_j\). There is NO additional own-color or folded-gray stop. The immutable initial bit \(I\) is retained through every opposite jump.

Fix a finite strip \([0,T_*]\) and \(c>0\) before alpha. TLB applies under
\(\alpha\log(2+T_*)\le c_\sigma\), and yields
\[
 d\widehat H_j=d\widehat M_j-d\widehat K_j,\qquad
 d\widehat K_j\ge dK_j .
 \tag{1}
\]
Its stronger coercive comparison, not only its uniform lower bound, gives for all sufficiently large \(j\)
\[
 \widehat H_j(t,z)\ge
 d_0\alpha R_t(z)^\beta-C_0\alpha\log(2+T_*)-\delta_j-h_jT_*,
 \tag{2}
\]
where \(d_0,C_0>0\) are structural and
\[
 R_t(z)^2=1+\frac{|x-tv|^2}{(1+t)^{2+2/\sigma}}
                       +\frac{|v|^2}{(1+t)^{2/\sigma}}.
\]
The inequality is global, including all true receiving overshoots. Choose the fixed-alpha classical stages so that \(\delta_j+h_jT_*\le\alpha\).

Put
\[
 \Phi_c(h)=e^{-h/(c\alpha)} .
\]
Equation (2) gives the pointwise estimate
\[
 \boxed{\quad
 \Phi_c(\widehat H_j(t,z))
 \le C_c(2+T_*)^{C_0/c}
               \exp[-d_0R_t(z)^\beta/c].
 \quad}                                                   \tag{3}
\]
This is the key replacement for a hard support cutoff. In particular
\(\Phi_c\le M_{T_*,c}=C_c(2+T_*)^{C_0/c}\), at every sender and receiver.

All statements below first hold at fixed alpha, \(T_*,c\) and sufficiently large \(j\); the prescribed classical limit is taken before alpha decreases.

## 2. All weighted phase moments and fixed weighted color cores

Let \(\mu_i(t)\) be the actual original-color population still alive before \(\tau_j\), and define
\[
 d\nu_i(t,z)=
   \Phi_c(\widehat H_j(t,z))\,d\mu_i(t,z).
\]
The physical phase norm on \([0,T_*]\) obeys
\[
 1+|x|+|v|\le C(2+T_*)^{1+1/\sigma}R_t.
\]
For every fixed \(q\ge0\), (3) therefore gives
\[
 \boxed{\quad
 \int (1+|x|+|v|)^q\,d\nu_i(t)
 \le C_{c,q}(2+T_*)^{C_0/c+q(1+1/\sigma)} .
 \quad}                                                   \tag{4}
\]
It is enough to maximize \(R^q e^{-d_0R^\beta/c}\) over \(R\ge1\).
No ordinary phase density or latent unweighted \(q\)-moment is assumed.

The exponential of the source-free height is a bounded submartingale on the localized strip, including its full true endpoint. The compact original initial law and its \(O(\alpha)\) initial own-height error give, under each nontrivial color,
\[
 E[\Phi_c(\widehat H_j(0));I=i]\ge
             \pi_i e^{-C_{\rm init}/c}=:m_{i,c}>0 .
 \tag{5}
\]
The constants are independent of \(T_*\), since TLB's barrier coefficient and its initial value are fixed structurally.

At an actual box receiver, (2) and the fact that
\(R_t\ge cR_j/(1+T_*)^{1+1/\sigma}\) imply
\[
 \Phi_c(\widehat H_j(\tau_j))
 \le C_{T_*,c}
  \exp\!\left[-{d_1R_j^\beta\over
                 c(1+T_*)^{\beta(1+1/\sigma)}}\right].
 \tag{6}
\]
The original global cutoff term \(C_{T_*}R_j^\alpha\) is absorbed for large \(j\), because \(\beta>\alpha\). Thus, by subtracting the actual stopped box weight from the submartingale expectation,
\[
 \boxed{\quad
 \int d\nu_i(t)\ge m_{i,c}/2,\qquad t\le T_*,
 \quad}
 \tag{7}
\]
for sufficiently large \(j\). There is no gray or opposite population deletion.

A fixed weighted core follows from (3) and (7). Choose \(R_{\rm core}\), depending only on \(T_*,c\) and the fixed initial masses, so that
\[
 \int_{\{R_t>R_{\rm core}\}}d\nu_i\le m_{i,c}/4 .
\]
For instance \(R_{\rm core}^\beta\) need only be a fixed multiple of
\(\log(2+T_*)+C_{\rm init}+c|\log\pi_*|+1\). Then each color has weighted mass at least \(m_{i,c}/4\) in that core. The core is only used in an estimate; no genuine path is stopped there.

## 3. All-output likelihood ratios from moments, without compact live support

Use the SAME actual RSD/RPG Gaussian-plus-seed observation as before, with normalized density
\[
 c\zeta q_M(y)\le k_\zeta(y)\le Cq_M(y),
 \qquad q_M(y)=c_M(1+|y|^2)^{-M/2},
 \quad0<\zeta\le\zeta_0 .
 \tag{8}
\]
The constants retain the fixed Gaussian amplitude and structural tail exponent. They do not depend on alpha or the height parameter \(c\).

For any two normalized phase means \(a,b\),
\[
 k_\zeta(y-a)\le
 C\zeta^{-1}(1+|a-b|)^M k_\zeta(y-b).
 \tag{9}
\]
At physical time \(t<T\), \(r=T-t\), let \(a_{t,T}(z)\) be the actual normalized forecast mean. It obeys
\[
 |a_{t,T}(z)|\le C(2+T_*)^{1+1/\sigma}
                   (1+r^{-1-1/\sigma})R_t(z).
 \tag{10}
\]

Fix any \(b=a_{t,T}(z_b)\) from the weighted core of color \(j\). Integrating (9) against the entire weighted color-\(i\) population gives
\[
 Q_i(y)\le C\zeta^{-1} k_\zeta(y-b)
                  \int(1+|a_{t,T}(z)-b|)^M\,d\nu_i(z).
\]
The moment in this expression is bounded uniformly over the core by (4), (10), and the core radius. Now integrate this inequality over the actual weighted core of color \(j\) and divide by its positive mass. The core kernel integral is at most \(Q_j(y)\). Therefore
\[
 \boxed{\quad
 {\cal R}_{T_*,c}(r)^{-1}
       \le{Q_0(y)\over Q_1(y)}
       \le{\cal R}_{T_*,c}(r),\qquad
 {\cal R}_{T_*,c}(r)
 =C_{c,M}(2+T_*)^{C/c+C_M}\zeta^{-1}
                     (1+r^{-1-1/\sigma})^M .
 \quad}                                                   \tag{11}
\]
This proof has only ONE power \(M\) of the normalized phase scale. Bounding numerator and denominator separately against a reference Student density would unnecessarily square that cost.

Equation (11) is uniform over every output. It uses weighted moments of ALL original live phases and a real weighted core. No receiver has been projected into that core.

## 4. Every genuine box receipt has a bounded actual first variation

For the two-slot raw geometric risk
\({\cal F}=Q_0^{1-p}Q_1^p\), \(0<p\le1/2\), the actual first variations obey
\[
 0\le D_i{\cal F}\le C{\cal R}_{T_*,c}(r).
 \tag{12}
\]
The same bound holds for the three-slot raw geometric risk
\((Q_0+Q_1)^{1-2p}Q_0^pQ_1^p\), \(p\le1/3\), by the formulas in EPR.

Let \(\mathsf D_i^{\rm box}\) be the actual first-box receipt measure, including its unbounded phase overshoot and actual height. Its removal current is exactly
\[
 \sum_i\int D_i{\cal F}(t,T,y)\,
        K_{t,T}(y\mid z)\Phi_c(h)\,dy\,
                       d\mathsf D_i^{\rm box}(t,z,h).
 \tag{13}
\]
The kernel integrates to one even at those unbounded receiving phases. For any fixed positive fine age \(r_f\), (6), (11)--(12) bound (13), including an age factor \(r^{-\gamma}\), by
\[
 C_{T_*,c}\zeta^{-1}
       (1+r_f^{-1-1/\sigma})^M r_f^{-\gamma}
  \exp\!\left[-{d_1R_j^\beta\over
                 c(1+T_*)^{\beta(1+1/\sigma)}}\right].
 \tag{14}
\]
It vanishes with \(j\) FIRST, at fixed alpha and every declared fine-age/seed parameter.

At a population atom use the genuine finite secant through intermediate priors. Those priors retain the post-removal weighted core, while their additional true receiving mass still obeys the same weighted phase-moment bound (3)--(4), since the raw receipt mass is at most one. Therefore the same derivative bound applies throughout the secant. No special bounded-receiver assumption is needed.

This is the only stopping receipt. No gray derivative price, no opposite removal, and no inverse-power seed moment are introduced.

The polynomial lower kernel in (8) is used here. One cannot set \(\zeta=0\) in (11) and declare a corresponding pure-Gaussian global derivative bound. A pure-Gaussian native theorem must retain its own legitimate receiving calculation, as in the separate gray-killed two-atom route.

## 5. Original-label errors at ordinary fine times are small on the same law

The exact inherited CPB11 estimate, applied with its original true box stop, is
\[
 \sup_{t\le T_*}
 E|\operatorname{clip}(W_j(t\wedge\tau_j,Z_{t\wedge\tau_j}))-I|
        \le C D_\alpha(T_*)+C\alpha^2+o_j(1),
\]
where
\[
 D_\alpha(T_*)=\alpha[1+\log(2+T_*)](2+T_*)^{\alpha/\sigma}.
\]
Under TLB's alpha-horizon restriction this is at most
\(C\alpha[1+\log(2+T_*)]+o_j(1)\).

An original label is wrong for the current fold branch only if the displayed clipped error is at least \(1/2\). Thus, on the actual alive population,
\[
 P(\text{wrong original label at time }t)
 \le C\alpha[1+\log(2+T_*)]+o_j(1).
\]
Multiplying by the genuine bounded exponential weight gives
\[
 \int\Phi_c\,1_{\rm wrong}\,d\mu^{\rm live}(t)
 \le C_{T_*,c}\alpha[1+\log(2+T_*)]+o_j(1).
 \tag{15}
\]
Only ordinary-time fidelity is used. No claim is made that paths never cross or that the immutable labels are reset after a crossing.

## 6. The fine face: high heights are a weighted bad population

Let \(g=\alpha A\), although NO stop is placed there. At a fine face classify as bad:

* actual records with \(\widehat H_j>g\);
* actual records whose original label is wrong for the current fold branch;
* actual records with bad independent normalized observation noise.

The first class has total weighted mass at most
\[
 e^{-A/c}.
 \tag{16}
\]
The second has the mass in (15).

For the same RSD observation, write the normalized noise as Gaussian plus the original independent seed \(V\). The first-moment bound \(E|V|\le C\zeta\) gives, for a good noise radius \(M_A=A\),
\[
 P(\text{bad noise})
 \le C e^{-c_0A^2}+C\zeta/A .
 \tag{17}
\]
Multiplying this independent event by the actual latent weight costs only the total weighted mass, which is bounded by (3). No high seed moment is used.

Every remaining good color-0 record has
\(W_j\le g+E_j(T_*)\); every good color-1 record has
\(W_j\ge1-g-E_j(T_*)\). The barrier is nonnegative, so it only strengthens these conclusions. At observation age
\[
 r_f=e^{-\sigma K A},
\]
two good inputs at a common output have same-time kinetic distance at most
\(C A e^{-KA}\). The sharp-field modulus excludes both colors if \(K\) is a sufficiently large fixed structural constant and
\[
 A\gg1+\log(2+T_*),\qquad\alpha A\to0,
\]
with the classical approximation error sent to zero first. Consequently the good population is pure-color at every such output.

For the two-slot raw geometric risk, the pointwise good/bad decomposition and Hölder give
\[
 \int{\cal F}^{\rm fine}
 \le C M_{\rm total}^{1-p}M_{\rm bad}^{p},
 \qquad0<p\le1/2.
\]
The same statement holds for the three-slot raw power risk. Combining (15)--(17), after the classical limit,
\[
 \boxed{\quad
 E^{\rm fine}\le C_{T_*,c,p}
 \left[e^{-pA/c}
       +\{\alpha[1+\log(2+T_*)]\}^{p}
       +\zeta^p
       +e^{-c_0pA^2}\right].
 \quad}                                                   \tag{18}
\]
The good inputs need not be individually atoms and the bad-label mass has not been conditioned on an output.

## 7. Parameter consequences, including the zero-clock case

Take \(\zeta=e^{-BA}\), with fixed \(B>0\), and
\(A=o(\log(1/\alpha))\). If the eventual current uses an age exponent
\(\gamma\ge0\), its fine-face multiplier is
\(r_f^{-\gamma}=e^{\gamma\sigma K A}\). Equation (18) vanishes provided
\[
 p/c>\gamma\sigma K,\qquad Bp>\gamma\sigma K
 \tag{19}
\]
and the displayed horizon conditions hold.

In particular, if the native horizon comparison genuinely has
\[
 \boxed{\gamma=0,}
\]
then ANY fixed \(c>0\) and ANY fixed \(B>0\) satisfy this fine-face requirement. There is no condition
\(1/c>B+M(\sigma+1)K+\gamma\sigma K\), because there is no gray receipt to price. That earlier condition was a property of the artificial gray deletion, not of the unstopped exponential fine face.

The only box removal has already vanished at fixed alpha by (14). Its large derivative factor does not constrain the later alpha schedule.

The actual compact initial weighted cores give a positive coarse face for a sufficiently coarse declared observation, by the same overlap argument as COV. Their masses have the \(T_*\)-independent lower bound (5). If a separate native theorem requires a covariance or a coarse horizon depending on another cutoff, those choices still have to be checked explicitly.

## 8. Scope

This note supplies a legal source-free exponential weight, all weighted phase moments, positive weighted color cores, uniform all-output first variations for the actual seeded observation, vanishing genuine box receipts, and a pure-color fine face with every gray/opposite input retained.

It does not extend FHK's two-atom pure-Gaussian horizon theorem to general colored populations or to a hidden seed. That native observability/comparison remains the substantive mathematical gate. The present interface merely removes unnecessary gray stopping and its restrictive derivative schedule from that gate.
