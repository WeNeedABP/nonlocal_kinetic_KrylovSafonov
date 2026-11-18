# LDS30 v2 — Linear auxiliary stability at actual trimmed decisions

Date: 2026-11-18. Research window: 14:15:50–22:15:50 UTC.
Status: proved auxiliary comparison, independent audit pending. This note does not resolve the native receiving-reserve difference.

## 1. Source and purpose

ETP30, frozen blob 20486e40ead791c69f849ca896fa73d73ca697d1, proves the early-gray taper and a square-root bound for the auxiliary dilation change between the two actual minimizing decisions. NAC30, blob 80d622fa635bf9a0ae336bf34f0a515d6bea29bb, treats its exact inverse-kernel decomposition. FQS30, blob 39c3b06d8d93225dcef4cca9979c689f843f0c6a, supplies the fixed-power variable-profile observation. FRC30, blob 4c2b5dc7289632d098e57b468e03d6ef31b0066c, supplies the actual increasing clock C=K+J if that clock is used.

The present note improves the static two-decision comparison to a bound linear in the added optimized risk. It uses an honest phase fence and a trimmed decision interval. Both actual minimizers are retained throughout.

## 2. Abstract outputwise lemma

Fix q>2, delta>0, and epsilon in (0,delta/2). Let

\[
 0\le h_+\le\epsilon/4,\qquad 0\le h_-\le\epsilon/4.
\tag{1}
\]

For i=0,1 let mu_i be arbitrary finite nonnegative measures on heights h in [-h_-,h_+], with any additional nonnegative weights absorbed in mu_i. Define

\[
 F_i(s)=c\delta^{-q}\int(s-h)^q\,d\mu_i(h),
 \qquad \epsilon\le s\le\delta-\epsilon,\quad c>0.
\tag{2}
\]

All powers in (2) have strictly positive arguments. Zero measures are allowed. Let R_i be differentiable nonnegative nondecreasing convex functions satisfying

\[
 0\le R_i'(s)\le {q\over s-h_+}R_i(s).
\tag{3}
\]

Convexity is convenient for existence and the KKT statements; the proof only needs those statements at the actual minimizers. Let a_0 minimize

\[
 F(a)=F_0(a)+F_1(\delta-a)
\]

on [epsilon,delta-epsilon], and let a_1 minimize

\[
 F(a)+R_0(a)+R_1(\delta-a)
\]

on the same interval. Put

\[
 Q=F(a_1)+R_0(a_1)+R_1(\delta-a_1)-F(a_0).
\tag{4}
\]

Then Q is nonnegative and

\[
 \begin{split}
 &|F_0(a_1)-F_0(a_0)|
  +|F_1(\delta-a_1)-F_1(\delta-a_0)|\\
 &\hspace{25mm}\le C_q Q.
 \end{split}
\tag{5}
\]

The constant is independent of the measures, their masses, their balance, and the size of the augmentation. Since every own loss is nondecreasing in its own decision coordinate, the left side is also the integral of the absolute change of each individual own loss.

### Proof

It suffices to treat a_1>a_0. Set d=a_1-a_0, b_1=delta-a_1, b_0=b_1+d, and D_i=F_i'. The constrained KKT conditions have the correct signs even at the endpoints:

\[
 D_0(a_0)\ge D_1(b_0),\qquad
 D_0(a_1)-D_1(b_1)
 \le R_1'(b_1)-R_0'(a_1)\le {qR_1(b_1)\over b_1-h_+}.
\tag{6}
\]

The first inequality holds because a_0 is not the upper endpoint; the second holds because a_1 is not the lower endpoint. Monotonicity gives

\[
 0\le\Delta D:=D_0(a_1)-D_1(b_1)
\tag{7}
\]

and, since b_1-h<=b_1+h_-,

\[
 D_1(b_0)\ge
 \left(1+{d\over b_1+h_-}\right)^{q-1}D_1(b_1).
\]

Consequently Bernoulli's inequality gives

\[
 \Delta D\ge { (q-1)d\over b_1+h_-}D_1(b_1).
\tag{8}
\]

If d<=b_1+h_-, equations (6)–(8) imply

\[
 dD_1(b_1)\le C_q R_1(b_1),\qquad
 d\Delta D\le C_q R_1(b_1).
\tag{9}
\]

Here (b_1+h_-)/(b_1-h_+)<=5/3 by (1). Throughout [a_0,a_1], both D_0(a) and D_1(delta-a) are bounded by D_0(a_1): for the second one use D_1(delta-a)<=D_1(b_0)<=D_0(a_0). Thus the left side of (5) is at most

\[
 2dD_0(a_1)=2d[D_1(b_1)+\Delta D]\le C_q R_1(b_1)\le C_q Q.
\tag{10}
\]

If d>b_1+h_-, then b_0-h<2d for every height. Set

\[
 I=F_0(a_1)-F_0(a_0),\qquad
 J=F_1(b_0)-F_1(b_1).
\]

Convexity and (6) yield

\[
 I\ge dD_0(a_0)\ge dD_1(b_0)
 \ge{q\over2}F_1(b_0).
\tag{11}
\]

Since J<=F_1(b_0),

\[
 F(a_1)-F(a_0)=I-J
 \ge(q/2-1)F_1(b_0)\ge(q/2-1)J.
\]

It follows that

\[
 I+J\le {q+2\over q-2}[F(a_1)-F(a_0)]\le C_q Q.
\tag{12}
\]

The case a_1<a_0 is symmetric. This proves (5).

## 3. Small relative gradient perturbations give comparison with the actual added loss

Assume additionally

\[
 0\le R_i'(s)\le\rho F_i'(s),\qquad \rho\le1.
\tag{13}
\]

For a_1>a_0, (6) now gives Delta D<=rho D_1(b_1). If D_1(b_1)=0, it also forces D_0(a_1)=0. Since every own power has a strictly positive argument, both base measures then vanish; (13) makes both R_i constant and (15) is immediate. For the remaining case D_1(b_1)>0, combining this with the full power inequality preceding (8) gives

\[
 {d\over b_1+h_-}
 \le(1+\rho)^{1/(q-1)}-1<1.
\tag{14}
\]

Thus only the short-displacement case occurs. Equation (10), and its symmetric version, imply

\[
 \begin{split}
 |F_0(a_1)-F_0(a_0)|
 +|F_1(\delta-a_1)-F_1(\delta-a_0)|
 &\le C_q R_{\rm act},\\
 R_{\rm act}\le Q&\le C_qR_{\rm act},
 \end{split}
\tag{15}
\]

where R_act=R_0(a_1)+R_1(delta-a_1). This conclusion uses the added loss at the augmented optimizer. Without a condition such as (13), comparison of Q with R_act has not been claimed.

## 4. Application to actual tapered PCM losses

Let the immutable bit be i, let H be its live folded own height, and let

\[
 T(H)=((g-H)_+/g)^m,\qquad
 \ell_i(a,H)=c_q T(H)\delta^{-q}(a_i-H)_+^q,
\quad a_0=a,\ a_1=\delta-a.
\tag{16}
\]

Here m and q are fixed, and delta may be fixed independently of alpha. At a fixed output y, absorb T(H)G_r(y-Xi) and the actual live native law into the measures in (2).

For any actual clock C>=0, any finite cutoff N, any chi in (0,1), and any multiplier b>=0, define

\[
 \begin{split}
 P_q(s,k)&=s_+^q-(s-k)_+^q,\\
 P_{\chi,N}(s,C)&=
 \int_1^N P_q(s,\zeta C)\,\chi\zeta^{-1-\chi}\,d\zeta,\\
 R_i(a_i;y)&=
 b c_q\delta^{-q}\int
 T(H)P_{\chi,N}(a_i-H,C)G_r(y-\Xi)\,d\mu_i .
 \end{split}
\tag{17}
\]

The exact elementary inequality

\[
 0\le\partial_sP_q(s,k)\le {q\over s}P_q(s,k)
 \quad(s>0)
\tag{18}
\]

proves (3), since a_i-H>=a_i-g. Positive mixing and multiplication by b preserve it. In particular, the lemma is uniform in b and N; it does not require b<=1.

If C<=kappa on the live population, integration of

\[
 {\,\partial_sP_q(s,\zeta C)\over q s^{q-1}}
 \le\min(1,(q-1)\zeta C/s)
\]

against the Pareto mixing law proves

\[
 R_i'\le
 C_{q,\chi}\,b
 \left({\kappa\over\epsilon-g}\right)^\chi F_i'.
\tag{19}
\]

Thus (15) applies whenever the right-hand coefficient is at most one. This is an outputwise actual-prior statement; it requires no transfer of ordinary-time estimates to a dK-weighted law.

## 5. Honest fences and trimmed fine faces

In Sections 5–7 fix a structural delta in (0,1/8], independently of alpha. The later constants may depend on this fixed delta. In particular, if delta were allowed to vary, (28) would require the explicit factor delta^(-chi); no such varying-delta claim is made here.

Let L=log(1/alpha), choose 0<r_trim<1, and set

\[
 \epsilon=\alpha^{r_{\rm trim}},\qquad
 g=\alpha A,\qquad A\to\infty,\quad A=o(L).
\tag{20}
\]

An actual phase first-exit fence at R=alpha^{-M}, with M fixed, and the native AHB estimate give, before that exit,

\[
 -H\le h_-=C_M\alpha L=o(\epsilon),\qquad H<g=o(\epsilon).
\tag{21}
\]

Thus (1) holds for small alpha. The phase fence is an actual stop. Its genuine unbounded receiving loss remains in the current. Fixed raw moments and the original maximal tail give a receiving debit at most C alpha^{M beta/2} after Cauchy–Schwarz, with fixed polynomial loss powers and some fixed original-law beta>0. Multiplication by a subpower b<=exp(CA) preserves its vanishing. M can be chosen first to pay any prescribed fixed power of alpha.

The middle early-gray receiving loss is exactly zero because T(H')=0 for H'>=g. The other true receiving events are still present; this lemma does not delete them.

ETP's fine-copy geometry uses g/alpha=A, so its fine age may remain

\[
 r_f=\exp(-\sigma K A).
\tag{22}
\]

At a good fine output there is at most one live color. Trimming prevents an exactly zero decision loss, but selecting the appropriate endpoint epsilon or delta-epsilon gives instead

\[
 \ell_{\rm good}\le C\epsilon^q T(H)
\tag{23}
\]

because h_-=o(epsilon). The integrated taper moment is bounded. Hence the new fine face is O(alpha^{r_trim q}), multiplied at worst by exp(CA). Choose the fixed q large enough for all prescribed fixed-power debits. This is a real fine-floor change, and is retained.

For the record clock C=K+J, use its actual combined stop if C<=kappa is needed. The jump that first crosses kappa is never truncated to kappa; only the pre-stop live law enters (19), and the true receiving loss is kept separately.

## 6. Linear dilation comparison for the FQS observation

Take the legal FQS schedule

\[
 A=L^\theta,\qquad {1\over2}<\theta<1.
\tag{24}
\]

All fixed powers, profile parameters, and noise amplitudes are chosen before alpha tends to zero. FQS has b_A-1=c_profile/log A. For its normalized observation noise Z and score S=r partial_r log G_r, with alpha held fixed in partial_r, the profile estimates give

\[
 \begin{split}
 |S|&\le C\quad\hbox{on }|Z|\le e^{A^2},\\
 \int_{|Z|>e^{A^2}} (1+|S|)^k G_r\,dy
 &\le C_k e^{-c_k A^2}
 \end{split}
\tag{25}
\]

for every fixed k. The first bound follows from
(log(e+e^{2A^2}))^{b_A-1}<=C. The second follows directly from the fast profile and the fixed Student component: their tails beyond e^{A^2} have an exponential bound in A^2, uniformly in b_A near one. Compatible anisotropic scaling and any fixed full-noise amplitude change only constants.

Let E_0(r) and E_b(r) be the two actual optimized risks on the same trimmed live law, and let Q(r)=E_b(r)-E_0(r). Let Dil_0 and Dil_b denote only the explicit observation-kernel dilation, using each risk's own actual minimizing decision. Equations (5), (25), and the fixed raw moment bounds give

\[
 |\operatorname{Dil}_b-\operatorname{Dil}_0|
 \le {C Q(r)\over r}
      +{C(1+b)e^{-c A^2}\over r}.
\tag{26}
\]

Indeed, on the core, the base component difference has integrated absolute value at most C Q by (5); the added loss at the augmented decision is at most Q. On the tail, both base losses are bounded by a decision-independent polynomial in O/g and O/delta. The added loss is at most b times the base loss because the mixing mass is at most one. Integrating the independent observation noise gives the second term.

If (19) is at most one, the stronger form is

\[
 |\operatorname{Dil}_b-\operatorname{Dil}_0|
 \le {C R_{\rm act}(r)\over r}
      +{C(1+b)e^{-c A^2}\over r}.
\tag{27}
\]

No Gaussian frozen-current comparison is used here. In particular, neither the Gaussian clock obstruction nor the radial transverse-tail obstruction is being contradicted.

For a first-moment clock bound E C<=m_C, a direct finite-moment estimate of (17), tested at the base optimizer, yields

\[
 0\le Q(r)\le C b\,m_C^\chi
 \quad\hbox{provided }2\chi\le1.
\tag{28}
\]

To check this without an optimizer assumption, use
P_chi,N(s,C)<=C C^chi s^{q-chi}, the fixed upper decision bound, Cauchy–Schwarz, E C^{2chi}<=(E C)^{2chi}, and the fixed raw taper moments. For C=K this is C b alpha^chi; for C=K+J it is C b(alpha log A)^chi.

## 7. Time-dependent augmentation and what remains

Choose a fixed nu>0 and b(r)=r^{-nu}, r>=r_f. Then b<=exp(nu sigma K A) is subpower in alpha. If kappa=alpha A^c with fixed 0<c<1 and epsilon=alpha^{r_trim}, equation (19) tends to zero:

\[
 b(\kappa/(\epsilon-g))^\chi
 \le \exp(CA)\alpha^{\chi(1-r_{\rm trim})}A^{c\chi}
 \longrightarrow0.
\tag{29}
\]

Thus (27) is available uniformly on the allowed age interval. Along physical time r=T-t, differentiating the actual minimized augmented objective gives the exact additional positive term

\[
 { \nu\over r}\,R_{\rm act}(r).
\tag{30}
\]

This is an envelope derivative at the augmented risk's own optimizer. There is no derivative of that optimizer in (30).

Equations (27) and (30) permit payment of the *dilation difference alone* by choosing fixed nu sufficiently large. The remaining tail in (27) vanishes after all fixed age weights, because A^2 grows faster than L and b and the age weights cost only exp(CA). Likewise (28) makes all fixed age-weighted endpoint and explicit auxiliary errors of order alpha^chi times exp(CA), up to powers of log A.

A full current argument must still retain:

1. the exact inverse-kernel difference and each of its positive hinge components;
2. the difference of the full true receiving Fenchel reserves at the two distinct actual decisions;
3. the native continuous clock comparison, with the same time-dependent multiplier b;
4. every true phase, opposite-color, and combined-clock receiving sink;
5. the correct signed weight derivative when a weighted current is integrated.

In particular, (5), (15), and (27) do not by themselves control a dK-weighted loss or an actual receiving reserve. They are rigorous ordinary-output comparisons that can be combined only with separately verified native identities.


## Version record

Version 1 is preserved as blob d6c8e59ac874c35dc1526406b0093507b1a6d673. Independent auditor /root/repository_identity identified two harmless but necessary scope clarifications: the zero-gradient degeneracy before dividing in (14), and the fixed structural delta premise for Sections 5–7. Version 2 adds those declarations. No estimate for the nondegenerate fixed-delta regime changes.
