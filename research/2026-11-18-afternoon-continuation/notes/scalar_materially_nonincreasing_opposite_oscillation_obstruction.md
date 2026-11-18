# MNO30 — Unequal opposite oscillations defeat instantaneous material-monotone coercivity

**18 November 2026, version 1. Status: proved auxiliary snapshot counter-calibration.**
Even after MND's recordwise nonincreasing material compensation, the complete native current can be strictly negative on a common band of observation ages. The example has two fixed positive amplitudes of opposite signs, one common folded phase row, and the original constant comparison row \(k^*=\lambda\). Every true jump increment and the enlarged positive clock are retained.

This is a STATIC initial-history/material-jet calculation. It is not a whole-future classical solution, an evolved authorized anchor ensemble, a counterexample to MND's signed full-current comparison, or a counterexample to the repository target.

Sources: MND30 v2 `62b4264cc29fabe4f55534a108f30059861214dd`; FOS30 v2 `351964023851c6467663191f91c52c91f5a537a5`, its genuine Euclidean all-output/full-mark embedding, actual-seed extension and common-fold corollary; independent FOS review `014c82ecf550f1c3eb9e4d878f0f8a1237b40086`.
The coefficient below was independently reconstructed by /root and /root/communication before freezing.

## 1. Exact periodic experiment

Use circle probability \(dm=dv/(2\pi)\), while every stable mark ranges over the FULL real line:
\[
 L_\sigma h=\frac12\int_{\mathbb R}\delta_w^2h\,|w|^{-1-\sigma}dw,
 \qquad L_\sigma\cos=-c_\sigma\cos,\qquad
 c_\sigma=\int_{\mathbb R}(1-\cos w)|w|^{-1-\sigma}dw .
\]
Thus \(\int|\cos|\,dm=2/\pi\).

Fix
\[
 p=\frac14,\quad q=1-p=\frac34,\quad
 \lambda=1,\quad\Lambda=16,\quad\eta=\frac1{100},\quad
 s\in[s_-,s_+]=[1/20,1/10].
 \tag{1}
\]
Here \(q\) denotes only the majority entropy exponent; physical rows have subscripts below. Let \(a>0\) be small, chosen after all constants in (1), and set
\[
 a_0=-\eta a,\quad a_1=a,\qquad
 f_i(v)=a_i\cos v-|a_i|\le0,\qquad g_i=e^{f_i}.
 \tag{2}
\]
Both original periodic priors are \(dm\). The common exponential scale is \(\delta=c\alpha\). A common factor \(e^{-G/c}\) can be inserted by taking actual own heights
\[
 Y_i=G\alpha-c\alpha f_i.
\]
It multiplies all risks and currents by the same positive number and is temporarily suppressed.

Let \(P_s\) be Gaussian convolution of variance \(s\), and use the actual power risk and first variations
\[
 Q_i=P_sg_i,\quad F=Q_0^qQ_1^p,\quad
 b_i=F/Q_i,\quad C_i=P_sb_i,\quad B_i=g_iC_i .
 \tag{3}
\]
The slot weights \(\omega_0=q,\omega_1=p\) are outside \(b_i\).

The actual folded selector on the used branch is
\[
 q_i(v,w)=m_0+\frac\Lambda2
                       \operatorname{sgn}(\delta_w^2 f_i(v)),
 \qquad m_0=\frac{\Lambda+\lambda}{2}.
 \tag{4}
\]
Choose the ORIGINAL comparison row \(k^*\equiv\lambda\), and prescribe the exact material jet
\[
 T Y_i=-L_\lambda Y_i,\qquad
 T f_i=-L_\lambda f_i .
 \tag{5}
\]
The use of a constant comparison row is deliberate. There is no extremal-row substitution in this calculation.

## 2. MND compensation, its positive clock, and the complete current

Start the MND history at the selected physical time, so its history multiplier is initially one. Its corrected height has material derivative
\[
 T_{\rm record}Y_i^\downarrow=-|TY_i|\le0,
\]
while EVERY actual physical increment stays unchanged. Equivalently, its logarithmic weight has material derivative
\[
 T_{\rm record}\log g_i^\downarrow=|L_\lambda f_i|.
 \tag{6}
\]
The original normalized increasing clock and the compensated one are
\[
 \frac{\dot K_i}{c\alpha}=L_{q_i}f_i-L_\lambda f_i,\qquad
 \frac{\dot K_i^\downarrow}{c\alpha}
       =L_{q_i}f_i+|L_\lambda f_i|
       \ge\frac{\dot K_i}{c\alpha}\ge0.
 \tag{7}
\]
The last inequality follows markwise from the selector:
\[
 (q_i-\lambda)\delta_w^2f_i
       \ge\frac\lambda2|\delta_w^2f_i|.
\]
Thus no original favorable clock is lost.

At this initial history instant there is no gate receipt. The finite, COMPLETE native current is
\[
 \boxed{\quad
 {\cal N}^\downarrow_s
   =\sum_{i=0}^1\omega_i
       \left[
          \int L_{q_i}B_i\,dm
           +\int B_i|L_\lambda f_i|\,dm
       \right].
 \quad}
 \tag{8}
\]
To check (8) directly, use the true receiver ratio \(e^{\Delta_w f_i}\).
Its full jump-minus-height-tangent current is
\[
 \int q_i[
       e^{\Delta_w f_i}C_i(v+w)-C_i(v)
                          -C_i(v)\Delta_w f_i]\,g_i(v)\,\nu(dw)\,dm.
\]
Adding the TRUE clock in (7) cancels the tangent exactly and gives (8). All small marks are paired before integration. The absolute value in (8) is taken only AFTER applying the complete operator \(L_\lambda\); it is not distributed over individual marks.

The material part is recordwise nonincreasing as asserted, but it is not being substituted for a new phase-field transport inequality after forgetting history.

## 3. Exact first-order coefficient at fixed entropy power

Write \(\bar a=qa_0+pa_1\) and \(\bar a_{\rm abs}=q|a_0|+p|a_1|\). Uniformly for the fixed band (1),
\[
 Q_i=1-|a_i|+a_ie^{-s/2}\cos+O_{C^2}(a^2),
\]
\[
 b_i=1+|a_i|-\bar a_{\rm abs}
                   +(\bar a-a_i)e^{-s/2}\cos+O_{C^2}(a^2),
\]
\[
 B_i=1-\bar a_{\rm abs}
             +[a_i+(\bar a-a_i)e^{-s}]\cos+O_{C^2}(a^2).
 \tag{9}
\]
These expansions are at the FIXED \(p,\eta\), so their remainder constants are finite.

Since
\(\operatorname{sgn}(\delta_w^2 f_i)
=-\operatorname{sgn}(a_i)\operatorname{sgn}(\cos v)\)
away from null sets,
\[
 \int L_{q_i}\cos\,dm
       =\frac{\Lambda c_\sigma}{\pi}\operatorname{sgn}(a_i).
\]
Also
\[
 \int B_i|L_\lambda f_i|\,dm
       =\frac{2\lambda c_\sigma}{\pi}|a_i|+O(a^2).
\]
Consequently (8) becomes
\[
 \boxed{\quad
 {\cal N}^\downarrow_s
 =\frac{c_\sigma a}{\pi}
 \left[
   (\Lambda+2\lambda)(p+q\eta)
       -2\Lambda pq(1+\eta)e^{-s}
 \right]+O(a^2).
 \quad}
 \tag{10}
\]
The complete stable remainder is \(O(a^2)\): \(C^2\) control pays \(|w|\le1\), while the supremum pays the entire complementary tail.

For the exact constants in (1), the bracket is
\[
 4.635-6.06e^{-s}
 \le4.635-6.06(1-s)
 \le4.635-5.454=-0.819 .
 \tag{11}
\]
The elementary inequality \(e^{-s}\ge1-s\) makes this a rigorous uniform margin without numerical quadrature. Choosing \(a\) sufficiently small after (1), one obtains
\[
 {\cal N}^\downarrow_s
       \le-\frac{0.4c_\sigma}{\pi}a<0
                \qquad(1/20\le s\le1/10).
 \tag{12}
\]
The actual Gaussian copy is nonnegative, so subtracting it only strengthens (12).

The positive tiny amplitude \(\eta\) is essential. At \(\eta=0\) the first selector becomes \(q_0=m_0\); at every FIXED \(\eta>0\), its sign oscillation has full allowed contrast as alpha tends to zero. There is no claim of continuity through \(\eta=0\). Fixing \(\eta=1/100\) before alpha avoids any illicit exchange of these limits.

## 4. Genuine common-field Euclidean embedding

Here are the precise changes to FOS's already proved embedding; all of its analytic estimates still apply.

Choose its smooth spatial plateau masks \(\chi,A_0,A_1\), with period
\(\epsilon=\kappa^{-3}\), and define the ONE bounded common field
\[
\begin{split}
 W_{\alpha,\kappa}(x,v)
 ={}&(1-\chi(x/\epsilon))
       [G_\kappa\alpha+c\alpha\eta a(1+\cos(\kappa v))]\\
 &+\chi(x/\epsilon)
       [1-G_\kappa\alpha-c\alpha a(1-\cos(\kappa v))].
\end{split}
 \tag{13}
\]
Choose \(G_\kappa=O(\log\kappa)\) exactly as in FOS, and then take alpha sufficiently small at this fixed \(\kappa\).
The entire field lies in \([G_\kappa\alpha,1-G_\kappa\alpha]\), has the same global sharp alpha-Hölder UPPER modulus, and gives complementary own heights \(Y_0=W,Y_1=1-W\).

On the actual tag-0 plateau,
\(Y_0=G_\kappa\alpha-c\alpha f_0(\kappa v)\);
on the actual tag-1 plateau,
\(Y_1=G_\kappa\alpha-c\alpha f_1(\kappa v)\).
Every velocity receiver stays in its spatial plateau and in its correct fold branch. Hence the single common folded selector
\[
 q_{\rm fold}
 =m_0-\frac\Lambda2
   \psi\!\left(\frac{\delta_w^2H_{\rm fold}}
                     {\alpha^2\min(w^2,1)}\right)
\]
agrees on EVERY used edge with the smooth versions of (4). The smooth-selector limit is taken as alpha tends to zero at fixed \(\eta,a,\kappa\). Its normalization error is \(O(\alpha)\) after division by \(c\alpha\).

Prescribe the one ORIGINAL material jet
\[
 TW_{\alpha,\kappa}=-\lambda L_\sigma W_{\alpha,\kappa}.
 \tag{14}
\]
It gives (5) on both used plateaus. The free-flight construction of FOS realizes this bounded smooth material jet at the selected time. No whole-future equation is asserted.

Use the genuine Euclidean probabilities
\[
 d\mu_i=Z_{i,\epsilon}^{-1}\rho(x,v)A_i(x/\epsilon)\,dx\,dv,
\]
with FOS's strictly positive smooth Student envelope. Apply the same actual TLB barrier and source subtraction to the common folded field, and initialize the MND histories at this snapshot.
Writing
\[
 Z_\kappa=e^{E(t_*)/(c\alpha)-G_\kappa/c},\qquad
 h=\rho e^{-B(t_*)/(c\alpha)},\qquad {\cal H}=\int h>0,
\]
the actual weighted priors are
\[
 d\nu_i=Z_\kappa h A_i(x/\epsilon)
                       e^{f_i(\kappa v)}\,dx\,dv/Z_{i,\epsilon}.
 \tag{15}
\]

Choose any compact age band \([r_-,r_+]\subset(0,\infty)\) and covariance amplitude \(\theta_\kappa=C/\kappa^2\) so that its rescaled velocity variance lies in \([1/20,1/10]\). For example take
\(r_+=1,\ r_-=2^{-\sigma/2}\), and
\(\theta_\kappa=1/(10\sigma\kappa^2)\)
under the FOS convention \(2\theta_\kappa\Gamma_r\).

FOS's proof works for ANY two fixed positive smooth periodic profiles, not only one constant profile. In (23), replace its periodic \(1,Q_1^{\rm per}\) by
\[
 Q_i^{\rm per}=P_s e^{f_i}.
\]
Both have uniform positive upper and lower bounds for the fixed parameters. The periodic-primitive spatial homogenization, positive log-Lipschitz envelope comparison, two rescaled derivative estimates, and Gaussian backprojection therefore give the same global bounds and full-mark dominated limit.

The material compensation uses the ABSOLUTE VALUE of the complete modified material derivative. The extra barrier and deterministic-source terms change it by at most \(C(1+R^\beta)\), by the elementary inequality
\(\big||u+v|-|u|\big|\le|v|\).
Their integrated contribution is \(O(Z_\kappa)\), exactly as in FOS, and vanishes after division by \(Z_\kappa\kappa^\sigma\).
The rest of the true mark integrand is dominated by
\[
 C[z^2{\bf1}_{|z|\le1}
       +(1+|z|^\beta){\bf1}_{|z|>1}]|z|^{-1-\sigma},
 \qquad \beta<\sigma<2.
\]
No receiving tail is discarded.

Consequently, with the same ordered limits as FOS,
\[
 \frac{{\cal N}^\downarrow_{\alpha,\kappa}(r)}
             {Z_\kappa{\cal H}\kappa^\sigma}
   ={\cal N}^{\downarrow,{\rm per}}_{s(r)}
           +o_\kappa(1)+o_\alpha(1),
 \tag{16}
\]
uniformly on the chosen compact age band. The actual risk is
\(Z_\kappa{\cal H}\) times a fixed positive periodic risk, up to a vanishing relative error. Thus the strict negative native/copy inequality persists for finite Euclidean priors.

The actual RPG-seed extension is also unchanged: common convolution preserves the global likelihood-ratio bounds; relative derivative bounds and the actual first-moment seed estimate give local \(C^2\) convergence; the displayed full-mark dominator is uniform in sufficiently small seed amplitude. Fresh-seed production is nonnegative, and RSD pays the remaining accumulated signed seed transport. These are precisely the justified steps of FOS Section 7.1.

## 5. Exact implication and remaining limitation

One oscillating color with a constant other color does not detect the problem: the added MND material source repairs FOS's original first-order negative coefficient. The second, arbitrarily small but FIXED opposite oscillation activates the full selector contrast in the other color. Its own absolute material cost is only proportional to its small amplitude, while its contribution to the optimized receiving dual couples to the other color's larger oscillation. Formula (10) is the resulting complete-current calculation.

Therefore recordwise nonincreasing material heights, preserved positive curvature clocks, common folded phase weights, common phase rows, and common receiving increments do not ALONE imply an instantaneous arbitrary-prior moderate-risk coercivity theorem. The same field and compensation jet are used across the whole displayed age band.

This does not invalidate MND's actual signed current comparison, which includes all real gates and physical-time evolution. The present histories are initialized at one snapshot; no authorized anchor source, positive future strip, or fixed-window native-fidelity evolution has been constructed. Those hypotheses remain essential and untested here.
