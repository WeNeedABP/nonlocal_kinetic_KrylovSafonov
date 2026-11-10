# Weighted actual jump energy and the full changed-field drift

Date: 2026-11-10 UTC. Author: `/root/repository_recovery`.
Abbreviation: **WJD**. Status: auxiliary continuation of WNC; independent
audit requested. This pays the remaining changed-law terms of the clipped
field's semimartingale on the HST descendant occupation. It does not pay the
spatial posterior transport current.

WNC carefully retains the OLD curvature and compensator clocks on the changed
paths. Two additional observations pay the actual new jump bracket and drift:
the optional clipped jump sum is one law-independent path functional with a
native second moment, and the ground-state drift admits a whole-tail Hellinger
bound whose incoming weight cancels exactly in the path density.

## 1. Fixed notation and the precise old versus new distinction

Use exactly WNC's original CPB law, fixed physical strip `[0,T]`, original
exit tau, stopped clipped field

    F_t=f(t cap tau,Z_(t cap tau)),       f=clip_[0,1] W,
    F=F_0+M^old+B^old,

and immutable initial tag. All true receiving values and the original exit
jump are retained. The old row is increment-even and stable-comparable.
Every classical estimate is first proved before removing its specified
approximation and exit errors.

For CAC's scale R, write

    g_R(v)=R^(-sigma) g(v/R),
    r_R(v)=R^(-d) r(v/R),
    a_R=a_*R^(-sigma),       eta_R=r_R g_R/a_R,
    lambda_hi=a_*R^2,       lambda_lo=a_R,
    A_R=(R^(2+sigma))^(K_R),       K_R=ceil(2lambda_hi T).
                                                               (WJD1)

The designated OLD marked channel is `g_R(v)r_R(y)dy`; its old rate is
`kappa_R(v)=g_R(v)`. After the ground-state change it has constant rate a_R
and receiver eta_R. CAC accelerates it to lambda_hi until its K_R-th actual
event, then restores lambda_lo. Let lambda_t denote that actual capped
intensity. Every other marked physical channel is retained.

The full ground-state row is `q^g(v,w)=q(v,w)g_R(v+w)/g_R(v)`. The full
capped row adds the nonnegative reset channel
`(lambda_t-a_R)eta_R(y)dy` to that row. This description may use the
augmented capped count; no phase-only Markov closure is assumed.

Use the SAME HST weight

    L_h(t)=exp(-t/h)
             +sum_(0<S<=t) exp(-(t-S)/h)/(h lambda_S),
    0<h<=1.                                                  (WJD2)

The source comparison is on P_cap, where `E_cap L_h(t)=1`. WNC gives

    E_cap(sup_(t<=T)L_h(t))^2 <= C_T h^(-2),
    E_old (W_T^work)^2 <= C_T D,
    E_cap int_0^(T cap tau) L_h Gamma_q f dt
                          <= epsilon,
    E_cap int_0^T L_h(t-) |dB_t^old| <= epsilon,
    epsilon=C_T h^(-1) sqrt(A_R D).                         (WJD3)

Constants absorb the bounded fast-weight density of FCD/CAC. `Gamma_q f`
and `B^old` in WJD3 are the original quantities. The new quantities below
are identified separately by actual compensation and change of measure.

## 2. The optional jump sum has a native second moment

Let

    J_T=sum_(0<t<=T)(Delta F_t)^2,
    Q_T=int_0^(T cap tau) Gamma_q f(t,Z_t)dt.                (WJD4)

The native velocity process has no continuous martingale part, so J is the
full optional bracket of the clipped field's martingale, independently of
which equivalent law is used. The compensated sum `J-Q` is an old-law
martingale. Since `|Delta F|<=1`,

    E_old|J_T-Q_T|^2
       =E_old sum_(0<t<=T)(Delta F_t)^4
       <=E_old J_T <= C_T D.                               (WJD5)

The first identity follows by localization and the compensated-jump
isometry; its finite right side supplies the true L2 martingale. WNC9
already proved `E_old Q_T^2<=C_T D` using the bounded square identity
for `F-I`. Therefore

    E_old J_T^2 <= C_T D.                                  (WJD6)

This uses no second moment of the raw unbounded field's optional bracket.
The bounded CLIPPED jump is essential to WJD5.

CAC's full path density is bounded by `C_T A_R`. J_T is one specified path
functional, including the original exit jump, so

    E_cap J_T^2 <= C_T A_R D.

Together with the actual maximal weight bound WJD3, Cauchy--Schwarz gives

    E_cap sum_(0<t<=T) L_h(t-)(Delta F_t)^2 <= epsilon.

Now compensate this nonnegative jump sum under the ACTUAL capped law:

    E_cap int_0^(T cap tau) L_h(t) Gamma_cap f(t,Z_t)dt
                                      <= epsilon.          (WJD7)

Here Gamma_cap is the full new receiving square, including every
ground-state-transformed physical channel and the accelerated designated
reset. The predictable left weight is required in the jump sum; it agrees
with L_h at Lebesgue-almost every integration time in WJD7.

The unweighted first-moment version also gives directly
`E_cap int Gamma_cap f <= C_T A_R D`. It is a sharper valid bound than
CAC9's separate row-domination estimate with its extra factor c_R; that
earlier upper bound remains correct.

## 3. A whole-tail Hellinger rate for the ground-state change

For one old state define

    rho_g(v,w)=g_R(v+w)/g_R(v),
    H_g(v)=int q(v,w) (rho_g-1)^2/(rho_g+1) nu(dw).
                                                               (WJD8)

All actual time/space arguments of q are retained and suppressed here.
The cross drift in the ground-state generator is

    C_g f=Gamma_q(g_R,f)/g_R
         =int q(v,w)(rho_g-1) Delta_w f nu(dw).

Pointwise Cauchy--Schwarz gives

    |C_g f|
       <=sqrt[(Gamma_q f+Gamma_(q^g) f) H_g].              (WJD9)

This retains the complete large-mark contribution. In contrast, a
Cauchy--Schwarz bound using only the new row would introduce a reciprocal
weight whose tail need not be integrable. The sum of the old and new rows
in WJD9 avoids that false tail premise.

The elementary scalar inequality
`(a-b)^2/(a+b)<=2(sqrt(a)-sqrt(b))^2`, for a,b>0, implies

    g_R(v) H_g(v) <=2 Gamma_q(sqrt(g_R))(v)
                               <=C R^(-2sigma).            (WJD10)

For the last inequality, scale w=Rz. The amplitude of sqrt(g_R) contributes
`R^(-sigma)`, and the stable measure contributes another `R^(-sigma)`.
The fixed smooth bounded function sqrt(g) has
`|Delta_z sqrt(g)|<=C min(|z|,1)` uniformly in its center. The integral
of `min(|z|^2,1)nu(dz)` is finite for every `0<sigma<2`. Thus WJD10
uses only the old stable upper bound and works in every dimension/order
of the target. It does not discard large marks or assume an original
absolute first velocity moment.

## 4. Endpoint cancellation still works with the actual shot weight

The finite-prefix full path density from the OLD law to P_cap is

    D_t^cap=[g_R(V_t)/(R^(-sigma)a_0(R))]
              exp[-int_0^t V_pot,R ds] C_t^cap,
    C_t^cap<=A_R,       a_0(R)>=a_0(1)>0,
    V_pot,R>=-C R^(-sigma).                               (WJD11)

This is the exact FCD/CAC density, including its original product-start
normalizer. All factors multiply the same actual path.

It remains to control L_h when the SAME functional is evaluated under the
old law; it does not have mean one there. Its old marked rate is kappa_R,
and

    kappa_R(v)/lambda_t
       <= ||g||_infinity/a_*

on every path, both before and after the cap. Thus the elementary
compensator identity for WJD2 gives

    d/dt E_old L_h(t)
       =-E_old L_h(t)/h
           +E_old[kappa_R(V_t)/lambda_t]/h,
    sup_(t<=T) E_old L_h(t) <= C.                         (WJD12)

Only this first moment is needed; no independence from the physical
trajectory and no omission of postcap events is used.

Use the density at the actual integration time, retain its endpoint
`g_R(V_t)`, and apply WJD10--12. Tonelli gives

    E_cap int_0^T L_h(t)H_g(t,Z_t)dt
       <=C_T A_R R^sigma
              E_old int_0^T L_h(t)g_R(V_t)H_g(t,Z_t)dt
       <=C_T A_R R^(-sigma).                              (WJD13)

The original exit indicator could be kept throughout and would only reduce
this nonnegative bound. No higher velocity moment is hidden in WJD13.

Because the capped row contains the full q^g row,
`Gamma_(q^g) f<=Gamma_cap f`. Cauchy--Schwarz in probability and time,
with weight L_h, now combines WJD3, WJD7, WJD9 and WJD13:

    E_cap int_0^(T cap tau) L_h |C_g f|dt
       <=C_T sqrt[epsilon A_R R^(-sigma)]
       <=C_T h^(-1/2) A_R^(3/4) R^(-sigma/2) D^(1/4).
                                                               (WJD14)

This is the full compensated ground-state drift adjustment, not just its
small-mark part.

## 5. The accelerated reset drift is paid by its actual jump square

The remaining generator adjustment is

    C_acc f=(lambda_t-a_R)[P_(eta_R)f-f],
    0<=lambda_t-a_R<=lambda_hi.

Jensen under the true receiver and Cauchy--Schwarz in the actual weighted
time measure give

    E_cap int_0^(T cap tau) L_h |C_acc f|dt
      <=sqrt[E_cap int_0^T L_h(lambda_t-a_R)dt]
          sqrt[E_cap int_0^(T cap tau)
                    L_h(lambda_t-a_R)P_(eta_R)|Delta f|^2dt].

The first factor is at most `sqrt(lambda_hi T)`, since `E_cap L_h=1`.
The second is at most `sqrt(epsilon)` by WJD7, because this is a
nonnegative subchannel of the actual reset square. Therefore

    E_cap int_0^(T cap tau) L_h |C_acc f|dt
         <=C_T R sqrt(epsilon)
         <=C_T R h^(-1/2) A_R^(1/4) D^(1/4).               (WJD15)

After the cap the adjustment is zero, but postcap physical jumps remain
in Gamma_cap and in the weight. A small source field error was not
silently substituted for its receiving square.

## 6. The actual new clipped semimartingale package

The localized jump Girsanov formula on the common marked path space gives

    dB^cap=dB^old+1_(t<=tau)[C_g f+C_acc f]dt.             (WJD16)

Initial product tilting changes the initial distribution, not this drift
formula. No continuous-martingale correction is present in the native
jump law. The old clipping drift is already included in B^old. For a
nonsmooth clipped field the same formula follows directly from the bounded
semimartingale and its true jump values; no off-prior classical derivative
is needed. WJD14--15 prove the absolute integrability needed to remove
the localization.

Consequently the actual HST descendant occupation satisfies

    E_cap int_0^T L_h(t-) |dB_t^cap|
      <=epsilon+C_T h^(-1/2) D^(1/4)
              [A_R^(3/4)R^(-sigma/2)+A_R^(1/4)R],
    E_cap int_0^(T cap tau) L_h Gamma_cap f dt<=epsilon.
                                                               (WJD17)

These are the NEW drift and NEW full jump square, as distinct from WNC's
old-clock estimates. True exits remain stopped in the displayed work, and
WNC18 pays their separate weighted bounded-error contribution.

Choose `h=R^(-1/2)` and
`R(D)^2 log R(D)=o(log(1/D))` with `R(D)->infinity`. Since
`A_R=D^(-o(1))`, the old work and new bracket in WNC/WJD are
`D^(1/2-o(1))`, and the new drift variation in WJD17 is
`D^(1/4-o(1))`. All vanish. HST's uniform bounded spatial source/refit
also vanishes on this same family.

This is a genuine weighted native semimartingale package. It supplies
neither a uniform spatial derivative nor a strong occupation theorem.
The exact full-phase immigration source is still `mu R-nu_h`; it must not
be replaced by `mu-nu_h`. The spatial-only source has the separate HST
payment. Any copied current must keep its own observed source, mean-velocity
transport and coefficient covariance, with the original limiting order.

## Exact dependencies and next test

- WNC, `weighted_native_curvature_for_capped_seeded_source.md`,
  frozen `98ac52f400b5d354e44c762121dfd24f18c3ab16`, especially its old
  clipped predictable bracket square and actual maximal count weight.
- HST, `high_rate_seeded_reset_total_variation_and_uniform_source_refit.md`,
  frozen `4f6bd2a92baa18b9baa033985f7d40865440438a`, for the exact
  inverse-intensity functional and its own-law mean one.
- CAC, `capped_broad_source_acceleration_preserves_full_native_curvature.md`,
  frozen `f851e6d090107fb650ffa65b4e550c12bd28c709`, and FCD,
  `fixed_clock_dilated_source_and_fast_weight_diffusion.md`,
  frozen `f6bc228d23bce4e0fa99d8f04cefd983bed4ee21`, for the exact
  product source, endpoint density, postcap rate and count state.
- CPB, `../../2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  frozen `9c264371414cff9e6206dfe9c9abb6c36147c00d`, for the native
  original stopped field, full receiving values and prescribed limit order.

Next test: independently reconstruct the optional-jump second moment,
the two-row Hellinger inequality and its weighted endpoint cancellation.
Then insert WJD17 only into a complete same-law current whose spatial
transport and source terms are retained. No target theorem is claimed.
