# EPR30 — Actual exponential gray, opposite, and box receipts have a uniform first-variation price

**18 November 2026, version 1.** Proposed complete receiving lemma; independent audit requested. It preserves the FULL un-killed native mark block and subtracts every actual death afterward. It does not infer native Fisher coercivity from the receiving bounds.

Sources: LAB30 `537b1de9aae40b7577f352c5d6d2f5edbd1eeda6`; its independent review `d82e2b1dfd5760710d3f53dd0bda6bd18edc7e2a`; TLB30 `708bd7a5e10f52a39c3a62922daca86c32b8a112` and review `02b0261c001fc09d9aa210495387f45a8db8b87d`; CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`; RHI28 `7b8cb6108da54d0dbe763823c233e2c02f381f58`; RSD30 `b97930a089b458deb5f6abd4ed54e82bea59f1c8`. Root proposed the live-mass/global-likelihood route; the exact proof, finite-secant convention, and coefficient tracking are written here.

## 1. Same law, same modified height, same stop

First use LAB on a fixed structural strip \([0,T_*]\). Its actual modified folded height and clock obey
\[
 d\widehat H_j=d\widehat M_j-d\widehat K_j,\qquad
 d\widehat K_j\ge dK_j,\qquad
 \widehat H_j\ge-C_*\alpha
 \tag{1}
\]
at every sender and true receiver for all sufficiently large \(j\), with the fixed-alpha classical limit first. The original fold clock is retained:
\[
 dK_j\ge{\lambda\over4}\int R_j(w)\nu(dw)\,dt .
 \tag{2}
\]
The immutable initial colors have masses
\(\pi_i\ge\pi_*>0\), compact initial phase support, and
\[
 E[|\widehat H_j(0)|;I=i]\le C\alpha+o_j(1).
 \tag{3}
\]
The upper bound needed below also follows from the original own-height first moment and the \(O(\alpha)\) initial barrier.

Let \(g=\alpha A\), where \(A\to\infty\), \(\alpha A\to0\), and use the honest own-height stop
\[
 S_j=\tau_j\wedge\inf\{t\ge0:
       Y_I(t,Z_t)+B_\alpha(t,Z_t)-E_{\alpha,j}(t)\ge g\}.
 \tag{4}
\]
This is the LAB/BGS stop, with its initial convention and all original terminal marks. It does not depend on the prospective observation horizon. There is no artificial death of every surviving record at \(T_*\); endpoint risks at the finite strip cap are kept as endpoint risks.

Before \(S_j\), the own branch equals the folded branch, and
\[
 \widehat H_j<g,\qquad
 R(t,Z_t)\le C(1+A)^{1/\beta}.
 \tag{5}
\]
Fix any \(c>0\), independently of alpha, and put
\[
 \Phi_c(h)=e^{-h/(c\alpha)},\qquad M_c=e^{C_*/c}.
 \tag{6}
\]
By (1), \(0<\Phi_c\le M_c\) on EVERY actual receiver, not only on live records.

## 2. Conditional stopped budgets and a genuine live color mass floor

Apply localized optional sampling to (1), separately under each original initial color. The negative endpoint is bounded by \(C_*\alpha\), and the actual barrier has finite beta-moment on a finite strip. Fatou/uniform integrability in the original CPB localization gives, uniformly for \(t\le T_*\),
\[
 E[\widehat K_j(t\wedge S_j);I=i]\le C_i\alpha+o_j(1),
\]
\[
 E[(\widehat H_j(t\wedge S_j))_+;I=i]
                                  \le C_i\alpha+o_j(1).
 \tag{7}
\]
No conditioning on an observation output is used in these bounds.

Partition genuine deaths as follows. Box deaths can be given priority in the partition.

* A gray death has \(\widehat H_j(S_j)\ge g\). Equation (7) bounds its probability up to time \(T_*\) by \(C/A+o_j(1)\). Every sufficiently distant classical box death belongs to this geometric class as well, although its sharper weight is used separately below.

* At any remaining positive-time death, \(\widehat H'_j<g\), so the own-color stop forces an opposite receiving raw value
\[
 Y'_I>1-[g+E_{\alpha,j}(T_*)].
\]
The original single-mark fold remainder is at least
\(1-2[g+E_{\alpha,j}(T_*)]\ge1/2\), for small alpha.
Evenness and the actual compensator therefore give
\[
 P(\text{opposite death by }T_*)\le C\,E K_j(T_*\wedge S_j)
                                  \le C\alpha+o_j(1).
 \tag{8}
\]
The terminal sending indicator is \(1_{\{t\le S_j\}}\). Replacing it by \(1_{\{t<S_j\}}\) is legitimate only in the \(dt\)-compensator, not in the marked sum.

* An initial nonzero opposite exclusion has probability \(O(\alpha)+o_j(1)\) by the prescribed original own-height first moment. Initial gray exclusions have the same \(O(1/A)\) bound as above. No initial fold-clock payment is claimed.

Thus the total removed mass before any \(t\le T_*\) is
\[
 P(S_j\le t)\le C/A+C\alpha+o_j(1).
 \tag{9}
\]
Choose a fixed \(L_0\), depending on \(T_*\) and the positive initial color masses, large enough that \(C_i/L_0\le\pi_*/8\). Markov's inequality in (7), together with (9), gives for all sufficiently large \(A\), small alpha, and then large \(j\),
\[
 P(I=i,\ S_j>t,\ \widehat H_j(t)\le L_0\alpha)
                                      \ge\pi_*/2 .
 \tag{10}
\]
Consequently the actual exponential-weighted live color masses satisfy
\[
 \boxed{\quad
 m_c:={\pi_*\over2}e^{-L_0/c}
 \le\int\Phi_c(\widehat H_j)\,d\mu_i^{\,\rm live}(t)
 \le M_c,\qquad 0\le t\le T_* .
 \quad}
 \tag{11}
\]
Both constants can be very large or small as functions of \(c\), but neither depends on alpha, the fine age, or large \(j\). This is the essential live mass floor; a small death probability alone would not give the required posterior bound.

## 3. The exact global observation ratio

Use the actual RSD/RPG observation with Gaussian covariance parameter fixed independently of \(c,\alpha\), structural Student exponent \(M>2d\), and rare-seed intensity \(0<\zeta\le\zeta_0\). In its normalized phase coordinates its density satisfies
\[
 c_0\zeta q_M(y)\le k_\zeta(y)\le C_0q_M(y),\qquad
 q_M(y)=c_M(1+|y|^2)^{-M/2}.
 \tag{12}
\]
These are the same actual kernel bounds, not a change of observation law. Their constants retain the chosen structural Gaussian amplitude and tail exponent, but are independent of \(c\) and \(\zeta\).

For any two normalized centers \(a,b\),
\[
 {k_\zeta(y-a)\over k_\zeta(y-b)}
 \le C\zeta^{-1}(1+|a-b|)^M
 \tag{13}
\]
uniformly over EVERY output \(y\). The Student inequality follows from
\(1+|y-b|^2\le2(1+|a-b|^2)(1+|y-a|^2)\).

At physical time \(t<T\), put \(r=T-t\). The forecast mean of a live phase is
\((x+(T-t)v,v)=(x-tv+Tv,v)\). The deterministic live support (5) and the actual kinetic scaling imply that the diameter of its normalized mean support is at most
\[
 U_A(r)=C_{T_*}(1+A)^{1/\beta}
                          (1+r^{-1-1/\sigma}).
 \tag{14}
\]
No bound is asserted for a dead receiving phase.

Let the actual observed weighted color profiles be
\[
 Q_i^{t,T}(y)=\int
   \Phi_c(\widehat H_j(t,z))K_{t,T}(y\mid z)
                       \,d\mu_i^{\,\rm live}(t,z).
\]
Combining (11), (13), and (14) gives
\[
 \boxed{\quad
 {\cal R}_A(r)^{-1}\le {Q_0^{t,T}(y)\over Q_1^{t,T}(y)}
                         \le{\cal R}_A(r),\qquad
 {\cal R}_A(r)=C_{c,T_*,p}\zeta^{-1}
        (1+A)^{M/\beta}(1+r^{-1-1/\sigma})^M .
 \quad}                                                   \tag{15}
\]
The label \(p\) on the harmless constant is optional at this stage; the mass-floor proof itself did not use an entropy exponent. The bound is uniform in \(y\), including outputs generated by arbitrarily distant actual receiving phases.

## 4. Actual optimized first variations, including population atoms

For the two-slot exponential envelope the optimized risk is exactly
\[
 {\cal F}(Q_0,Q_1)=Q_0^{1-p}Q_1^p,\qquad 0<p<1.
\]
Its first variations are
\[
 D_0{\cal F}=(1-p)(Q_1/Q_0)^p,\qquad
 D_1{\cal F}=p(Q_0/Q_1)^{1-p}.
\]
Equation (15) therefore implies the simple uniform bound
\[
 0\le D_i{\cal F}\le C{\cal R}_A(r).
 \tag{16}
\]
One can retain the better exponent \(\max(p,1-p)\) of \({\cal R}_A\); the weaker bound (16) is enough for the schedule below.

The same bound holds for the three-slot raw geometric risk
\[
 {\cal F}=(Q_0+Q_1)^{1-2p}Q_0^pQ_1^p,\quad0<p\le1/3,
\]
since its derivative is
\[
 {\cal F}\left({1-2p\over Q_0+Q_1}+{p\over Q_i}\right)
 \le1+p(1+{\cal R}_A)^{1-p}\le C{\cal R}_A .
\]

At a genuine positive-time population atom, the optimized removal is the finite secant integrated along the intermediate priors, not a formal derivative after the entire atom has been removed. Original marked jumps have probability zero at each deterministic time because their compensators have a \(dt\) density. Thus a deterministic-time death atom consists of continuous traces of live states. Those traces have the closure of the live support (5). Every intermediate prior has at least the post-removal weighted color masses in (11), and at most the pre-removal masses \(M_c\); hence (15)--(16) hold throughout that finite secant.

At an initial atom, use the original compact support and the pre- and post-filter mass floors. The pre-filter floor follows directly from Jensen and the \(O(\alpha)\) initial height moment; the post-filter floor is (11). Its true finite secant has the same uniform bound. Alternatively one may start the current with the already selected original live population and verify its coarse face directly; the two conventions must not be counted simultaneously.

## 5. Every true receiving phase is paid without being projected

Let \(\mathsf D_i(ds,dz,dh)\) be the genuine first-death receipt measure for color \(i\), with its actual modified folded height \(h=\widehat H_j(S_j)\) and actual phase \(z=Z_{S_j}\). There is at most one such record per original path. For a fixed horizon the actual removal current is
\[
 \sum_i\int\!\!\int
     D_i{\cal F}(s,T,y)\,
     K_{s,T}(y\mid z)\,\Phi_c(h)\,dy\,
                             d\mathsf D_i(s,z,h),
 \tag{17}
\]
with the finite-secant version at the atoms described above.

The kernel in (17) integrates to one even at an unbounded receiver. Therefore (16) bounds it by
\[
 C{\cal R}_A(T-s)\sum_i\int\Phi_c(h)\,d\mathsf D_i.
 \tag{18}
\]
This is a bound on the ACTUAL first variation at the actual live prior. It does not use only the small removed weight, does not recenter a receiver, and does not refit the observation.

The three receiving weights are:

1. **Gray:** \(\Phi_c(h)\le e^{-A/c}\), so its total weighted receipt mass is at most \(e^{-A/c}\). The sharper factor \(C/A\) is unnecessary.

2. **Opposite:** \(\Phi_c(h)\le M_c\), and (8), together with the initial opposite estimate when that convention is used, gives weighted mass at most
\(C_c\alpha+o_j(1)\).

3. **True box:** for fixed alpha and large \(j\), the actual barrier dominates the complete cutoff amplitude at every box receiver. More precisely,
\[
 {\,\widehat H_j(S_j)\over c\alpha}
 \ge {c_1\over c}R_j^\beta
       -{C_{T_*}\over c\alpha}(1+R_j)^\alpha-C_c
 \ge {c_1\over2c}R_j^\beta-C_c .
\]
Thus its total weighted receipt mass is at most
\[
 C_c\exp[-c_1R_j^\beta/(2c)].
 \tag{19}
\]
This is a genuine all-overshoot estimate and vanishes before alpha is decreased. Assign simultaneous gray/box deaths to one class once.

These estimates retain the FULL un-killed native exponential mark block before subtracting (17). The original fold clock is used to prove the probability estimate (8), not to subtract or weaken a native receiving reserve. This distinction matters for a future full native horizon comparison.

## 6. Exact fine-age schedule, with gamma zero allowed

Let
\[
 r_f=e^{-\sigma K A},\qquad \zeta=e^{-BA},
 \quad K,B>0,
\]
where all these constants are fixed before alpha. Let \(\gamma\ge0\) be any declared age-weight exponent; in particular \(\gamma=0\) is allowed. On \(r\ge r_f\), (15)--(16) give
\[
 r^{-\gamma}D_i{\cal F}
 \le C_{c,T_*,p}(1+A)^{M/\beta}
          \exp\{[B+M(\sigma+1)K+\gamma\sigma K]A\}.
 \tag{20}
\]
For \(r\ge1\), fixed-strip factors are included in the displayed constant. A horizon average over a subinterval of \([0,T_*]\) adds at most its fixed length to this bound.

Write
\[
 C_{\rm age}=B+M(\sigma+1)K+\gamma\sigma K .
\]
After the fixed-alpha classical limit, all actual gray/opposite receiving currents are bounded by
\[
 \boxed{\quad
 C_{c,T_*,p}(1+A)^{M/\beta}
       \left[e^{-(1/c-C_{\rm age})A}
                         +\alpha e^{C_{\rm age}A}\right].
 \quad}                                                   \tag{21}
\]
The true-box contribution vanishes by (19) at that prior limit.

Hence the receiving debit is \(o(1)\) provided
\[
 \boxed{\quad
 {1\over c}>B+M(\sigma+1)K+\gamma\sigma K,\qquad
 A\to\infty,\quad A=o(\log(1/\alpha)).
 \quad}                                                   \tag{22}
\]
This is only the receiving schedule. Its feasibility requires that the eventual native comparison declare its own constants and their dependence on \(c\). Nothing here asserts that a native clock is independent of \(c\). If such a clock is fixed before \(c\), one may choose \(c\) after it as in (22).

The large constants \(m_c^{-1}\) and \(M_c\) contribute only the fixed prefactor \(C_c\), not another coefficient of \(A\). No exponent involving \(1/p\) entered the likelihood-ratio argument. The rare auxiliary seed's own current is a separate RSD term; for the raw geometric risk it has its stated exponent \(p\), not REF's polynomial-root exponent.

## 7. The time-scaled barrier version

TLB gives the same argument on \([0,T_*]\), with
\[
 \widehat H_j\ge-C\alpha\log(2+T_*),\quad
 E\widehat K_j+E(\widehat H_j)_+
                  \le C\alpha\log(2+T_*)+o_j(1).
\]
Assume \(A\) is a sufficiently large multiple of \(\log(2+T_*)\), and retain TLB's alpha-horizon restriction. The live weighted mass floor and ceiling can then be chosen as
\[
 m_c(T_*)\ge C_{\pi,c}(2+T_*)^{-C/c},\qquad
 M_c(T_*)\le C_c(2+T_*)^{C/c}.
 \tag{23}
\]
The actual live normalized phase diameter has the additional explicit physical factor
\[
 C(2+T_*)^{1+1/\sigma}
             [A+\log(2+T_*)]^{1/\beta}
                     (1+r^{-1-1/\sigma}).
\]
Thus the same receipt bound holds with a prefactor bounded by
\[
 C_{c,p}(2+T_*)^{C/c+C_M}
                      [A+\log(2+T_*)]^{M/\beta},
 \tag{24}
\]
and with the opposite weight \(C_c\alpha\log(2+T_*)\) times the same polynomial horizon factors. The true-box exponential has the corresponding fixed-\(T_*\) spatial scaling in its negative exponent and still vanishes with \(j\) first.

No uniform diagonal limit in an independently growing horizon is claimed from (24). In particular \(c\) shrinking with another cutoff can make the polynomial horizon factor large. Conversely, if a future comparison genuinely permits \(\gamma=0\) and fixed \(c\), these formulas retain that possibility rather than inserting an unnecessary positive age exponent.

## 8. Remaining mathematical obligation

The ordinary source is removed by the actual barrier shift, and this note pays every genuine gray, opposite, initial, and box removal at the actual optimized first variation. It leaves the complete un-killed original exponential mark block available.

What remains is a valid same-law native comparison with the Gaussian copy over the prescribed horizons, together with its coarse/fine and auxiliary-seed parameter choices. The receiving proof supplies no such coercivity and does not claim a resolution of the unrestricted kinetic Hölder target.
