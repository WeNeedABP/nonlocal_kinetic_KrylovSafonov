# SAR30 — Stationary actual-law radial complexity with small full-future work

Date: 2026-11-18. Author: `/root/repository_identity`, with the stationary/Gram route checked in discussion with `/root` and `/root/forecast_energy`.
**Complete auxiliary theorem; independent audit requested.**

This strengthens HSX30 from an almost-everywhere phase-kernel obstruction to an obstruction on a genuine evolved stationary-modulo-period law. It also strengthens FTM30's canonical-reference example: every angular-plus-bounded-Hilbert representation with an actual logarithmic-square remainder has a budget growing linearly with the number of radial columns. The full-future field, original source and actual native work can all be uniformly small. The construction still has only one near-constant height and no two-anchor or complementary two-color normalization. It is not a counterexample to the repository target.

Sources: HSX30 `c6898e71fe80970d1a7b543641127421af7fdae3`; RPC30 `ab637eabefe1e31384567f4442c5cd510f66e616`; FTM30 v3 `e19e3c22b8541480a637a54dddcc1d40679eba7f` and its review `5e4a707ea9bcda23d872b4cdce8e0add88729ae8`; HBP30 v3 `d3f7122132df16179a50cae55ad02bc1c5fd9ab0`; GMR30 `fe2c365ba0b30b0a3c7dbbf0ee457f969ed67447`.

## 1. Statement

Fix one tuple in dimension one, 0<sigma<2 and 0<lambda<Lambda. Put m_0=(lambda+Lambda)/2, a=Lambda/2, ell=lambda/2 and U=Lambda+lambda/2. Fix 0<T<=1. There is a sequence of finite smooth periodic fields H_N(t,v) and prescribed selected rows

`q_N(v,w)=m_0-a tanh(delta_w^2 H_N/(alpha^2 min(w^2,1)))`

with the following properties.

1. Every q_N is increment-even, retains the complete stable mark line, and lies in [ell,U]. It has a genuine conservative Euclidean kinetic law, with X'=V and zero symmetric-truncation velocity drift, whose velocity modulo one fixed period is stationary.
2. The ORIGINAL comparison row is the constant m_0 in [lambda,Lambda]. In the declared backward convention, `(T+m_0 L_sigma)H_N=e_N<=0` on the whole future strip. The height is positive and of size G alpha. Its source, material derivative, absolute stable curvature and full nonnegative selected clock are bounded by `C alpha^2 n_*^(sigma-2)`, independently of N.
3. There are N disjoint positive radial bands I_j of logarithmic width log 2. On the actual law in item 1, every representation

`q_N(V_(t-),w)=d(t,w)+A_t+<b(t,w),a_t>+r_t(w)`                 (S1)

which holds for `dt dP nu(dw)` almost every positive mark, with deterministic band-integrable d and b, an arbitrary scalar radius-independent A_t, a separable Hilbert feature satisfying `||b||<=B`, `||a_t||<=R`, and arbitrary predictable actual histories, obeys

`(BR)^2 + (1/T) E integral_0^T integral_(union I_j)
                    |r_t(w)|^2 dw/w dt >= c N-C`.              (S2)

The positive constants depend only on the fixed tuple and fixed construction constants, not on N, alpha, n_*, the Hilbert dimension, or the proposed representation. If the error integral is infinite the inequality is immediate. No restriction of (S1) to a full phase-Lebesgue set is required: it is an actual-law assertion.

Consequently the actual GMR, GMI or deterministic GHR remainder norms cannot be uniformly bounded together with a bounded Hilbert budget for this family, even after arbitrary deterministic centering and arbitrary angular-reference changes. The proof below states exactly why their mark weights dominate the logarithmic-square quantity in (S2).

## 2. A stationary interval-mass lemma

Let mu be any invariant probability for an increment-even periodic row q between ell and U, interpreted on a circle of length P. For any interval Q on the circle of length R<=P, and any subinterval B with closure inside Q and length r, there is a structural constant c_I>0 such that

`mu(B) >= c_I (r/R)^(1+sigma) mu(Q)`.                        (S3)

Only the fixed-ratio case will be used. To prove it, choose a nonnegative smooth periodic cutoff phi supported in B, at least one on its middle half, with bounded maximum and second derivative at most C r^-2. Pairing all marks gives

`L_q phi(v) >= -C U r^-sigma` on B.

Outside B the generator is nonnegative, since phi(v)=0. For v in Q outside B, retain just receiving points in the middle half of B. Using a common interval lift to the line, the receiving displacement has magnitude at most R, so

`L_q phi(v) >= c ell r R^(-1-sigma)`.

Stationarity gives zero after integrating the full generator. Hence

`C U r^-sigma mu(B) >= c ell r R^(-1-sigma) mu(Q\B)`.

Rearranging proves (S3), after changing a structural constant. The full stable tails have favorable sign outside B and are included in the bounded negative estimate inside B. The argument applies to intervals crossing the circle's chosen coordinate cut by using a different lift. It assumes no density or regularity of mu.

## 3. Selected columns and uniform derivative bounds

Fix K>=100, C_*>0 with tanh(C_*/4)>=tau:=31/32, and a minimum integer frequency ratio L_0 sufficiently large that

`K/L_0 <=1/2,  K/L_0^2 <=1/1000,
 K/L_0^(2-sigma) <=1/2`.

Let c_j=C_* K^(j-1). Frequencies n_j will be integer multiples of a base n_*>4, with every successive ratio at least L_0; a stronger recursive choice is made in Section 4. Put I_j=[1/n_j,2/n_j]. For any finite N define

`h_N(v)=alpha^2 sum_(j=1)^N (c_j/n_j^2) cos(n_j v)`,

and form q_N from the second differences of h_N. Define the normalized band column

`f_j(v)=(1/(a log 2)) integral_(I_j) [q_N(v,w)-m_0] dw/w`.

Then |f_j|<=1. HSX's own-mode calculation, which only requires a lower bound on every successive frequency ratio, gives

`f_j(v)>=tau when cos(n_j v)>=9/10`,
`f_j(v)<=-tau when cos(n_j v)<=-9/10`.                       (S4)

Indeed the own mode on I_j has magnitude at least 0.9(4/pi^2)c_j; the lower modes cost at most c_j/(K-1), and all higher modes cost at most `4 c_j (K/L_0^2)/(1-K/L_0^2)`. Their sum leaves magnitude at least c_j/4 with the correct sign. Increasing any later ratio improves these estimates.

There is also a bound uniform in the final N:

`Lip(f_j) <= C_L c_j n_j`.                                (S5)

For lower modes, differentiating the selector argument costs at most sum_(l<=j) c_l n_l <=C c_j n_j. On I_j, each higher mode costs at most `4 c_l n_j^2/n_l`, and the sum is at most C c_j n_j because K/L_0<=1/2. Tanh is 1-Lipschitz, and band averaging preserves the bound. This checks explicitly that future modes do not destroy the regularity bound for an earlier column.

## 4. A recursive choice giving uniform actual Gram innovations

Every period Q of cos(n_j v) contains two subintervals B_+,B_- of a fixed positive fraction of its length, lying strictly inside Q, on which cos(n_j v)>=9/10 and <=-9/10 respectively. Choose the origin of the period so neither selected subinterval meets its endpoints. Since n_j/n_* is integral, these periods partition the base circle.

By (S3), any invariant mu for the FINAL row q_N satisfies

`mu(B_+),mu(B_-) >= c_0 mu(Q)`                            (S6)

with one structural c_0>0. For any real constant k, at least one sign subinterval has |f_j-k|>=tau. Therefore

`integral_Q |f_j-k|^2 dmu >= beta_0 mu(Q),
 beta_0=c_0 tau^2`.

Fix eta_0=beta_0/4, decreasing it below 1 if needed. We choose the infinite frequency sequence recursively so that, for every finite N and every invariant mu of q_N,

`dist_(L2(mu))(f_j, span{1,f_1,...,f_(j-1)})^2 >= eta_0,
 1<=j<=N`.                                               (S7)

For j=1 the preceding space consists of constants, and (S6) directly gives the stronger bound beta_0. Suppose (S7) holds through j-1. The Gram matrix G of the j functions 1,f_1,...,f_(j-1) has determinant at least eta_0^(j-1) by Gram--Schmidt, and trace at most j because every function has L2 norm at most one. The product of all but the smallest eigenvalue is at most `(j/(j-1))^(j-1)<=e`. Hence, for j>=2,

`lambda_min(G) >= e^-1 eta_0^(j-1)`.

Let g be the best L2 projection of f_j onto that span. Its norm is at most one. Its coefficient vector therefore has Euclidean norm at most `sqrt(e) eta_0^[-(j-1)/2]`. By (S5),

`Lip(g) <= D_j := C_L sqrt(e) sqrt(j-1)
                       eta_0^[-(j-1)/2] c_(j-1) n_(j-1)`.

Choose the integer ratio n_j/n_(j-1), in addition to being at least L_0, so large that

`(2 pi/n_j) D_j <= sqrt(eta_0)`.                         (S8)

This choice depends only on already fixed frequencies and structural constants. It does not depend on the final N or its invariant measure. The same bound applies even though the previous columns themselves contain the future modes, because (S5) was uniform in those modes.

On each period Q, g differs from one constant by at most sqrt(eta_0). The reverse L2 triangle inequality and beta_0=4 eta_0 then imply

`||f_j-g||_(L2(mu|Q)) >= sqrt(eta_0) sqrt(mu(Q))`.

Sum its square over the period partition to obtain (S7). This completes the induction. The recursively larger ratios retain every height/work summability condition from Section 3.

## 5. Actual-law nuclear lower bound and arbitrary history references

Fix almost every physical time. Work first in L2(mu_N), or equivalently in L2 of the full actual history probability space: functions of the current velocity modulo its period have exactly that same inner product. Let Pi remove the constant functions. Define the column operator

`T_N: R^N -> L2_0,   T_N e_j = a Pi f_j`.

The Gram--Schmidt residuals in (S7), normalized to unit vectors, are an orthonormal family u_j in L2_0. The partial isometry with columns u_j has norm one, and its trace pairing with T_N is the sum of the residual lengths. By trace-norm duality,

`||T_N||_1 >= a sqrt(eta_0) N`.                           (S9)

Let P_N be orthogonal projection in R^N onto the complement of the constant column vector. It removes ANY common radius-independent angular feature in (S1). The removed operator has rank one and

`||T_N(I-P_N)||_1 <= a sqrt(N)`,

because it is the L2 norm of the centered sum a sum_j f_j/sqrt(N), whose variance is at most a^2 N. Thus

`||T_N P_N||_1 >= a sqrt(eta_0) N-a sqrt(N)`.              (S10)

Now average (S1) over I_j using dw/(w log 2), and apply Pi and P_N. The deterministic baseline is killed by Pi; A_t is killed by P_N. Averaged Hilbert profile vectors have norm at most B. The operator from R^N to the feature Hilbert space has Hilbert--Schmidt norm at most B sqrt(N), while the feature-to-L2 operator has Hilbert--Schmidt norm at most R, by Parseval and E||a_t||^2<=R^2. Their product has trace norm at most BR sqrt(N). This proof directly permits arbitrary predictable history features; no phase-only factorization has been assumed.

Let

`E_t = E integral_(union I_j) |r_t(w)|^2 dw/w`.

Jensen gives squared Hilbert--Schmidt norm at most E_t/log 2 for the averaged remainder columns. Both orthogonal projections contract it. Its trace norm is therefore at most sqrt(N E_t/log 2). Combining with (S10),

`a sqrt(eta_0) sqrt(N)-a <= BR+sqrt(E_t/log 2)`.

Squaring with a harmless fixed constant and integrating physical time proves (S2). If E_t is not finite at some times, the integrated inequality follows by the same trivial infinite-budget convention. The angular feature need not be bounded: when the band errors are square integrable, any one averaged identity already supplies its L2 representative, and its common-column term is then annihilated exactly.

## 6. Genuine stationary laws and the whole-future classical field

For each finite N, q_N is continuous and periodic in v, even in w, and uniformly bounded between ell and U. Use FTM Section 5's explicit construction: restore ell below a small mark cutoff, interlace finite proposals with the constant stable motion, take an invariant law on the compact base circle, lift its initial distribution to one Euclidean period, and pass the cutoff to zero. Uniform bounded-row jump estimates and convergence on compact Euclidean smooth tests identify a genuine conservative full-row martingale solution. Periodic tests retain its stationary velocity-modulo-period law mu_N. No limiting uniqueness, invariant-density theorem, or phase-moment hypothesis is used.

Write c_sigma for the positive constant in `L_sigma cos(nv)=-c_sigma n^sigma cos(nv)`, and set

`D_N=m_0 c_sigma alpha^2 sum_(j<=N)c_j n_j^(sigma-2)`,
`H_N(t,v)=G alpha-D_N t+h_N(v)`.

Then, exactly,

`(T+m_0 L_sigma)H_N
 =-m_0 c_sigma alpha^2 sum_(j<=N)c_j n_j^(sigma-2)
                                  [1+cos(n_j v)] <=0`.        (S11)

Its absolute value, D_N, and the full absolute stable curvature are bounded by `C alpha^2 C_* n_*^(sigma-2)`, uniformly in N. The height oscillation is bounded by `C alpha^2 C_* n_*^-2`. Hence for fixed G>0 and sufficiently small alpha, independently of N, H_N stays positive and comparable to G alpha on 0<=t<=T<=1.

Its second differences are exactly those used to define q_N, and subtraction of the constant original row gives

`(T+L_(q_N))H_N=e_N-K_shape`,
`K_shape=(Lambda/4) integral delta_w^2 H_N
           tanh(delta_w^2 H_N/(alpha^2 min(w^2,1))) nu(dw)>=0`.

The full clock -e_N+K_shape is nonnegative and satisfies the same uniform small bound. These are true entire-strip identities evaluated on the genuine stationary-modulo-period law, not prescribed one-time material jets. All physical small and large marks are retained. By taking alpha small or the base n_* large, the source and all those work quantities become arbitrarily small without limiting N.

## 7. Comparison with the actual GMR and other remainder norms

Every I_j lies in (0,1). For a bounded actual error |r_t(w)|<=E_0, put M_t(w)=E|r_t(w)|^2 and ell(M)=1+log(E_0^2/M). For 0<=kappa<1 and xi=sigma(1-kappa)/2,

`M min(1,[w^2 ell(M)]^xi) >= M w^(sigma(1-kappa))
                            >= M w^sigma` on 0<w<1.

The zero-M convention is immediate. Multiplication by w^(-1-sigma) shows that GMR's actual norm dominates integral M dw/w on the selected bands. The same is true for GMI's capped power interpolation because E_0^2/M>=1, and for the deterministic GHR envelope because its squared envelope dominates M. Thus (S2) rules out a structural joint feature/remainder budget for ANY representation of this type on the actual stationary law. Deterministic mean subtraction and an arbitrary angular feature were already allowed in (S1), so neither evades the conclusion.

This remains a precise auxiliary obstruction. Each finite N may have some finite, N-dependent representation. The theorem says their budgets cannot remain structural as N increases. It does not assert failure of occupation regularity for these laws, failure of every possible analytic method, or failure of the target Holder estimate.

## 8. What is still absent

The fields have only one positive near-constant height and a small nonzero original source. They do not have the two separated normalized anchors or the complementary two-color information of the saved contradiction experiment. Passing their source and oscillation to zero makes that height constant. Therefore the actual-time theorem sought for the research law must use more than small full-future source, bounded near-bit height, and small native work: it must use the exact anchor/color structure, a different intrinsic norm, or another genuine communication mechanism.

## Version record

The identifier was corrected from SAC30 to SAR30 to avoid an existing repository identifier collision. The entire theorem and proof are unchanged. The first frozen text is preserved at `b07416d036693aec6b4da04162a9ca854b9dcb4c`.
