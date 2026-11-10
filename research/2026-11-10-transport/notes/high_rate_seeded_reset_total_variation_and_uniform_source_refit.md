# High-rate seeded reset cohorts: uniform observation refit and source payment

Date: 2026-11-10 UTC. Author: `/root/repository_recovery`.
Abbreviation: **HST**. Status: auxiliary comparison and capped-source
interface; independent audit requested. The full spatial transport and
actual occupation trace remain open.

SRC's exact shot-weight variance has a different use when the actual reset
rate tends to infinity. The whole tagged descendant population then approaches
the same actual law in total variation, uniformly after every common observation
channel. A bounded Brier source pairing can be paid without SRC's exponential
seed factor. An inverse-intensity version keeps this statement valid under
CAC's actual cap; the exponentially rare postcap trajectories are included.

The general high-count variance mechanism is already present in CSM. The new
interface here is its use for SRC's exponential descendant cohort, the exact
all-observation posterior refit, and the capped broad-source law. No new
spatial smoothing theorem or total-variation comparison with the instantaneous
product source is claimed.

## 1. Actual path law, predictable intensity and exact positive weight

Fix one actual probability law on a physical interval `[0,T]`, with immutable
initial bit `I`, continuous position `X`, cadlag velocity `V`, and `X'=V`.
Keep every later physical jump. There is a designated genuine reset count `N`
whose compensator, in the full filtration containing `I`, is

    lambda_t dt,       0 < lambda_t < infinity.                 (HST1)

Its receiving kernel preserves the position and the bit. It may update an
auxiliary state, such as CAC's capped count. For the formulas below assume
`E int_0^T (lambda_t + lambda_t^(-1))dt < infinity`; a bounded positive
intensity for each fixed experiment suffices. All actual constant-rate and
capped FCD experiments satisfy this hypothesis. The displayed moment
identities can also be obtained by localization and monotone convergence
whenever their right sides are finite.

For one deterministic `h>0`, constant across this experiment, put

    L_h(t)=exp(-t/h)
          +sum_(0<S<=t) exp(-(t-S)/h)/(h lambda_S),
    nu_h(t)=E[L_h(t) delta_(Z_t,I)],
    mu_t=Law(Z_t,I).                                         (HST2)

Here `lambda_S` means the predictable intensity immediately before the reset.
`Z` may retain the entire state needed for Markov continuation, including
the capped count and the original observed birth coordinate. This is a weight
on the actual full paths, rather than a replacement continuation.

If `M=N-int lambda ds`, then exactly

    d(L_h-1)=-(L_h-1)dt/h+dM_t/(h lambda_t),
    L_h(0)=1.                                                (HST3)

Consequently `E[L_h(t)|F_0]=1`: in particular every color and every initial
birth fiber retains its original mass. The weight is positive and has the
componentwise seed floor

    nu_(h,i)(t) >= exp(-t/h) mu_i(t).                          (HST4)

Solving HST3 and using the compensated-count isometry gives the exact variance

    v_h(t):=E|L_h(t)-1|^2
      =h^(-2) int_0^t exp[-2(t-s)/h] E[lambda_s^(-1)]ds.
                                                              (HST5)

This does not require independence of the count from the state, coefficient,
tag or decoder. For constant rate `lambda=a`, it reduces to SRC3:

    v_h(t)=(1-exp(-2t/h))/(2ah).                              (HST6)

For a homogeneous finite cohort, apply these statements after conditioning
and normalization on its initial fiber, then multiply by that fiber's mass.
No small color or birth-fiber mass is divided out in the final integrated
formulas.

## 2. Full tagged total variation and chi-square comparison

At each time, let `K` be any one common Markov observation kernel applied to
`(Z_t,I)` without changing the tag. It may depend on the experimental
parameters and on time. Define the colored observed measures

    P_i=K mu_i,       Q_i=K nu_(h,i),
    P=P_0+P_1,       Q=Q_0+Q_1.                              (HST7)

The original observed birth coordinate is kept if it is part of the prior.
The channel may be an independent copy at any radius, including the identity
channel. No positive observation floor is needed for the following estimate.

On a joint actual path/observation realization,

    dQ_i/dP_i=E[L_h(t)|O,I=i].

Conditional Jensen and Cauchy--Schwarz therefore give

    chi^2(Q|P):=sum_i int (dQ_i/dP_i-1)^2 dP_i <= v_h(t),
    ||Q-P||_1:=sum_i |Q_i-P_i|(observation space)
                                              <= sqrt(v_h(t)). (HST8)

The second line uses the sum norm, twice the usual supremum-over-events
total variation for equal-mass probability measures. HST4 also gives
`Q_i>=exp(-t/h)P_i`. Thus all source posterior values below are legal
`P`-almost everywhere; the small seed is not used as a quantitative inverse
factor.

The uniformity in HST8 is over the complete family of common channels. It
includes varying copy radii and arbitrary bounded Borel observation tests.
It does not compare `mu_t` with the literal reset product `m_t tensor r`.

## 3. Exact Brier posterior refit, with a quadratic variance bound

Write `b=dP_1/dP`, `B=dQ_1/dQ`, and

    r(P)=inf_g sum_i int (i-g)^2 dP_i
        =int b(1-b)dP,
    F(P,Q)=int|b-B|^2dP.                                   (HST9)

Choose any bounded `[0,1]` versions of the posteriors, using HST4 to identify
`B` on the source prior. Then

    |r(P)-r(Q)| <= ||P-Q||_1 <= sqrt(v_h(t)),
    F(P,Q) <= 4 chi^2(Q|P) <= 4v_h(t).                      (HST10)

For completeness, let `ell_g(i,o)=(i-g(o))^2`. Brier optimality and the
least-squares identity imply

    F(P,Q)=P(ell_B-ell_b)
         <=(P-Q)(ell_B-ell_b).

The pointwise estimate
`|ell_B-ell_b|<=2|B-b|`, followed by Cauchy--Schwarz with respect to the
colored measure `P_i`, gives

    F(P,Q)<=2 sqrt[chi^2(Q|P)] sqrt[F(P,Q)].

This proves the second bound in HST10, including the case `F=0`. The first
bound follows by using each optimal decoder as a bounded competitor under
the other measure. No density smoothness and no posterior derivative enter.

## 4. The actual spatial source and its uniform copied pairing

Let `m_i=pi_x mu_i`, `n_(h,i)=pi_x nu_(h,i)`, and
`G_(h,i)=E[L_h V_t 1_(I=i) delta_(X_t)]` when the flux is integrable.
The product rule for `L_h psi(X_t)` gives

    partial_t n_(h,i)+div_x G_(h,i)
                       =(m_i-n_(h,i))/h.                    (HST11)

Indeed `X` is continuous at resets. The reset contribution of `dL_h` has
compensator `lambda_t/(h lambda_t)=1/h`, and its spatial receiving value is
the same `psi(X_t)`. All other physical motion remains in the weighted flux.
FGT/FCD's higher moments and HST5 make this flux finite at each fixed
experiment by Cauchy--Schwarz.

On a Markov augmentation the complete phase equation instead has source
`(mu_t R_t-nu_h)/h`, where `R_t` is the genuine reset kernel, including the
postreset cap count. Thus it would be wrong to identify its unaugmented
phase source with `mu_t` or silently forget the updated count. Only the
spatial projection in HST11 is unchanged by the reset.

Now let `K` be a **spatial-only** observation kernel, possibly varying with
physical time or with a deterministic copy characteristic, and put
`P_i=K m_i`, `Q_i=K n_(h,i)`. Its source direction is exactly `(P-Q)/h`.
The homogeneous Brier perspective has directional derivative

    S_h^K(t)=h^(-1)sum_i int (i-B)^2(dP_i-dQ_i)
            =[r(P)-r(Q)+F(P,Q)]/h.                         (HST12)

This is just the source component of the current. A derivative of the copy
kernel and the physical transport terms have not been included or discarded.
Since `0<=ell_B<=1`, HST8--10 imply uniformly in `K`

    |S_h^K(t)| <= h^(-1)sqrt(v_h(t)),
    F(P,Q)/h <= 4v_h(t)/h.                                 (HST13)

There is also a useful native-risk refinement. Since `ell_B^2<=ell_B`,
Cauchy--Schwarz with respect to the colored source prior gives

    |S_h^K(t)| <= h^(-1)sqrt[v_h(t)(r(P)+F(P,Q))]
               <= h^(-1){sqrt[v_h(t)r(P)]+2v_h(t)}.          (HST14)

For `v_h(t)<=vbar` and `epsilon_K=int_0^T r(P(t))dt`, this yields

    int_0^T |S_h^K(t)|dt
        <= h^(-1){sqrt(T vbar epsilon_K)+2T vbar},
    int_0^T F(P,Q)dt/h <= 4T vbar/h.                       (HST15)

HST13 does not need a fine-risk premise and works uniformly through any
family of spatial copy radii. HST14--15 improve it where that risk is small.
A ballistic observation `X+tau V` does not preserve the source: its reset
image is `X+tau V_new`. HST8--10 still compare its two ordinary populations,
but HST11--15 cannot be assigned to its birth source without a new calculation.

## 5. High-rate diagonals and the full capped broad-source law

For an actual constant reset rate `a_n` and `h_n->0`, HST6 and HST13 give

    sup_(t,K) ||Q-P||_1 <= (2a_n h_n)^(-1/2),
    sup_K int_0^T |S_(h_n)^K|dt <= C_T(a_n h_n^3)^(-1/2),
    sup_K int_0^T F(P,Q)dt/h_n <= C_T/(a_n h_n^2).           (HST16)

In particular `a_n h_n^3->infinity` pays both source and refit uniformly
after every spatial-only copy. Equivalently, `h_n=a_n^(-theta)` works for
`0<theta<1/3`. This needs no `exp(T/h_n)` seed penalty.

CAC has actual predictable intensity

    lambda_t=lambda_hi=a_*R^2       before S_(K_R),
    lambda_t=lambda_lo=a_*R^(-sigma) after S_(K_R),
    P(S_(K_R)<=T)<=exp(-c_T R^2).                            (HST17)

Use HST2 with this actual intensity, including the rare postcap resets.
The inverse rate obeys

    E[lambda_t^(-1)]
       <= a_*^(-1)[R^(-2)+R^sigma exp(-c_T R^2)],
    v_h(t) <= C h^(-1)[R^(-2)+R^sigma exp(-c_T R^2)].        (HST18)

The small postcap rate therefore creates an exponentially negligible
second-moment term, not an omitted exceptional path. No assertion that
the capped count stays Poisson after the cap is used.

Choose `h=R^(-gamma)`, with `0<gamma<2/3`. Then, up to exponentially
small terms,

    sup_(t,K) ||Q-P||_1 <= C R^(-1+gamma/2),
    sup_K int_0^T |S_h^K|dt <= C_T R^(-1+3gamma/2) -> 0,
    sup_K int_0^T F(P,Q)dt/h <= C_T R^(-2+2gamma) -> 0.       (HST19)

For example `gamma=1/2` gives the powers `R^(-3/4)`, `R^(-1/4)` and
`R^(-1)`, respectively. CAC's separate slow choice
`R(D)^2 log R(D)=o(log(1/D))` retains the native full curvature package.
HST19 coexists with it and imposes no lower cutoff on the spatial copy.
If a copied native-risk rate is separately available, HST15 allows a
larger range of ages; that improvement is conditional on its exact rate.

## 6. What this comparison does and does not resolve

The compared measures are the **same actual law** and a positive mixture of
its **actual reset descendants**, retaining every later physical jump and
the capped state. It is now legitimate to refit any common observed posterior
between these two populations with the quantitative HST10 cost, and to pay
their spatial source contribution by HST19. The old fixed-rate SRC/SCF seed
loss is unnecessary on this high-rate branch.

No estimate here compares the actual law to the instantaneous product source
`m tensor r`, to free flight, or to Brownian occupation in total variation.
The descendant mixture has many later resets in the regime `a_n h_n>>1`.
It cannot be treated as a positive-age continuation retaining the direction
of its first receiver. In the elementary reset-only model, a centered velocity
test has semigroup factor `exp(-a_n u)`; its exponential age average is
`(1+a_n h_n)^(-1)`. Thus the same high-count regime suppresses this remembered
birth velocity. This calibration is an auxiliary example, not a process in
the full stable target class.

The archived recent-reset trace takes `h->0` for one fixed law and seeks a
Palm product limit. HST's useful diagonal instead changes the law while
`a_n h_n->infinity`. It does not commute those limits or identify a bounded
Borel singular-normal test at its literal birth value. RMG/BTT's source-normal
trace and FCD's actual spatial uniform integrability remain open.

Nor does a uniform bounded source pairing pay an unbounded spatial copy
score. The mean-velocity term SCF16 and the surviving ballistic original-row
covariance are outside HST12. A proposed closing identity must retain those
terms, its coarse/fine faces, the actual native law and the prescribed
classical/exit limit order.

CAC's unbounded curvature budget is asserted on its actual base law `mu`.
HST's total-variation comparison does not automatically transfer that budget
to the weighted descendant population `nu_h`. A current needing such a
weighted curvature estimate must prove it separately, for example from a
paid second moment and the exact weight. HST transfers bounded risks and
their source pairing only.

## 7. Exact source map and next action

Sources inspected for this derivation and its scope check:

- SRC, `seeded_constant_reset_physical_refit_and_source_cancellation.md`,
  blob `0902b10295b966c4f4f785e91f00b5370c97144e`; its matching audit is
  `../audits/transport_audit_seeded_reset_refit_and_source_cancellation.md`,
  blob `b0fdfc2b20200ad30d8a50af37efdb2cf8714fac`.
- SCF, `seeded_source_copied_refit_slow_age_and_remaining_transport.md`,
  blob `f7a6b462c9564c8b0380d8ed564c6c55aae382d7`, and root's joint audit,
  blob `9f8af6b52c76020c67495b8534e8c2d90d712140`.
- CAC, `capped_broad_source_acceleration_preserves_full_native_curvature.md`,
  frozen candidate `f851e6d090107fb650ffa65b4e550c12bd28c709`; its audit is
  separate. HST17 is the precise capped-law input used here, and HST18
  rederives its inverse-intensity consequence.
- CSM, `../../2026-11-08-endpoint-communication/notes/concentrated_source_clock_and_diagonal_martingale_budget.md`,
  blob `7717f2a3c6eceb558ab9cb944bb9f0fde8661a57`, read for prior-art scope.
  Its positive diagonal martingale has the same general high-count variance
  principle; HST does not claim that principle as new. CSM's compact genuine
  receiver width/rate tradeoff is not removed on its original even law.
- The archived recent-reset projected trace criterion,
  `../../legacy-root/notes/2026-10-27a/recent_reset_projected_trace_criterion_20261027a.md`,
  blob `38ae4a4f8b96326663c822f1762f76c40f240730`, and the fast-reset trace
  resolution criterion, blob `6fa58fc0b599721af70d623cb091d6d065976a6b`.
  They distinguish actual occupation from smoothed overlap and from weak
  Palm convergence. HST is not a proof of their trace premises.

Next executable action: independently check HST3--15 and the capped-intensity
application, then insert its paid **spatial-only source** into a complete
same-law current that still retains its mean-velocity transport. Any attempt
to use it for literal birth directions must separately prove the missing
product-source-to-descendant Borel trace.
