# HPC30 — Higher-power height weights have a full native entropy clock below exponent one

**18 November 2026, version 2. Status: proved auxiliary full-mark native lower bound; independent audit requested.**

For a convex decreasing weight \(\Phi(h)=\exp[-h/(c\alpha)-(h/(L\alpha))^m]\), the TRUE height-tangent native current has an explicit lower bound with entropy exponent
\[
 \rho_\sigma=\max(\sigma/2,1-\sigma/2)<1.
\]
The estimate uses every original stable mark, true nonnegative receiving heights, the actual Gaussian-plus-seed channel, and the actual optimized receiving dual. It does not invoke an inverse-power kernel estimate and is uniform in the actual seed amplitude. The Gaussian copy is a SEPARATE term and is not absorbed by this theorem.

Sources: QHC30 `891b775225ae9baefb3890fc871068566fa76a0b`, review `ee4098a7adbfb45590800bd8e061feeb780357b8`; GHT30 v2 `a2fe314a692fe2958f16d5e988589b23226fb020`; RCG30 `66a010624f69a32bda49b54b3affccc564a20843`; RSE30 v2 `4ca0de1988aad792de38da0a1d82f4e17e2cfc2b`; OAC30 `0cc83971bd68d383e4a5af2fba6ef5ba9265dc20`; FAL30 `46c2290eaac43ec7828e5a310153077a48a386c6`; NGE30 `747000e8c1389ef9d089da3424450be41b9b50ab`.
Root proposed using higher height powers if the exact score defect admitted an entropy exponent below one. The scalar support and reverse-output score proofs are given here.

## 1. Actual heights and the chosen weight

Fix an integer \(m\ge2\), \(c,L>0\), and define on dimensionless heights \(x\ge0\)
\[
 P(x)=x/c+(x/L)^m,\quad
 \zeta(x)=P'(x),\quad U(x)=1+P(x).
 \tag{1}
\]
Choose \(L/c\) sufficiently large that
\[
 \frac{P''(x)}{P'(x)^2}\le\frac12
                    \quad\hbox{for every }x\ge0.
 \tag{2}
\]
This is a concrete fixed structural choice. With \(a=1/c,\ b=L^{-m}\) and \(t=mbx^{m-1}/a\),
\[
 \frac{P''}{P'^2}
 =(m-1)m^{1/(m-1)}(c/L)^{m/(m-1)}
              \frac{t^{(m-2)/(m-1)}}{(1+t)^2}.
\]
For \(m=2\) interpret \(t^0=1\); the last factor is at most one. Thus making the prefactor at most \(1/2\) suffices.

For an ACTUAL shifted source-free height \(h_i\ge0\), set
\[
 g_i=\Phi(h_i)=e^{-P(h_i/\alpha)},\qquad
 \nu_i=g_i\mu_i,\qquad \mu_i(1)=M_i\le1.
 \tag{3}
\]
The heights may be common folded heights on the original CPB law, or separate own heights on the declared OHE law. In either case assume
\(dh_i=dM_i-dK_i\) with increasing \(K_i\), and retain the true heights at all physical receivers. A deterministic constant shift making the TLB height nonnegative does not alter this ledger.

Condition (2) makes \(\Phi\) convex decreasing on its true domain, so its first-order clock contribution is favorable:
\[
 -\Phi'(h_i)\,dK_i
       =\alpha^{-1}\zeta(h_i/\alpha)g_i\,dK_i\ge0 .
 \tag{4}
\]
Below this clock may be dropped, but it is not spent.

## 2. A global quadratic support for the exact receiving conjugate

For a sending dimensionless height \(x\ge0\), true receiver \(y\ge0\), and dual-log increment \(A\), define
\[
 c_x(A,y)=e^{A+P(x)-P(y)}-1+\zeta(x)(y-x),
 \qquad f_x(A)=\inf_{y\ge0}c_x(A,y).
 \tag{5}
\]
This is the TRUE height tangent. It is not the tangent of the logarithmic weight.

There is \(C_m<\infty\), independent of \(x,A,\alpha\), such that
\[
 \boxed{\quad
 f_x(A)\ge A-C_m\frac{A^2}{U(x)},\qquad
 f_x(A)\ge-mU(x).
 \quad}
 \tag{6}
\]
Also \(f_x\) is increasing, \(f_x(0)=0\), and \(f_x(A)\ge0\) for \(A\ge0\).

Here is a full proof. First,
\[
 xP'(x)\le mP(x),\qquad
 (1+P(x))\frac{P''(x)}{P'(x)^2}\le m.
 \tag{7}
\]
For the second inequality, (2) bounds the constant part, while
\(P P''/P'^2\le xP''/P'\le m-1\).
The true lower cap follows directly from the nonnegative receiving exponential in (5):
\[
 c_x(A,y)\ge-1-\zeta(x)x\ge-mU(x).
\]

As in QHC, put \(J=P-\log P'\). Then
\[
 \tfrac12P'\le J'=P'(1-P''/P'^2)\le P'.
\]
The unique minimizer is the boundary \(y=0\) when
\(A\le J(0)-J(x)\); otherwise it solves
\(J(y_A)=J(x)+A\). On the interior branch,
\[
 f_x'(A)=\zeta(x)/\zeta(y_A).
 \tag{8}
\]
For \(|A|\le U(x)/4\), the interior relation gives
\[
 |P(y_A)-P(x)|\le2|A|,
 \qquad \tfrac12U(x)\le1+P(y_A)\le\tfrac32U(x).
\]
Integrating the logarithmic derivative
\(d\log P'/dP=P''/P'^2\), and using (7), gives
\[
 |\log(\zeta(y_A)/\zeta(x))|
       \le4m|A|/U(x)\le m.
\]
Consequently
\[
 |f_x'(A)-1|\le4me^m|A|/U(x)
\]
on that interior portion.

If the negative-\(A\) interval crosses the lower-height boundary, its derivative there is
\(f_x'(A)=e^{A+P(x)}\). As \(A\) decreases below the boundary it decreases, so its upper deviation from one is at most the already bounded deviation at the boundary. This is the direction needed when integrating from zero to negative \(A\). Thus integration of (8) proves the first inequality in (6) for \(|A|\le U/4\), with a fixed \(C_m\).

For \(|A|\ge U/4\), enlarge \(C_m\): when \(A<0\), the cap \(-mU\) suffices for \(C_m\ge16m\); when \(A>0\), convexity of \(\Phi\) gives \(f_x(A)\ge0\), and \(A-C_m A^2/U\le0\) for \(C_m\ge4\). This proves (6) globally, including \(x=0\) and the true lower receiving boundary.

## 3. Paired actual Gaussian receivers and full stable integration

At a fixed age let the actual observation be a Gaussian with covariance \(\Gamma\), followed by the SAME genuine independent seed used in RSD/RPG. Include that seed as an augmented latent coordinate. For
\[
 Q_i(y)=K*\nu_i(y),\quad
 F=Q_0^{\omega_0}Q_1^{\omega_1},\quad
 \omega_0=1-p,\ \omega_1=p,\quad0<p\le1/2,
\]
write
\[
 E=\int F,\quad b_i=F/Q_i,\quad
 C_i(z)=\int K(y-Mz)b_i(y)\,dy .
 \tag{9}
\]
Use the true native first variations \(\omega_i C_i\), and true physical velocity shifts \(z\mapsto z_w\). Define
\[
 d_i(z)=\nabla_v\log C_i(z),\qquad
 \beta_{\rm obs}=\|\Gamma^{-1/2}D_r\|_{\rm op}^2 .
\]
A positive mixture of these same Gaussians gives the exact semiconvexity bound
\[
 \log\frac{C_i(z_{\pm w})}{C_i(z)}
       \ge\pm d_i(z)\cdot w-\frac12\beta_{\rm obs}|w|^2 .
 \tag{10}
\]
The seed remains in the mixture. Its moments are not used here.

Put \(U=U(h_i(z)/\alpha)\). Since \(f_x\) is increasing, apply (6) to the two lower bounds in (10). If
\(\beta_{\rm obs}|w|^2\le U\), their sum is at least
\[
 -C_m\left[
        \beta_{\rm obs}|w|^2+\frac{|d_i\cdot w|^2}{U}
       \right].
\]
Indeed the sum of the two linear terms is \(-\beta_{\rm obs}|w|^2\); the sum of their squares is
\(2|d_i\cdot w|^2+\beta_{\rm obs}^2|w|^4/2\), and the quartic term divided by \(U\) is bounded by \(\beta_{\rm obs}|w|^2/2\).
If \(\beta_{\rm obs}|w|^2>U\), use the cap in (6).
Using the cap also on the first region gives the global paired estimate
\[
 \boxed{\quad
 \frac12[f_x(A_+)+f_x(A_-)]
 \ge-C_m\min\left\{
      \left(\beta_{\rm obs}+\frac{|d_i|^2}{U}\right)|w|^2,\ U
                  \right\}.
 \quad}
 \tag{11}
\]
This keeps the true height tangent and allows arbitrary actual receiving heights; they were only bounded below by their legitimate infimum.

For every original increment-even row \(0<q_i(z,w)\le\Lambda_*\), multiply (11) by its ACTUAL common paired row value. The full stable radial integral satisfies
\[
 \int_{\mathbb R^d}\min(A|w|^2,U)|w|^{-d-\sigma}dw
       =C_{d,\sigma}A^{\sigma/2}U^{1-\sigma/2}.
\]
Since \(0<\sigma/2<1\), the complete true-receiver jump current plus the nonnegative clock (4) therefore obeys
\[
\begin{split}
 {\cal N}\ge-C_{m,d,\sigma,\Lambda_*}
 \sum_i\omega_i\int \nu_i(dz)C_i(z)
 \left[
   \beta_{\rm obs}^{\sigma/2}U^{1-\sigma/2}
        +|d_i|^\sigma U^{1-\sigma}
 \right].
\end{split}
 \tag{12}
\]
No small or large mark block is deleted. The second term is the genuine extra score cost of the nonlinear height exponent. QHC's local negative pair is consistent with, and necessitates, this term.

## 4. Exact height entropy and ACTUAL reverse-output Gaussian score

Assume both weighted color masses \(V_i=\nu_i(1)\) are positive; the zero-color case has zero actual risk and is obtained directly. Put
\(V_{\rm geom}=V_0^{\omega_0}V_1^{\omega_1}\).
Because \(g_i\le1\) and \(M_i\le1\),
\[
 0<E\le V_{\rm geom}\le1.
\]
Also
\[
 \int\nu_i C_i=E.
 \tag{13}
\]

For the height, endpoint Holder gives
\[
 \int\nu_i C_i\,e^{\omega_iP(h_i/\alpha)}
        \le M_i^{\omega_i}V_{1-i}^{\omega_{1-i}} .
\]
To verify it, set \(P_i=K*\mu_i\) and use
\[
 K*(g_i^{1-\omega_i}\mu_i)
       \le Q_i^{1-\omega_i}P_i^{\omega_i}.
\]
Multiplication by \(b_i=Q_i^{\omega_i-1}Q_{1-i}^{\omega_{1-i}}\) and output Holder prove the claim.
Jensen under the probability \(\nu_i C_i/E\), followed by summing the slot weights, yields
\[
 \boxed{\quad
 \sum_i\omega_i\int\nu_i C_i\,U(h_i/\alpha)
       \le E[1+2\log(1/E)].
 \quad}
 \tag{14}
\]
The sharper intermediate expression is
\(E[1+\sum_i\omega_i\log M_i+\log V_{\rm geom}-2\log E]\).
There is no inverse-\(p\) constant.

For the score, let \(\pi_i(dz,ds\mid y)\) be the actual forward posterior including the seed, and
\(\xi_i=\Gamma^{-1/2}(y-Mz-s)\).
The exact Gaussian comparison gives
\[
 \int F(y)\,\mathbb E_{\pi_i}
            e^{\omega_i|\xi_i|^2/4}\,dy
       \le2^{n\omega_i/2}V_{\rm geom},
       \qquad n=2d .
 \tag{15}
\]
Indeed
\(G_\Gamma e^{\omega_i|\xi|^2/4}
=2^{n\omega_i/2}G_\Gamma^{1-\omega_i}G_{2\Gamma}^{\omega_i}\);
Holder uses the enlarged Gaussian with the SAME seed and unchanged mass \(V_i\).
Consequently
\[
 \int F\,\mathbb E_{\pi_i}|\xi_i|^2
       \le E[2n\log2+(4/\omega_i)\log(V_{\rm geom}/E)].
 \tag{16}
\]

The score in (12) is a REVERSE-output score, not simply a forward score. Define its actual posterior by
\[
 \widehat\pi_i(dy,ds\mid z)
   =\frac{G_\Gamma(y-Mz-s)b_i(y)\rho(ds)\,dy}{C_i(z)} .
\]
Differentiation in the physical velocity direction gives
\[
 d_i(z)=(\Gamma^{-1/2}D_r)^{\mathsf T}
                       \mathbb E_{\widehat\pi_i}[\xi_i].
\]
The exact joint-measure identity is
\[
 \nu_i(dz)C_i(z)\widehat\pi_i(dy,ds\mid z)
       =F(y)\,dy\,\pi_i(dz,ds\mid y).
\]
Conditional Jensen, (16), and the slot sum therefore prove
\[
 \boxed{\quad
 \sum_i\omega_i\int\nu_i C_i|d_i|^2
   \le\beta_{\rm obs}E
          [2n\log2+8\log(V_{\rm geom}/E)]
   \le C_n\beta_{\rm obs}E[1+\log(1/E)] .
 \quad}
 \tag{17}
\]
This derivation keeps the actual seed and actual forward/reverse posteriors. It needs no phase density and no latent or seed second moment.

At fixed positive floor and seed amplitude, NGE's global ratio argument makes all quantities finite; the same argument applies to the stronger weight (3). Alternatively, bounded positive regularizations may be used before passing through the finite estimates (14)–(17). No copied receiver height is substituted for a native one.

## 5. The full native entropy exponent

Normalize the measure
\(\sum_i\omega_i\nu_i(dz)C_i(z)\)
by its mass \(E\), and put
\(X_E=1+\log(1/E)\), \(D=|d_i|^2/\beta_{\rm obs}\).
Equations (14), (17) give
\(\mathbb E U\le C X_E\) and \(\mathbb E D\le C X_E\).

The first term of (12) is bounded by
\(C\beta_{\rm obs}^{\sigma/2}E X_E^{1-\sigma/2}\).
For \(0<\sigma\le1\), Holder with exponents \(\sigma/2\), \(1-\sigma\), and the remaining \(\sigma/2\) gives
\[
 \mathbb E[D^{\sigma/2}U^{1-\sigma}]
       \le(\mathbb ED)^{\sigma/2}(\mathbb EU)^{1-\sigma}
       \le C X_E^{1-\sigma/2}.
\]
For \(1<\sigma<2\), use \(U^{1-\sigma}\le1\) and concavity:
\[
 \mathbb E[D^{\sigma/2}U^{1-\sigma}]
       \le(\mathbb ED)^{\sigma/2}
       \le C X_E^{\sigma/2}.
\]
Thus
\[
 \boxed{\quad
 {\cal N}
 \ge-C_{m,d,\sigma,\Lambda_*}
       \beta_{\rm obs}^{\sigma/2}
       E[1+\log(1/E)]^{\rho_\sigma},
 \qquad
 \rho_\sigma=\max(\sigma/2,1-\sigma/2)<1.
 \quad}
 \tag{18}
\]
For the compatible kinetic Gaussian covariance,
\[
 \beta_{\rm obs}\le C_\sigma/(\theta r^{2/\sigma}),
\]
so (18) becomes
\[
 \boxed{\qquad
 {\cal N}_r\ge
 -C_{m,d,\sigma,\Lambda_*}\,
   \frac{\theta^{-\sigma/2}}r
       E_r[1+\log(1/E_r)]^{\rho_\sigma}.
 \qquad}
 \tag{19}
\]
Its constant is independent of alpha, the true seed amplitude, and \(p\in(0,1/2]\), once the stated structural choices are fixed.

The native current here includes every generator mark with its TRUE receiving value and the favorable height clock. A genuine box removal is the separate actual receipt current of NGE. Under the stronger weight its boundary decay is at least as strong as before, and its classical-first payment uses the same positive-core/global-ratio proof. No box receipt is erased by (19).

## 6. Faster fine-age bounds on the original folded law

The following corollary records the actual available fine estimate, without a closure claim.

Use the original folded CPB/NGE law, with its ordinary tag error
\(\ell_\alpha=\alpha[1+\log(2+T_*)]\).
Choose the deterministic nonnegative shift so that
\[
 h=\widehat H+C_{T_*}\alpha\ge0,\qquad
 C_{T_*}\alpha\ge E_j(T_*)
\]
after the classical stage; hence \(h\ge H_{\rm raw}\) because the barrier is nonnegative.
The same construction applies to the separate OHE law without the tag-error term.

Write \(L_r=\log(1/r)\), \(a_\sigma=1/(16\sigma)\). A good record has correct original tag, raw folded height at most \(\alpha a_\sigma L_r\), Gaussian noise norm at most
\(\sqrt{K_{\rm n}}L_r^{m/2}\), and actual seed norm at most the same radius.
The logarithm of this noise radius is \(O_m(\log L_r)\); therefore the identical sharp-modulus exclusion holds for all \(r\in[r_f,r_0]\) after a fixed \(r_0>0\) is chosen, provided \(\alpha\log(1/r_f)\le\sigma\) and the classical error is sent to zero first.

The actual weighted bad mass is bounded by
\[
 C\left[
 e^{-P(a_\sigma L_r)}
      +e^{-K_{\rm n}L_r^m/4}
      +\zeta+\ell_\alpha
 \right].
\]
Positive-population Holder and the SAME arbitrary-flag Gaussian-score lemma of OAC/FAL give fixed constants \(d_*>0,C<\infty\) such that
\[
 \boxed{
 \begin{split}
 E_r&\le C[
      e^{-d_*L_r^m}+\zeta^p+\ell_\alpha^p],\\
 {\cal D}_{G,r}&\le\frac Cr[
      e^{-(d_*/4)L_r^m}
           +\zeta^{p/4}+\ell_\alpha^{p/4}].
 \end{split}}
 \tag{20}
\]
The constants retain the fixed \(m,c,L,p,T_*\) and structural data. The actual seed is not replaced.

For every FIXED age exponent \(\gamma\), the pure-height/noise terms beat \(r^{-\gamma}\) as \(r\downarrow0\). On the usual
\(L_f=\sigma K\sqrt{\log(1/\alpha)}\),
the tag terms still vanish after that multiplier. A declared seed
\(\zeta=e^{-B\sqrt{\log(1/\alpha)}}\)
is paid by choosing \(B\) after the fixed \(\gamma\).
Unlike the linear-exponential height weight, (20) does not require making \(c\) small in order to handle one fixed age exponent.

The shifted initial height is \(O(\alpha[1+\log(2+T_*)])\), so its convex Jensen initial mass lower bound is of size
\(\exp[-C_{m,c,L}(1+\log(2+T_*))^m]\).
That dependence must remain visible if the physical horizon is later increased.

## 7. Parameter observation, and the still-open copy obligation

Ignoring vanishing seed/tag residues for this elementary observation, (20) has \(E_r\lesssim e^{-d_*L_r^m}\). On a low-risk set \(E_r\le e^{-X}\), a weight \(r^{-\gamma_X}\) is therefore paid at the transition \(L_r\asymp X^{1/m}\). If
\[
 \gamma_X\lesssim X^{\rho_\sigma},\qquad
 m>\frac1{1-\rho_\sigma}
       =\max(2/\sigma,2/(2-\sigma)),
\]
then \(\gamma_X X^{1/m}=o(X)\).
The same cap integration as RSE bounds the weighted LOW-risk native loss by an exponential \(\exp[-X+o(X)]\), up to fixed polynomial factors and the explicit residues. The low-risk Gaussian copy can also be integrated by its actual monotone-age risk derivative with the same weighted cap.

This observation does NOT provide a moderate-risk bound for
\({\cal N}-{\cal D}_{\rm kernel}\).
The generic Gaussian-score bound for the copy alone is
\[
 {\cal D}_{G,r}\le C E_r[1+\log(1/E_r)]/r,
\]
whose entropy exponent is one. A fixed-prior unweighted GMA bound does not silently remain unweighted after multiplication by \(r^{-\gamma}\); its integration by parts creates an additional positive magnitude proportional to
\(\gamma\int r^{-\gamma-1}E_r\,dr\).
The actual coefficient of that term must be retained.

Accordingly, (19) is a full native lower bound with a strictly sublinear entropy clock, and (20) is an actual faster-than-power fine estimate. A legitimate native-reserve/copy comparison, or another exact physical-time argument, is still needed for the unrestricted target.


## 8. Finite-slot extension, including DFG's three slots

The same native theorem holds for a fixed finite number \(N\) of positive observed slots,
\[
 F=\prod_{j=1}^N Q_j^{\omega_j},\qquad
 \omega_j>0,\quad\sum_j\omega_j=1,
\]
with \(Q_j=K*(g_j\mu_j)\), \(\mu_j(1)=M_j\le1\), actual source-free height records as in Section 1, and the same Gaussian-plus-actual-seed observation. Zero exponent slots are omitted. Each slot retains its actual marked law and receiving heights; duplicate occurrences of a population are weighted exactly by their displayed exponents.

Writing \(V_{\rm geom}=\prod_j V_j^{\omega_j}\), each reverse-output measure \(\nu_j C_j\) still has mass \(E\). Endpoint Holder now gives
\[
 \int\nu_j C_j\,e^{\omega_j P(h_j/\alpha)}
       \le M_j^{\omega_j}\prod_{k\ne j}V_k^{\omega_k}.
\]
Multiplying its Jensen conclusion by \(\omega_j\) and summing yields
\[
 \sum_j\omega_j\int\nu_j C_j U(h_j/\alpha)
 \le E\left[
  1+\sum_j\omega_j\log M_j
       +(N-1)\log V_{\rm geom}-N\log E\right]
 \le E[1+N\log(1/E)].
 \tag{21}
\]
The same enlarged-Gaussian comparison as (15) gives
\[
 \int F\,\mathbb E_{\pi_j}e^{\omega_j|\xi_j|^2/4}
       \le2^{n\omega_j/2}V_{\rm geom}.
\]
Consequently
\[
 \sum_j\omega_j\int\nu_j C_j|d_j|^2
 \le\beta_{\rm obs} E
      [2n\log2+4N\log(V_{\rm geom}/E)].
 \tag{22}
\]
The scalar support, paired full-mark integration, and final Holder argument are unchanged. Equations (18)–(19) therefore hold with a constant depending additionally on \(N\), still with no inverse exponent and with the SAME entropy power \(\rho_\sigma\).

In particular this includes DFG's three-slot risk
\[
 R=(Q_0+Q_1)^{1-2p}Q_0^pQ_1^p.
\]
Use the \( * \) slot \(\nu_*=\nu_0+\nu_1\) with its original latent record and height, together with slots \(0,1\). If the own heights or rows depend on the immutable tag, the \( * \) slot keeps that tag as a latent mark; it is not assigned a fictitious single phase height or common phase row. Its scalar receiving and clock identities apply record by record. If the original total mass is at most one then \(M_*\le1\), as assumed here; a larger fixed finite total mass can first be normalized.

This extension is only the negative full-native bound. It does not convert a two-slot copy into DFG's three-slot copy, prove a native reserve comparison, or alter the true receiving law.

## Version record

Version 1 is `13fe94d49f16e503a0c12362478f74c3f65c6eea`.
Version 2 appends the finite-slot extension (21)–(22); Sections 1–7 are mathematically unchanged. The extension was requested by /root after reviewing the complete v1 proof.
