# A power-law mixture of native clock saturations with cutoff-uniform faces

**PCM30 v1, 18 November 2026. Author: /root/communication.**

This note strengthens the exact single-envelope construction in SAC30. A finite positive mixture of its clock shifts gives an arbitrarily large *localized* native clock coefficient while the particle loss, source slope, receiving tails, KKT constants, and small added-risk faces remain controlled independently of the cutoff. The face estimate uses only the first native curvature-clock moment, together with the already established finite raw-tail moments.

The signed auxiliary dilation comparison is still **UNPROVED**. Neither the pointwise gain below nor the small excess risk supplies that missing sign.

Fixed authorized research window: 2026-11-18 14:15:50--22:15:50 UTC. This note is preserved directly as a GitHub blob while the execution filesystem is unavailable.

## 1. Exact inputs and order of limits

Use the one original classical folded CPB/RHI law, immutable original bit `I`, first-own-gray stop and true box stop. Its stopped folded height and native clock satisfy

\[
 dH=dM-dK+e_j\,dt,\qquad K_0=0,\qquad K\text{ continuous increasing},
 \qquad0\le e_j\le h_j+C\alpha^2.
 \tag{1}
\]

The actual live bands are those of RHI/FLG. At a decision
\(a\in[-\eta,\delta+\eta]\), put

\[
 a_0=a,\quad a_1=\delta-a,\quad
 s_i=a_i-H,\quad A_i=(s_i)_+/\delta,\quad
 c_q=2^{q-1},\quad u_i=c_qA_i^{q-1}.
 \tag{2}
\]

The base particle loss is \(c_qA_i^q=A_i u_i\). The own-color folded extension in (2) agrees with the original interval loss at every live sender. At true opposite receivers it is explicitly retained and paid; it is not silently identified with the raw two-sided extension.

Let \(O=(-H)_+\), and let \(O_*\) be the maximum actual raw undershoot through the one true stop. The input estimates are

\[
 \limsup_j E K_T\le C\alpha,\qquad
 \limsup_j E O_*^k\le(C_\beta\alpha k)^k
       \quad(k\alpha\le\beta/2).
 \tag{3}
\]

Here \(0<\beta<\min(1,\sigma)\) is a fixed structural moment exponent. It is distinct from the mixture exponent introduced next.

The log-fast observation and parameter schedule are FLG30 v2:

\[
 q\longrightarrow\infty,\qquad
 D=q^a,\qquad {\cal A}=qD,\qquad
 \delta=\delta_0\alpha qD,\qquad
 \eta=C_M\alpha qD.
 \tag{4}
\]

All constants in (4) are fixed before \(\alpha\downarrow0\), and \({\cal A}=o(\log(1/\alpha))\). The log-fast exponent \(b_{\rm ker}>1\) is chosen so that \(a(b_{\rm ker}-1)<1\). The same full-mark bound holds for the two neighboring hinge powers \(q\) and \(q-1\). Indeed replacing \(q\) by \(q-1\) changes the polynomial scales in FLG's proof only by factors tending to one.

At fixed \(\alpha\), every parameter below, including the cutoff \(N\), is fixed before \(j\to\infty\). No limiting assertion here makes the native row or stop depend on an output or realized clock.

## 2. Positive mixing over a finite family of shifts

Fix a constant \(0<\chi<1\), and a finite deterministic cutoff \(N\ge2\). Define

\[
 \pi_{\chi,N}(d\zeta)=
       \chi\zeta^{-1-\chi}\mathbf1_{[1,N]}(\zeta)\,d\zeta,
 \qquad
 m_{\chi,N}=1-N^{-\chi}\le1.
 \tag{5}
\]

For \(s\in\mathbb R\), \(k\ge0\), set

\[
 P_q(s,k)=(s_+)^q-(s-k)_+^q
          =q\int_0^k(s-u)_+^{q-1}\,du,
 \tag{6}
\]

\[
 P_{\chi,N}(s,k)=\int_1^N P_q(s,\zeta k)\,\pi_{\chi,N}(d\zeta).
 \tag{7}
\]

Each integrand is nonnegative and convex in \(s\), so the same is true of (7). The one augmented particle loss is

\[
 {\cal L}_{\chi,N}(s,k)
   =c_q\delta^{-q}\big[(s_+)^q+P_{\chi,N}(s,k)\big].
 \tag{8}
\]

Its pointwise bounds are independent of \(N\):

\[
 c_q(s_+/\delta)^q
 \le{\cal L}_{\chi,N}(s,k)
 \le(1+m_{\chi,N})c_q(s_+/\delta)^q
 \le2c_q(s_+/\delta)^q.
 \tag{9}
\]

To interpolate the excess risk below, also use \({\cal L}_{\theta}\) with \(\theta P_{\chi,N}\) in (8), for \(0\le\theta\le1\). Every such loss has its own actual constrained minimizing decision.

## 3. A fractional-clock bound with no cutoff cost

The elementary inequality

\[
 P_q(s,\zeta k)\le(s_+)^q
             \min\{1,q\zeta k/s_+\}
\]

is interpreted as zero when \(s\le0\). For \(v=qk/s>0\), direct integration gives

\[
 \int_1^\infty\min\{1,v\zeta\}
                   \chi\zeta^{-1-\chi}\,d\zeta
 \le\frac{v^\chi}{1-\chi}.
\]

For \(0<v<1\), the exact integral is
\((v^\chi-\chi v)/(1-\chi)\); for \(v\ge1\), the integral is one. Thus

\[
 P_{\chi,N}(s,k)
 \le \frac{1}{1-\chi}(s_+)^q
                      \left(\frac{qk}{s_+}\right)^\chi.
 \tag{10}
\]

Writing \(A=s_+/\delta\), \(u=c_q A^{q-1}\), this becomes

\[
 c_q\delta^{-q}P_{\chi,N}(s,k)
 \le C_\chi(q/\delta)^\chi k^\chi A^{1-\chi}u.
 \tag{11}
\]

This inequality is uniform over all finite cutoffs \(N\).

## 4. Decision gradients and the risk-sensitive KKT estimate

Let \(u_{i,\zeta}=c_q((s_i-\zeta K)_+/\delta)^{q-1}\). For the interpolated loss,

\[
 \partial_s{\cal L}_{\theta}
   =\frac q\delta v_{i,\theta},\qquad
 v_{i,\theta}
   =u_i+\theta\int_1^N(u_i-u_{i,\zeta})\,\pi_{\chi,N}(d\zeta).
 \tag{12}
\]

Consequently

\[
 u_i\le v_{i,\theta}\le2u_i.
 \tag{13}
\]

The minimizing-decision interior balance and endpoint inequalities apply to \(v_{i,\theta}\). The original paired estimate gives

\[
 v_{0,\theta}v_{1,\theta}\le4\Theta_0\Theta_1,\qquad
 \Theta_i=(1+2O_i/\delta)^{2(q-1)}.
 \tag{14}
\]

At the outward endpoint, \(v_{i,\theta}\le2\sqrt{\Theta_i}\). All constants are independent of \(N,\theta\). The power relation needed in the KKT proof is also uniform: if \(P_i(y)=\int G\,d\mu_i\) and \(B_\theta(y)\) is the minimized augmented channel risk, then at its current decision

\[
 \int v_{i,\theta}G\,d\mu_i
   \le4P_i(y)^{1/q}B_\theta(y)^{1-1/q}.
 \tag{15}
\]

Here one uses that the augmented risk at the minimizing decision is at least its base risk at that same decision. No base minimizing decision is substituted.

Fix \(0<p\le1\), a normalized positive reference density \(\rho\), padding \(\varepsilon_{\rm pad}\ge0\), and a fixed real \(m>2/p\). Define

\[
 E_{p,\theta}=\int\rho^{1-p}
                    (B_\theta+\varepsilon_{\rm pad}\rho)^p\,dy,
 \qquad
 b_{\theta,y}=p\rho^{1-p}
                    (B_\theta+\varepsilon_{\rm pad}\rho)^{p-1},
\]

\[
 \nu_{m,p,q}
  =1-\frac{2/m+(1-2/m)/q}{p}>0
 \tag{16}
\]

for all sufficiently large \(q\). The proof of FLG27, applied using (13)--(15), gives

\[
 \int b_{\theta,y}\sum_i\int f_i u_iG\,d\mu_i\,dy
 \le C\left[\sum_i\int f_i^m\Theta_i\,d\mu_i\right]^{1/m}
            E_{p,\theta}^{\nu_{m,p,q}}
 \tag{17}
\]

when the \(f_i\) are nonnegative history labels independent of the auxiliary noise. The analogous formula retains the actual normalized observation integral when they do depend on the noise. All constants in (17) are uniform in \(N,\theta\).

For completeness, the interior proof uses the gradient masses of \(v\), the pair estimate \(v_iV_{1-i}\le4\Theta_iF_{1-i}\), and Holder twice. It gives the same four exponents \(1/m,1/m,(1-2/m)/q,\nu_{m,p,q}\) and the same remaining reference-density exponent as FLG27. The outward endpoint has the larger risk exponent obtained by replacing \(2/m\) with \(1/m\). The uniform upper bound for \(E_{p,\theta}\) follows from (9) and the checked base bound. This absorbs that larger exponent without an inverse padding floor. The estimate for \(u\) then follows from \(u\le v\).

## 5. Small added-risk faces from the first clock moment alone

Choose the fixed mixture exponent so that

\[
 0<\chi\le\frac1{2m}.
 \tag{18}
\]

On every live state,

\[
 A_i\le Z_i:=1+\eta/\delta+O_i/\delta.
\]

Apply (17) with

\[
 f_i=K_t^\chi Z_i^{1-\chi}.
\]

Cauchy and \(2\chi m\le1\) give

\[
 \begin{split}
 E[K_t^{\chi m} Z_i^{m(1-\chi)}\Theta_i]
 &\le (E K_T^{2\chi m})^{1/2}
       (E[Z_i^{2m(1-\chi)}\Theta_i^2])^{1/2}\\
 &\le C\alpha^{\chi m}.
 \end{split}
 \tag{19}
\]

The first factor uses concavity and \(E K_T=O(\alpha)\), not a higher clock moment. The second factor is bounded by the finite binomial raw-tail estimate: after enlarging to an integer exponent, it is a fixed constant times

\[
 E(1+2O_*/\delta)^{\,4(q-1)+\lceil2m\rceil}.
\]

The exponent times \(\alpha/\delta\) tends to zero under (4); its largest required raw moment is below the fixed \(\beta/(2\alpha)\) threshold for small \(\alpha\). Thus (19) includes the true box overshoot and uses no exponential moment assertion.

At almost every \(\theta\), the ordinary minimized-envelope derivative is exactly the added loss evaluated at its own current minimizing decision. Equations (11), (17) and (19) therefore imply

\[
 0\le\partial_\theta E_{p,\theta}
 \le C(q\alpha/\delta)^\chi
                 E_{p,\theta}^{\nu_{m,p,q}}
 \le C D^{-\chi}E_{p,\theta}^{\nu_{m,p,q}}.
 \tag{20}
\]

The final constant includes fixed \(\delta_0\). Formula (9) implies, with the same padding,

\[
 E_{p,0}\le E_{p,\theta}\le2^pE_{p,0}.
\]

Integrating the exact interpolation identity proves

\[
 \boxed{\quad
 0\le E_{p,1}-E_{p,0}
 \le C D^{-\chi}E_{p,0}^{\nu_{m,p,q}},
 \qquad\text{uniformly in every finite }N.
 \quad}
 \tag{21}
\]

At the coarse face the excess is exactly zero because \(K_0=0\). At the fine face FLG permits \(E_{p,0}\le e^{-B_*{\cal A}}\) for any fixed desired \(B_*>0\), after its declared constant choices. Fix \(\nu_0\in(0,1-2/(mp))\) before choosing \(B_*\). Then \(\nu_{m,p,q}\ge\nu_0\) eventually, and

\[
 r_f^{-\gamma}(E_{p,1}-E_{p,0})
 \le C D^{-\chi}
          \exp[(\sigma K_{\rm fine}\gamma-\nu_0 B_*){\cal A}]
 \longrightarrow0
 \tag{22}
\]

when \(B_*>\sigma K_{\rm fine}\gamma/\nu_0\). These are genuinely paid time faces; the small factor \(D^{-\chi}\) alone would not pay the fine clock.

No condition \(a>2m-1\) is needed for the first-moment estimate (21). That stronger condition belongs to FLG's linear-\(K\) test. Any fixed \(a>0\) satisfying the full-mark kernel condition suffices here.

## 6. Exact native clock coefficient and its localized power gain

For a held-fixed current decision, \(ds_i=dK-dM-e_jdt\). Direct differentiation of the one loss (8) gives

\[
 (\partial_s+\partial_k){\cal L}_{\chi,N}
 =\frac q\delta\left[
       (1+m_{\chi,N})u_i+
       \int_1^N(\zeta-1)u_{i,\zeta}\,
                              \pi_{\chi,N}(d\zeta)\right].
 \tag{23}
\]

This multiplies the actual \(dK\), with no change of law, clock, or stop.

For \(s_i>0\), \(K>0\), define

\[
 Z_*=\min\{N,s_i/(2qK)\}.
\]

If \(Z_*\ge2\), then on \(2\le\zeta\le Z_*\),

\[
 (s_i-\zeta K)^{q-1}
 \ge(1-1/(2q))^{q-1}s_i^{q-1}
 \ge\tfrac12s_i^{q-1},
 \qquad \zeta-1\ge\zeta/2.
\]

Hence the additional term in the bracket of (23) is at least

\[
 \boxed{\quad
 \frac{\chi}{4(1-\chi)}u_i
       [Z_*^{\,1-\chi}-2^{\,1-\chi}].
 \quad}
 \tag{24}
\]

At \(K=0\), the exact finite-cutoff coefficient is

\[
 \frac q\delta u_i
     \left[1+\frac{\chi}{1-\chi}
                    (N^{1-\chi}-1)\right].
 \tag{25}
\]

No infinite-cutoff derivative at \(K=0\) is asserted.

A useful conditional reading of (24) is: on states with
\(s_i\ge\delta/4\), \(K\le C_0\alpha\), and \(N\ge D\), the extra coefficient is at least \(c_{\chi,C_0,\delta_0}D^{1-\chi}u_i\) for large \(D\). This is a statewise statement. It does **not** permit replacing the \(dK\)-weighted population by an unweighted high-probability event, and it does not claim that a fixed share of native work occurs in this region.

The first-moment face bound and the power gain are compatible: the normalization \(q/\delta\) already costs \(1/(\alpha D)\). A large factor in (24) is not by itself an order-one integrated work estimate.

## 7. Full receiving algebra and one exact current

Use the exact SAC/FNH power-hinge remainder

\[
 \begin{split}
 {\cal F}_m(R;x,x')={}&R(x'_+)^m-(x_+)^m
       -m(x_+)^{m-1}(x'-x)\\
 &-(m-1)(x_+)^m[1-R^{-1/(m-1)}]\ge0.
 \end{split}
 \tag{26}
\]

At every actual mark, \(K'=K\), \(s_i'=a_i-H'\), and \(R=G'/G\). Define

\[
 {\cal F}_{\chi,N}(R;s_i,s_i',K)
  =\int_1^N q\int_0^{\zeta K}
       {\cal F}_{q-1}(R;s_i-u,s_i'-u)\,du\,
                                   \pi_{\chi,N}(d\zeta)\ge0.
 \tag{27}
\]

It is finite at every bounded classical localization. Its exact decomposition is

\[
 \begin{split}
 &R P_{\chi,N}(s_i',K)-P_{\chi,N}(s_i,K)
        -\partial_sP_{\chi,N}(s_i,K)(s_i'-s_i)\\
 &\quad=(q-2)P_{\chi,N}(s_i,K)
                   [1-R^{-1/(q-2)}]
       +{\cal F}_{\chi,N}(R;s_i,s_i',K).
 \end{split}
 \tag{28}
\]

Thus every actual mark and every actual receiving value has its own nonnegative remainder. Equation (28) is an identity, not a receiver refit.

For the dynamic statement here use outer power one, the one minimizing decision of (8), and the future-free center
\(\Xi_t=(X_t+(T-t)V_t,V_t)\), \(r=T-t\). Define \(E_{\chi,N}\) as the integrated minimized observation risk. Its exact SAC current is

\[
 dE_{\chi,N}
  =d{\cal C}_{\chi,N}
    +[{\cal R}_{\chi,N}-{\cal M}_{\chi,N}
          -{\cal D\!il}_{\chi,N}-{\cal S}_{\chi,N}]dt
    -dD_{\chi,N}.
 \tag{29}
\]

Here \(d{\cal C}_{\chi,N}\) is (23), integrated against the actual live \(G\,dK\); \({\cal R}_{\chi,N}\) is the full nonnegative receiving integral of \({\cal F}_q+{\cal F}_{\chi,N}\), times \(c_q\delta^{-q}\); and \(D_{\chi,N}\) is the actual nonnegative finite-removal secant at the one true killing measure. With \(F_i=(s_i)_+^q\), \(P_i=P_{\chi,N}(s_i,K)\), \(\Psi_m=G^{-1/(m-1)}\), the exact signed inverse-kernel term is

\[
 {\cal M}_{\chi,N}
  =c_q\delta^{-q}\int dy\sum_i E\left[
    1_{\rm live,I=i}G\left\{
    (q-1)F_i\frac{L_{\rm row}\Psi_q}{\Psi_q}
    +(q-2)P_i\frac{L_{\rm row}\Psi_{q-1}}{\Psi_{q-1}}
                         \right\}\right].
 \tag{30}
\]

The auxiliary dilation is the integral of
\(c_q\delta^{-q}(F_i+P_i)\partial_rG\); the source is the integral of
\((q/\delta)v_iG e_j\). Physical transport cancels in the future-free chart exactly as in SAC. In particular the sign in (29) is minus the displayed \(\partial_rG\) contribution.

FLG's two neighboring full-mark bounds give

\[
 {\cal M}_{\chi,N}\le C_*E_{\chi,N}/r
 \tag{31}
\]

with no dependence on \(N\). Both actual current and exact decision are retained in (29). No derivative of a decision minimizing a different functional is discarded. The static outer-\(p\) estimate (21) does not silently stand in for an outer-\(p\) dynamic identity; if such a current is used, its own chain and finite-removal terms must be retained.

## 8. True source, gray and box payments

The loss is at most twice the base loss and its source slope at most twice the base slope. Therefore all FLG source payments hold with the fixed factor two, uniformly in \(N\).

At a true middle gray receiver, \(H'\ge\delta+\eta\ge a_i\), so \(s_i'\le0\). Every integrand in (6)--(8) is exactly zero, for every \(K\) and \(N\). Its true removal secant is consequently zero.

At a true opposite receiver the loss is bounded by

\[
 2c_q[1+\eta/\delta+O_*'/\delta]^q.
\]

RHI's actual receiving probability and FLG's finite raw moments pay this through the same \(\sqrt\alpha\,e^{C{\cal A}}\) bound. The exact extension discrepancy is paid on that same actual event.

At the true box, growth is still only the base raw power \(q\alpha\); no \(K\) or \(N\) power appears in the receiving value. The fixed-\(\alpha,q,N\) limit therefore has the same \(R_j^{q\alpha-\beta}\) vanishing tail as the base. The finite extra derivative coefficient may depend on \(N\) during the preliminary clock localization, but its own statewise bound is integrable at each fixed classical parameter and does not alter the receiving-tail estimate.

## 9. What remains unresolved

PCM30 proves (21), (23)--(24), and the one-envelope full-mark current (29). It permits a very large finite shift cutoff without a face, source, receiver, or KKT penalty depending on that cutoff.

It does not establish a favorable lower bound for the horizon-weighted signed quantity

\[
 d{\cal C}_{\chi,N}
   +[{\cal R}_{\chi,N}-{\cal D\!il}_{\chi,N}]\,dt.
 \tag{32}
\]

The clock amplification depends on the same actual accumulated clock \(K\). A first-moment probability estimate for \(K\) cannot be substituted under its \(dK\)-weighted current. Also the small endpoint difference in (21) does not pay an unsigned integral of that difference against \(dr/r\) or \(r^{-\gamma-1}dr\).

The next mathematically legitimate action is to analyze the signed dilation in (32) at this one actual minimizing decision, or to derive a separate exact comparison of the two envelopes. The unrestricted target remains open.

## 10. Frozen supporting sources

- SAC30 v1: `a6c7255273ce317e5358d7fc85952b039c59ecef`.
- FLG30 v2: `9a49d2ac18389fc7bc1c1ce48535ac1b0d012f5a`.
- FKG30 v1: `c8b280815e3e4b819260dc09a2addd6345481ed4`.
- FNH30 v1: `dea844896c405a7027642b6d49dd67c5190eb1f7`.
- RHI28: `7b8cb6108da54d0dbe763823c233e2c02f381f58`.
- CPB v2: `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
- WFC30 v1: `609928baa2f39b5307d6e4d15a1f5f7ae8c82a90`.

This note is a new derivation from the displayed native inputs. It is not a reconstruction of an earlier lost file and has not yet received independent audit.
