# Source-only freezing for the mirror Gaussian current carrier

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: same-original-history auxiliary theorem. The Gaussian amplitude is a fixed positive structural number, possibly smaller than the original matrix ellipticity. This pays the coherent-feature replacement for the positive-principal current; it does not prove the requisite coarse/history comparison.

## 1. Exact sources and carrier

Use the complete source assumptions L3–L7 of `challenge_logarithmic_clock_weighted_feature_freezing.md`, blob `7550048d9589a9076fed0208ce08f53d25b799b0`, and the same coherent terminal square roots from `duality_characteristic_square_root_features_and_once_paid_current.md`, blob `56f9d01231e3a51fda00c6efa620b396ecaf9e06`. In particular

    dg_i=-c_src g_i dt+dA_i+dM_i,  0<=g_i<=1,

the original square roots have the declared conditional lower drift at honest stopping times, and their optional root-jump process is dominated in conditional expectation by the original positive source. Write `delta_A=E(A_0+A_1)(T+2h)`. No source statement conditioned on the complete future clock is assumed.

The complete proof `duality_gaussian_future_leverage_source_freezing.md`, blob `a48791003474bfaa7613c26a05aea724baad88e6`, supplies the simultaneous inverse-Gramian tail and its good/bad-clock proof. Its independent audit is `c7a6c76a0cdf21faa814d6bc46d93e05aca6245a`.

The current source `challenge_positive_matrix_brier_risk_log_coercivity.md`, blob `9f6b30714c5459e2fba91c0d312930702b77895d`, was read completely. Its P14 uses an ACTUAL Gaussian covariance twice the heat matrix. Write

    ell_0(t,r)=||D_r^T Gamma_(t,r)^(-1) D_r||,

where Gamma is the strictly future heat Gramian without an amplitude factor. For the heat matrix `b[Gamma+q(1-s)D_rD_r^T]`, the literal mirror weight of P13 is

    k_b(t,q,s,r)=q kappa_s
       =(1/(2b)) q ell_0(t,r)/[1+q(1-s)ell_0(t,r)].          (M1)

The factor `1/(2b)` is exact. Fix `0<b<=1` as a specified structural parameter; constants are not asserted uniform as b decreases to zero. The numerator has no small-s factor. Therefore the earlier current weight `min(1,qs ell)/s` must not be substituted pointwise.

## 2. Complete fraction and mark integrals

For every x>=0,

    int_0^1 x/[1+(1-s)x] ds = log(1+x).                     (M2)

Consequently every small and large mark is retained by

    int_0^1 k_b ds=(1/(2b))log(1+q ell_0).                   (M3)

If the scalar clock has index `a=sigma/2` and intensity `c_a q^(-1-a)dq`, then

    int_0^infinity q^(-1-a)log(1+q ell_0)dq
              =ell_0^a pi/[a sin(pi a)].                    (M4)

Integration by parts reduces the constant to the elementary beta integral. At zero the logarithm is linear, and at infinity it grows logarithmically, so both endpoints are integrable.

For `h<=r<=2h` the normalized future Gramian has all inverse moments, uniformly in t and r after scaling. The actual Poisson Palm identity, integrating q with the STRICTLY future clock fixed, gives

    E sum_(t_j<=T) int_0^1 k_b(t_j,q_j,s,r)ds
                                         <=C b^(-1)T/h.     (M5)

The inserted current mark does not enter the strictly future Gramian. This is an estimate for a clock-only carrier, not a source expectation conditioned on the future.

## 3. Pathwise reduction to an honest current-mark weight

Retain the random variable K_h and exponent from a487:

    a=sigma/2, gamma=a/(1-a),
    L_h=1+log(2+T/h),
    ell_0(t,r)<=C K_h h^(-1/a),
    P(K_h>z)<=C(2+T/h)exp(-c z^gamma).                      (M6)

The two separated future clock intervals and the aligned-grid proof of that note are unchanged. In particular, for any prescribed polynomial smallness, choose

    K_*=C_* L_h^(1/gamma)

so that the corresponding moments of `K_h 1_(K_h>K_*)` are that small.

For K>=1 and x>=0,

    Kx/[1+(1-s)Kx] <= K x/[1+(1-s)x].                       (M7)

Thus the TRUE mirror weight is bounded pathwise by K_h times the honest deterministic carrier

    omega_b(q,s)=(1/(2b))
                  Cq h^(-1/a)/[1+(1-s)Cq h^(-1/a)],
    w_b(q)=int_0^1 omega_b(q,s)ds
                         =(1/(2b))log(1+Cq h^(-1/a)).        (M8)

This integrated weight is dominated by `C/b` times the exact logarithmic weight of the original source-freezing note, since

    log(1+x)<=int_0^1 log(1+xs)ds/s.

Its rolling-window moments and total moments therefore satisfy those already proved there, with the explicit factor `1/b`. There is no truncation of the original process.

## 4. Same-law source estimate and the mirror band gain

At a current mark define the coherent root and its literal pre-current reference by

    H_i^r(j,s)=E[sqrt(g_i(t_j+r))|
                         current operational past,complete clock],
    B_i^pre=sqrt(g_i(t_j-)).

Conditional Jensen is applied first under the complete-clock disintegration. It bounds the squared root difference by the actual post-to-future increment and the actual pre/post root jump, exactly as in L15 of the original note. The mirror weight and the event involving K_h are clock-measurable, so they can be retained at this Jensen step.

On `K_h<=K_*` use M7, then DROP that future event before using the original honest-source inequalities. The source is now weighted only by w_b(q), which is measurable at the completed current mark. L13–L14 give, for every p>1,

    E[deterministically weighted squared root differences]
       <=(C_p/b)[delta_A^(1/p)L_h^2+c_src T].                (M9)

On the complementary event all root differences are bounded. The contribution is bounded by `C K_h W_1/b`, where `W_1` is the total deterministic logarithmic clock weight. Its L2 norm is `O(2+T/h)`. The stretched-exponential inverse-Gramian tail and Cauchy–Schwarz therefore make the bad contribution at most `C b^(-1)(2+T/h)^(-2)`, by choosing C_* large enough. This argument allows arbitrary source/clock correlation.

Combining the two events gives a true-weight squared-root bound at each r. Cauchy–Schwarz under the actual weighted marked/fraction measure, M5, and the band length h then yield

    int_h^(2h)dr E sum_j int_0^1 k_b(t_j,q_j,s,r)
           sum_i |H_i^r(j,s)^2-g_i(t_j-)|ds
      <= (C_p/b) sqrt(T h)
          L_h^(1+(1-a)/(2a))
          [delta_A^(1/(2p))+sqrt(c_src T)+(2+T/h)^(-1)].
                                                                    (M10)

The identity `|H^2-B^2|<=2|H-B|` for roots in [0,1] supplies the last conversion. Both powers of `1/b` before Cauchy combine to the single factor `1/b` in M10, as they must: M1 is exactly `1/(2b)` times the b-independent mirror carrier.

The right side is summable over dyadic h for every fixed positive b. The same statement holds with the current-target conditional root in place of the pre-current root if the actual current-jump correction is omitted. The pre-current version M10 explicitly pays that real jump with the original reverse capacity.

## 5. Perspectives, logarithms, and a general normalization variant

Common observation channels contract M10. Homogeneous Brier and its E_2 variant have bounded first variations, so their risk replacement has the same bound. For the risk-log expression `R log(eM/R)`, the mass-sensitive concave continuity modulus, combined with the total weighted band mass `O(T/b)` from M5, adds only logarithmic factors. The resulting dyadic sum still converges. Alternatively the square-root continuity modulus gives an immediate summable `h^(1/4)` bound. A small population is not divided out.

Sometimes the mirror weight is written instead as

    q ell_0/[1+bq(1-s)ell_0],                              (M11)

with a b-independent future leverage. Its complete fraction integral is `b^(-1)log(1+bq ell_0)`, and its mark integral is proportional to `b^(a-1)ell_0^a`. The same proof gives a bound with a fixed structural constant depending on b (one possible upper prefactor for `b<=1` is `C b^(a/2-1)`). Formula M10, however, is stated for the literal P14 normalization M1; M11 is not silently substituted for it.

The original source assumptions, positive-time box/floor order, and actual row/history remain unchanged. This source-only lemma does not use the stronger original-profile delayed martingale from the root's direct-risk theorem. Conversely it does not supply that theorem's sharper native wrong-feature estimate. Its role is precisely to make coherent-feature replacement legal under the positive-principal mirror carrier, including all q and both fraction endpoints.

The remaining task is the signed physical rectangle and a quantitative native history-risk/coarse-face comparison on the SAME observer. Neither a generic future-conditioned source inequality nor an auxiliary Gaussian-copy cancellation is asserted here.
