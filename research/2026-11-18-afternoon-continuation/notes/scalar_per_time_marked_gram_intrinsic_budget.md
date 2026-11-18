# PMG30 — Per-time Gram innovations from genuine marked phase refresh

Date: 2026-11-18. Author: `/root/repository_identity`.
**Complete actual-law interface; independent audit requested.**

This is the nonstationary extension of SAR30's Gram/nuclear argument using the original-mark RSP30 lemma. It works at EACH fixed physical time, so deterministic radial profiles may vary arbitrarily in time. A mere Gram bound after averaging physical time would not have that property.

Sources: RSP30 v3 `3981eb7e5e3cf4273c845b1ce9ba6d405eae1881`, `communication_real_mark_slow_predictor_separation.md`; LVO30 `a8109ded0588cddb0ccd0b7205248b1bae4ef728`; SAR30 `8cc1992a150418414842b15addabd6b91b76966a`, `scalar_stationary_actual_radial_complexity.md`. The target-time refresh idea was independently proposed by `/root` and this author; `/root/communication` supplies its complete marked-path proof. This note supplies the all-law Gram and arbitrary-reference consequence.

## 1. Precise hypotheses

Let V be an existing scalar pure-jump velocity law with its ORIGINAL predictable even row q_t(w) between fixed positive ell and U, zero symmetric-truncation drift, and no continuous martingale part. The row may depend on time, kinetic position, and the complete history. Let V_0 lie in a compact set K inside an open velocity interval J, with r_*=dist(K,J^c)>0.

Fix tau in (0,1]. For each finite N suppose deterministic Borel functions f_j(t,v), 1<=j<=N, satisfy:

- `|f_j(t,v)|<=1` globally;
- on J, `f_j(t,v)>=tau` when `cos(n_j v)>=9/10`, and `f_j(t,v)<=-tau` when `cos(n_j v)<=-9/10`;
- on J, `Lip_v f_j(t,.)<=L_j`, uniformly in t and in the FINAL number of columns N.

The functions and their laws may change arbitrarily with physical time. No time derivative of f_j or of a projection below is assumed. The bounds L_j may depend on the already chosen frequencies but must not depend on future frequencies or the final N; an upper bound independent of those future choices is enough.

Let c_0,p_*>0 be the structural constants from RSP, with theta=arccos(9/10), delta=theta/2, and h_j=c_0 n_j^{-sigma}. Choose T_0<=1 so that the unchanged original maximal estimate gives

`P(sup_(s<=T_0)|V_s-V_0|>r_*/2)<=p_*/2`.                 (P1)

The good event uses a compact inner neighborhood: every true sender, its left limit, and every receiving position then lie strictly inside J. There is no killed or conditioned law.

Set

`eta=min(1/2, (p_*/2)(3tau/4)^2)>0`.                      (P2)

Choose n_1>4 large enough that h_1<=T_0/2, and choose each later frequency with n_j>2 n_(j-1), so that for j>=2

`(4pi+delta) sqrt(e) eta^[-(j-1)/2]
                      (sum_(i<j)L_i^2)^(1/2) / n_j <=tau/4`.
                                                                    (P3)

These are deterministic recursive choices. Additional lower bounds on frequency ratios may be imposed simultaneously.

## 2. Same-law separation from each actual best projection

For every fixed t in [h_1,T_0], let mu_t be the ACTUAL law of V_t. We claim

`dist_(L2(mu_t))(f_j(t,.), span{1,f_1(t,.),...,f_(j-1)(t,.)})^2
                                                      >=eta`
                                                                    (P4)

for every j<=N, simultaneously with constants independent of t and the final law.

For j=1 the best projection is a constant. It satisfies RSP's slow-predictor hypothesis with derivative zero, so the local RSP conclusion gives the lower squared distance in (P2).

Assume (P4) through j-1 at this same fixed t. The Gram matrix of the j functions 1,f_1,...,f_(j-1) has determinant at least eta^(j-1), by Gram--Schmidt, and trace at most j because the bounds |f_i|<=1 are GLOBAL. Thus its smallest eigenvalue is at least e^-1 eta^(j-1): the product of the other j-1 eigenvalues is at most `(j/(j-1))^(j-1)<=e`.

The best projection g_t of f_j has L2 norm at most one. Its coefficient vector has Euclidean norm at most sqrt(e) eta^[-(j-1)/2]. Consequently its Lipschitz constant on J is at most

`D_j=sqrt(e) eta^[-(j-1)/2](sum_(i<j)L_i^2)^(1/2)`.

Condition (P3) is exactly RSP's requirement for this predictor. Since t>=h_1>=h_j, the true marked source window is available. RSP v3 proves

`P(|f_j(t,V_t)-g_t(V_t)|>=3tau/4)>=p_*/2`.

This yields (P4) and completes the induction at the fixed t.

For clarity about predictability, g_t is a deterministic function once the target time and its deterministic one-time law have been fixed. Its value at each earlier true pre-mark state is therefore a predictable sending observable. It is not a random forecast of the future path, a changed coefficient, or a new continuation. The projection coefficients may vary arbitrarily as the target t varies because the proof uses no derivative in t.

## 3. What the marked lemma actually retains

The RSP proof reserves an actual finite channel with constant density on `2pi/n_j<|w|<4pi/n_j`. Receiving velocity modulo the period is Haar-uniform conditional on every sender. At a genuine marked birth it selects the phase arc opposite the sign of g_t at the pre-mark velocity. The original conditional maximal estimate gives a fixed probability that the full subsequent velocity stays within delta/n_j of the true receiver until t. The total displacement from the pre-mark sender is at most `(4pi+delta)/n_j`, so the slow predictor retains its sign gap.

The future quiet event is not compensated. Its conditional probability is bounded after the actual mark, and only the remaining predictable birth/arc selection is compensated. If S is the successful count and N_j the complete channel count, then `S<=N_j 1_{success}`. The deterministic channel intensity gives its exact second moment and Cauchy--Schwarz gives p_*. Finally the actual path event in (P1) is subtracted, without conditioning or deleting a stopping jump. This is why the conclusion is a per-time estimate on the unchanged law, not a free-flight or weak-occupation substitution.

## 4. Nuclear lower bound at every physical time

Fix t in [h_1,T_0]. Let Pi_t remove constants in L2 of the FULL actual history probability space at time t. Functions of V_t have the inner products from mu_t, so (P4) still applies in that larger space. Suppose the actual row's band averages on I_j=[1/n_j,2/n_j] have the form

`Q_j(t)=m(t)+s a f_j(t,V_t)`,

where a>0 and s is one fixed sign, common to all columns. Both s=1 (SAR) and s=-1 (the supported-inverse construction) are allowed.

Define `T_t e_j=s a Pi_t f_j(t,V_t)` from R^N to L2_0. The normalized Gram--Schmidt residuals are an orthonormal family. Pairing their partial isometry with T_t, with the common sign s included, gives

`||T_t||_1 >= a sqrt(eta) N`.                              (P5)

Let P_N remove the constant column vector. Its removed operator has rank one and trace norm at most a sqrt(N), since it is the centered sum of N functions bounded by one divided by sqrt(N). Hence

`||T_t P_N||_1 >= a sqrt(eta)N-a sqrt(N)`.                  (P6)

Now suppose, on this SAME law,

`q_t(w)=d(t,w)+A_t+<b(t,w),a_t>+r_t(w)`                   (P7)

for almost every physical time/history/positive mark, where d and b are deterministic (but arbitrarily time-dependent), d is integrable on each finite band, ||b||<=B, ||a_t||<=R in any separable Hilbert space, and A_t is any radius-independent scalar feature. All actual features and errors may depend on the entire history.

Average (P7) in dw/(w log 2). Applying Pi_t kills the deterministic baseline; applying P_N kills A_t. At THIS fixed t, the Hilbert profile matrix has Hilbert--Schmidt norm at most B sqrt(N), and the feature-to-history-L2 map has Hilbert--Schmidt norm at most R by Parseval. Their product has trace norm at most BR sqrt(N). Jensen bounds the squared Hilbert--Schmidt norm of the remainder columns by

`E_t/log 2`, where `E_t=E integral_(union I_j)|r_t(w)|^2 dw/w`.

Their trace norm is at most sqrt(N E_t/log 2). Combining with (P6) gives

`(BR)^2+E_t >= c a^2 N-C a^2`                             (P8)

for almost every t in the retained interval. Infinite error budgets are harmless. If A_t was not assumed square integrable, any one averaged identity supplies its L2 representative whenever E_t is finite; the common-column cancellation then applies exactly.

Integrating physical time, and using h_1<=T_0/2, gives

`(BR)^2 + (1/T_0) E integral_0^(T_0) integral_(union I_j)
                    |r_t(w)|^2 dw/w dt >= c a^2 N-C a^2`.     (P9)

Arbitrary time-dependent b and d remain legal because factorization and trace-norm comparison were performed separately at each t. No bounded Hilbert--Schmidt map over an uncontrolled time direct integral is being claimed.

## 5. Actual remainder norms and exact scope

For the small bands I_j inside (0,1), the actual GMR capped logarithmic norm dominates E integral |r_t(w)|^2 dw/w dt, exactly as in SAR Section 7. The GMI capped power norm and deterministic GHR envelope norm do too. Thus (P9) is an intrinsic actual-law lower bound for every angular/Hilbert/reference choice in those classes; deterministic centering and arbitrary history features have already been included.

This abstract theorem does not construct a field or verify its original equation. An application must separately establish the globally bounded columns, robust plateau signs, frequency-uniform local Lipschitz bounds, actual full-row law, and the declared plateau initial condition. Forecast's supported-inverse construction is being audited for that application. Even a successful one-height homogeneous application would still lack the two separated normalized anchors and complementary two-color information of the target contradiction experiment. No failure of the unrestricted Holder estimate is asserted.

## Version record

Version 2 explicitly requires n_1>4 and n_j>2 n_(j-1), so every selected band lies in (0,1) and the bands are pairwise disjoint. This makes the summed Jensen bound equal to the stated union-of-bands error bound. The intended superlacunary applications already satisfy these requirements. All proof steps are unchanged. Version 1 is preserved at `5bb99f78b048d57d2a53363f823396eadfda38de`.
