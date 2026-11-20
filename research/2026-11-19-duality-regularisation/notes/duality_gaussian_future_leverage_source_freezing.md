# Source-only feature freezing under a random full-phase Gaussian leverage

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: actual-history auxiliary estimate. It extends the source-only current-feature replacement to the pure Gaussian full-phase observer. It does not prove a positive communication face or absorb the Gaussian copy. It is distinct from the stronger native-profile direct-risk calculation in the root delayed-future-Gramian note.

## 1. Same source assumptions; no source conditioning on the future

Use the SAME actual marked history, bounded features `g_i`, coherent terminal square roots, and honest-past source/reverse-capacity assumptions L3–L7 of `challenge_logarithmic_clock_weighted_feature_freezing.md`, exact blob `7550048d9589a9076fed0208ce08f53d25b799b0`. Its complete proof was independently audited at `aa042de49ee2e576a0bf608cfbdf6e4816bd81f7`. Write

    dg_i=-c_src g_i dt+dA_i+dM_i,  0<=g_i<=1,
    A=A_0+A_1,  delta_A=E A(T+2h),
    B_i=sqrt(g_i).

The optional root-jump process is dominated in conditional expectation by the same positive source, as in L6. In particular `E A^p+E Q^p<=C_p delta_A` for every p>1 on the fixed horizon. These are original-law assertions, not assertions after revealing the future clock.

Let `a=sigma/2` be the stable clock index. Thus `1/a=2/sigma`. Fix `0<h<=min(1,T/4)`, `h<=r<=2h`, and a Gaussian amplitude `c>=1`. The complete-clock conditional terminal martingale is

    H_i^r(u)=E[B_i(t(u)+r)|operational past,complete clock].

The reference is the actual PRE-current value `B_i(t_j-)` at current mark `(t_j,q_j)`. This is a generic bounded-feature statement; no original native barrier martingale is required beyond the declared source assumptions.

## 2. Future Gramian and its maximal inverse tail

Put `D_r w=(rw,w)` and `M_r(x,v)=(x+rv,v)`. The strictly future heat Gramian in the forecast chart is

    G_(t,r)=int_(0,r] D_(r-s) D_(r-s)^T dS_(t+s).

Its inverse-sheared version is

    Sigma_(t,r)=int_(0,r] E_s E_s^T dS_(t+s),
    E_s w=(-sw,w),     G_(t,r)=M_r Sigma_(t,r) M_r^T.         (G1)

The observer has ACTUAL Gaussian covariance `2c G_(t,r)` plus the positive unspent-current term. For upper leverage estimates the latter can be discarded. With

    A_h=diag(h^(1+1/sigma) I_d,h^(1/sigma) I_d),

define the clock-only random variable

    K_h=1+sup_(0<=t<=T, h<=r<=2h)
                   ||A_h^T Sigma_(t,r)^(-1) A_h||.           (G2)

Then there are structural constants such that, for z>=1,

    P(K_h>z)<=C(2+T/h) exp[-c_0 z^(a/(1-a))].              (G3)

Here and below a smaller structural exponent constant may be used to include bounded z.

Proof: every `[t,t+r]` contains two subintervals of lengths comparable to h, one in `[t+h/8,t+h/4]` and the other in `[t+5h/8,t+3h/4]`. Each contains an aligned grid block of length h/64. The two normalized directions `(-s/h,1)` remain uniformly separated. For every vector, the sum of the minima of its squared linear evaluations on those two intervals bounds its squared norm below. Hence the normalized Gramian is bounded below by a structural multiple of `h^(-1/a)` times the smaller of the two clock masses. Taking the minimum over all grid blocks in `[0,T+2h]` gives a simultaneous lower bound for all t and r. There are `O(2+T/h)` blocks.

For a stable increment of length ell, its Laplace transform is `exp(-c ell lambda^a)`. Exponential Markov and optimization in lambda give

    P(S_ell<=x ell^(1/a))
                         <=exp[-c x^(-a/(1-a))].

The union bound proves G3. In particular the Gramian is positive definite almost surely and every fixed inverse moment is finite. This proof uses scalar clock masses and applies in every velocity dimension because the same two-by-two matrix is tensored with the identity.

If `L_h=1+log(2+T/h)` and `gamma=a/(1-a)`, G3 implies, for every chosen B>0, a constant C_B such that with `K_*=C_B L_h^(1/gamma)`,

    E[K_h^m 1_(K_h>K_*)]<=C_(B,m)(2+T/h)^(-B)             (G4)

for every fixed m. The coefficient C_B may be increased when m is fixed. No independence between the source and K_h is claimed.

## 3. The actual leverage is dominated by an honest deterministic carrier

On a current bridge the full-phase innovation map is `L=D_r`. Its Gaussian leverage, with the actual future covariance retained, satisfies

    ell_(t,r,c)<=C K_h/(c h^(1/a)).                         (G5)

Indeed `M_r^(-1)D_r=(0,I)^T` and G1–G2 give this inequality. The precise fraction-dependent leverage is no larger because the unspent-current covariance is positive.

The Gaussian history-current weight is

    k_(t,q,s,r,c)=min(1,q s ell_(t,q,s,r,c))/s.

Let

    omega_c(q,s)=min(1,C q s/(c h^(1/a)))/s,
    w_c(q)=int_0^1 omega_c(q,s)ds,
    Psi(x)=x for x<=1,  Psi(x)=1+log x for x>=1.             (G6)

Thus `w_c(q)=Psi(C q/(c h^(1/a)))`. Since `min(1,Kx)<=K min(1,x)` for K>=1, G5 gives the PATHWISE bound

    k_(t,q,s,r,c)<=K_h omega_c(q,s).                        (G7)

The deterministic carrier is dominated by a structural multiple of the logarithmic carrier in the audited source-freezing note. Its mark integral is exactly of order `c^(-a)/h`. The expected total TRUE weight at fixed r is bounded by

    E sum_(t_j<=T) int_0^1 k_(t_j,q_j,s,r,c)ds
                                      <=C c^(-a) T/h.       (G8)

For G8, apply the actual Poisson Palm identity and integrate q first, keeping the strictly future clock fixed. The result is a constant times the a-th power of its leverage. The one-point negative-moment estimate from G3's two-interval argument is uniform in t,r after scaling. The inserted current q does not enter the strictly future Gramian, so no independence of a native feature and the future is being used.

Also, if `W_1=sum_(t_j<=T) w_1(q_j)`, direct Poisson moments give

    ||W_1||_2<=C(2+T/h).                                  (G9)

All small and large marks are included: `Psi(x)=O(x)` at zero and grows logarithmically at infinity.

## 4. A good/bad clock split preserves the original source chronology

Complete-clock conditional Jensen is applied FIRST, exactly as in L15 of the input note. After averaging, the squared comparison is bounded by the actual post-to-future root increment and the actual pre/post root jump. Denote their deterministically weighted sum at fixed r by S_c(r). The honest optional source estimates L13–L14, together with `w_c<=C w_1`, give

    E S_c(r)<=C_p delta_A^(1/p) L_h^2
                                    +C c_src c^(-a)T.      (G10)

This invokes the original source only with the honest current-mark weight w_c. No event involving the future clock is inserted into that conditioning.

On `K_h<=K_*`, G7 permits a bound by `K_* S_c(r)`. On its complement, every squared root difference is bounded by a structural constant, so the contribution is at most `C K_h W_1`. Cauchy–Schwarz, G4 and G9 make its expectation at most `C(2+T/h)^(-2)` by choosing B sufficiently large. Therefore

    E sum_j int_0^1 k_(j,s,r,c)
              sum_i |H_i^r(j,s)-B_i(t_j-)|^2 ds
       <=C_p L_h^(1/gamma)
                    [delta_A^(1/p)L_h^2+c_src c^(-a)T]
                    +C(2+T/h)^(-2).                         (G11)

The bad-event estimate uses no small source factor; its superpolynomial clock probability is what pays it. The same proof works without the pre/post correction if the legal current-target conditional feature is the desired reference.

Apply Cauchy–Schwarz under the true weighted marked/fraction measure, using G8, and then integrate the lag band of length h. Since bounded roots satisfy `|H^2-B^2|<=2|H-B|`, this yields the source-only estimate

    int_h^(2h)dr E sum_j int_0^1 k_(j,s,r,c)
             sum_i |H_i^r(j,s)^2-g_i(t_j-)|ds
       <=C_p c^(-a/2) sqrt(T h)
            L_h^(1+(1-a)/(2a))
            [delta_A^(1/(2p))+sqrt(c_src T)+(2+T/h)^(-1)].
                                                                    (G12)

The right side is summable over dyadic h. It is also summable over increasing dyadic amplitudes c_j, uniformly in every finite amplitude list. Constants depend on the fixed horizon/source-potential bounds and structural data, not on h or c>=1.

Finite current-mark selections justify the sums. Nonnegative limits and common-channel L1 contraction give the full-mark statement on the unchanged actual law.

## 5. Bounded perspectives and the remaining-risk logarithm

Every common observation channel contracts the L1 comparison in G12. Both homogeneous Brier and its `E_2` variant have bounded first variations, so the same bound compares their risks. This holds for full-phase observations and for any further common channel; it is not an identification with an unobserved native spatial classifier.

The Gaussian history estimate additionally contains `Phi(R)=R log(eM/R)`. On a bounded mass range its modulus is

    |Phi(x)-Phi(y)|<=C |x-y| log(eC/|x-y|).

The total expected weighted band measure is at most `C c^(-a)T` by G8. Jensen therefore bounds the integrated logarithmic-risk difference by the corresponding concave modulus of the G12 error, truncated at that total mass. In particular it remains summable over dyadic h and over increasing dyadic c: only logarithmic factors are added to the geometric powers in G12. One may alternatively use the weaker square-root continuity modulus if no explicit logarithm is desired.

This proves the generic source-only transfer under the random full-phase future leverage. The root's delayed-profile argument, when its stronger original-profile martingale premises apply, can give a more precise direct native wrong-feature estimate. The present result does not use those stronger premises and does not claim that either estimate absorbs the genuine Gaussian copy or proves the positive communication face.
