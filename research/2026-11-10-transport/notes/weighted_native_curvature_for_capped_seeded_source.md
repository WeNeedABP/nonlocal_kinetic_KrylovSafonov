# The capped seeded cohort retains the full native curvature work

Date: 2026-11-10 UTC. Author: `/root/repository_recovery`.
Abbreviation: **WNC**. Status: auxiliary weighted-work theorem; independent
audit requested. Root proposed the second-moment/count-maximal argument;
the complete reconstruction below keeps the original stopped clocks and
every postcap reset.

HST explicitly did not transfer an unbounded curvature functional by total
variation. The stronger CPB second moments do supply that transfer through
a separate Cauchy--Schwarz argument. The native clipping-clock second-moment
mechanism is already present in CSM; the present application is to CAC's
bounded-density law and HST's actual inverse-intensity descendant weight.

## 1. Exact original stopped field and native second-moment inputs

Fix one finite physical strip `[0,T]` with the original future buffer.
Work first at a fixed classical prelimit. Under the original common folded
law, with increment-even row `q` between the positive structural bounds,
let

    W_t = W(t cap tau,Z_(t cap tau)) = W_0+M_t+B_t,
    F_t = clip_[0,1](W_t) = F_0+M_t^F+B_t^F,
    I in {0,1}.                                               (WNC1)

`tau` is the ORIGINAL first exit, including its actual overshooting state.
The old law is continued conservatively afterward, but W and F in WNC1
stay stopped. Let

    O=sup_(t<=T) dist(W_t,[0,1]),
    A_W(t,z)=int |delta_w^2 W(t,z)| nu(dw),
    H_W=int_0^(T cap tau) A_W(t,Z_t)dt.

The CPB package, with all source/cutoff/exit errors included in `0<D<=1`,
gives

    E H_W^2 + E TV(B)^2 + E O^2 <= C_T D,
    E[M]_T <= C_T D,
    sup_(t<=T) E|F_t-I| <= C_T D,
    E[M^F]_T <= C_T D,
    |T W|+|L_q W| <= h_j+C A_W  before tau,
    T h_j <= C_T D.                                         (WNC2)

Here `[M]` denotes the full optional bracket. CPB6/10 give the first
line through the increasing raw curvature clock K; CPB9 controls the
original raw drift pathwise; CPB7 retains the overshoot square. The raw
bracket and clipped bracket bounds are the actual full-jump bounds of
CPB11's proof. No second moment of `[M]_T` is assumed.

All formulas below concern these specified path functionals. After changing
law, B or the clipping compensators from the old law are not automatically
the new field's predictable drift or compensators.

## 2. Convex clipping clocks have the required second moments

Put `p_0(u)=u^-`, `p_1(u)=(u-1)^+`. The stopped convex Tanaka formula
under the old law is

    p_k(W_t)=p_k(W_0)+M_t^(k)
               +int_0^t p'_k(W_(s-))dB_s+C_k(t),           (WNC3)

where `C_k` is the nonnegative predictable convexity compensator, including
any nonnegative continuous local-time term. Its jump compensator uses every
true receiving value, including the jump causing tau. A consistent bounded
subderivative is chosen at each corner.

Because `p_k` is one-Lipschitz, its martingale jump squares and continuous
quadratic variation are bounded by those of M. Localization followed by
the WNC2 bracket bound gives

    E|M_T^(k)|^2 <= E[M]_T <= C_T D.

Both `p_k(W_T)` and `p_k(W_0)` are bounded by O, and `|p'_k|<=1`.
Solving WNC3 for `C_k(T)` therefore gives

    E[C_0(T)^2+C_1(T)^2] <= C_T D,
    TV(B^F) <= TV(B)+C_0(T)+C_1(T),
    E TV(B^F)^2 <= C_T D.                                 (WNC4)

This is the same second-moment clipping calculation used in CSM3. It does
not need a uniform classical derivative bound or a fourth moment of the
raw martingale.

Let `f(t,z)=clip_[0,1] W(t,z)`. For each paired mark, the exact second
difference formula is

    delta_w^2 f
      =[1+p'_0(W)-p'_1(W)] delta_w^2 W+R_(0,w)-R_(1,w),
    0<=1+p'_0(W)-p'_1(W)<=1,       R_(k,w)>=0.               (WNC5)

The `R_(k,w)` are the sums of the two convex jump remainders at w and -w.
Increment evenness and the old lower row bound imply, pathwise on the
stopped occupation,

    int_0^(T cap tau) int R_(k,w) nu(dw)dt <= C C_k(T).

Any continuous local-time contribution only enlarges C_k. Hence

    H_f:=int_0^(T cap tau) int |delta_w^2 f|nu(dw)dt
              <= H_W+C[C_0(T)+C_1(T)],
    E H_f^2 <= C_T D.                                      (WNC6)

In particular every receiving tail remains in the CLIPPED absolute
curvature. Small live overshoot has not been used to guess a receiving
overshoot.

## 3. The old clipped predictable jump clock also has a second moment

This useful addition follows from boundedness of the clipped field. Write
`G=F-I`, so `|G|<=1`, and let Q be the predictable full bracket of `M^F`.
For the present pure-jump law,

    Q_T=int_0^(T cap tau) Gamma_q f(t,Z_t)dt,
    Gamma_q f=int |f(t,x,v+w)-f(t,x,v)|^2 q nu(dw).          (WNC7)

The jump exiting the original box is included. The same argument permits
a continuous bracket if one is present in a stated extension.

The square formula, with its martingale part denoted by N, reads

    G_T^2=G_0^2+N_T+2 int_0^T G_(s-)dB_s^F+Q_T.           (WNC8)

On the interval `F in [0,1]`, each function `(F-I)^2` is two-Lipschitz.
Thus the full bracket of N is bounded in expectation by `4E[M^F]_T`.
Since `G^4<=|G|`, WNC2 and WNC4 imply after solving WNC8 for Q_T

    E Q_T^2 <= C_T D.                                     (WNC9)

No fourth moment of `B^F` is required: its variation appears linearly in
WNC8 and its SECOND moment was paid in WNC4. All martingale identities
may first be stopped at bounded localization levels; their bracket bounds
then yield the true square-integrable martingales used above.

Combining these estimates, the following NONNEGATIVE original-clock
functional has a second moment bounded by `C_T D`:

    W_T^work=H_W+H_f+Q_T+TV(B^F)
       +int_0^(T cap tau)(|T W|+|L_q W|)(t,Z_t)dt,
    E_old (W_T^work)^2 <= C_T D.                           (WNC10)

The stopped pointwise identity gives `|T f|<=|T W|` wherever the clipped
transport derivative is defined; the absolute raw transport work in WNC10
is the uniform bound needed here. No derivative is assigned to the later
continuous native limit.

## 4. CAC transfers this square as an exact full-path functional

Use CAC's broad-source parameter R on the same fixed physical strip. Its
fast-ground-state change followed by capped acceleration has path density

    dP_cap/dP_old <= C_T A_R,
    A_R=c_R^(K_R),       c_R=R^(2+sigma),
    K_R=ceil(2a_*R^2 T),       log A_R<=C_T R^2 log R.       (WNC11)

The initial product normalization is the one in FCD/CAC. This is exactly
CAC4, so it applies to the square of WNC10 without assuming any new moment
under the original law. Therefore

    E_cap (W_T^work)^2 <= C_T A_R D.                       (WNC12)

The original exit tau and its true overshoot are the same path events and
values in this formula. The acceleration cap is not renamed as an exit.
WNC12 does not identify the old decomposition WNC1 with the new one.

## 5. A maximal second moment for the actual inverse-intensity weight

Let `S_K` be CAC's cap time. Its actual reset intensity is

    lambda_hi=a_*R^2 before S_K,
    lambda_lo=a_*R^(-sigma) after S_K,
    P_cap(S_K<=T)<=exp(-c_T R^2).                           (WNC13)

Use HST's positive weight on this SAME law,

    L_h(t)=exp(-t/h)
             +sum_(0<S<=t) exp(-(t-S)/h)/(h lambda_S),
    0<h<=1.                                               (WNC14)

Let `N_post=(N_T-K_R)_+` count every actual reset after the cap. Dropping
only the exponential factors in WNC14 yields the pathwise bound

    sup_(t<=T)L_h(t)
       <=1+K_R/(h lambda_hi)+N_post/(h lambda_lo).          (WNC15)

Since `K_R/lambda_hi<=C_T` for large R, the pre-cap term is bounded by
`C_T/h`. After the cap, the marked intensity is again the deterministic
constant lambda_lo. Conditional at `S_K`, the compensated counting
martingale and its square identity give

    E[N_post^2 | F_(S_K)]
       =lambda_lo(T-S_K)+lambda_lo^2(T-S_K)^2

on `{S_K<=T}`. This can equivalently be read from the conditional Poisson
law of that marked clock. No independence of its physical coefficients
or later velocity path is asserted. Consequently

    E_cap[(N_post/lambda_lo)^2]
       <=[T/lambda_lo+T^2] P_cap(S_K<=T)
       <=C_T(1+R^sigma) exp(-c_T R^2).

Using WNC15, and increasing the constant to include a fixed initial range
of R, proves

    E_cap [sup_(t<=T)L_h(t)]^2 <= C_T h^(-2).              (WNC16)

The rare low-rate postcap events are therefore retained even in the
maximal second moment. Merely replacing lambda by lambda_hi after the
cap would give the wrong weight and is not used.

## 6. The weighted stopped native work is now paid

For any nonnegative original work density `a_t` whose integral is one of
the terms of WNC10,

    int_0^(T cap tau) L_h(t)a_tdt
          <=[sup_(t<=T)L_h(t)] W_T^work.

The same bound applies to the continuous original variation clock of
`B^F`, with the predictable weight at its integration time. Cauchy--Schwarz
ON THE ACTUAL CAPPED LAW, WNC12 and WNC16 give

    E_cap int_0^(T cap tau) L_h(t)
       [A_W+A_f+Gamma_q f+|T W|+|L_q W|](t,Z_t)dt
       +E_cap int_0^T L_h(t-) |dB_t^F|
                 <= C_T h^(-1) sqrt(A_R D).               (WNC17)

The sum is bounded by a fixed multiple of the same nonnegative work
functional, so the displayed constant absorbs that fixed multiplicity.
This is a bound on the actual HST descendant occupation before the ORIGINAL
exit, with its stopped variation clock. No old/weighted/copied posterior
has been silently identified.

If the original exit probability is at most `C_T D`, its weighted error
is separately controlled by

    E_cap [sup_(t<=T)L_h(t) 1_(tau<=T)]
                      <= C_T h^(-1) sqrt(A_R D).           (WNC18)

The same inequality pays a bounded field discrepancy after that exit.
Any actual raw overshoot work remains in WNC10 rather than being replaced
by a clipped boundary value.

In particular, with HST's compatible choice `h=R^(-1/2)` and

    R(D)->infinity,       R(D)^2 log R(D)=o(log(1/D)),       (WNC19)

one has `A_R=D^(-o(1))` and the WNC17--18 bound is `D^(1/2-o(1))->0`.
At the same time HST19 pays the complete bounded spatial source/refit
uniformly over common spatial copy radii. The two estimates concern
different terms on one explicitly specified family and are compatible.

## 7. Scope and remaining obligations

What is proved is the weighted FULL original absolute velocity curvature,
the original raw transport/collision work, the old clipped jump clock, and
the old clipped variation clock on CAC/HST's actual stopped descendants.
The proof uses their genuine second moments and an actual count maximum;
it does not infer any unbounded-work transfer from total variation.

The generator of the capped law has additional ground-state and accelerated
reset terms. WNC17's `Gamma_q f`, `L_q W` and `B^F` are explicitly the OLD
quantities evaluated on the new paths. They are not automatically the full
new semimartingale bracket, collision term or drift. CAC separately
estimates the unweighted new terms. If a later weighted ledger needs those
terms, its receiving factors or compensated source calculation must still
be kept; WNC17 does not erase them.

The estimate supplies no uniform spatial derivative of the field, no
relative score for the actual spatial occupation and no product-source
Borel trace. It therefore does not by itself bound SCF16 or the original
even-row covariance in the ballistic ledger. Those remain the substantive
communication obligations.

The prescribed limit order is unchanged: fix alpha, R and h; derive the
classical identity with the real exit; remove the classical and cutoff
errors; then choose a slow native diagonal such as WNC19. No fixed-j
derivative norm enters the constants.

## Exact evidence and next action

- CPB, `../../2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`, read completely;
  WNC2 uses CPB6--12 with their original true-exit convention.
- CSM, `../../2026-11-08-endpoint-communication/notes/concentrated_source_clock_and_diagonal_martingale_budget.md`,
  blob `7717f2a3c6eceb558ab9cb944bb9f0fde8661a57`, read completely.
  Its Sections 2--3 already establish the native clipping-clock
  second-moment mechanism; WNC3--6 reconstruct it on the current CPB input.
- CFL, `clipped_native_curvature_and_direct_linear_spatial_fidelity.md`,
  blob `78b977763852b4f062973019e640907d09d831bd`, read completely, for
  the full clipped-curvature interface and true receiving values.
- CAC, `capped_broad_source_acceleration_preserves_full_native_curvature.md`,
  frozen source `f851e6d090107fb650ffa65b4e550c12bd28c709`, read completely;
  its bounded density, cap event and actual postcap intensity are the exact
  new-law inputs. Its independent audit is separate from this note.
- HST, `high_rate_seeded_reset_total_variation_and_uniform_source_refit.md`,
  frozen source `4f6bd2a92baa18b9baa033985f7d40865440438a`, for the actual
  inverse-intensity weight and the distinct bounded source/refit estimate.

Next executable action: independently audit the second-moment and capped
count calculation, then use WNC17 in a complete SAME-LAW spatial transport
identity, retaining every additional changed-generator term. A native
signed estimate, actual occupation theorem, or paid literal source trace
is still required for a closing argument.
