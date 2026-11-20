# Reverse-time posterior martingales give maximal native colour purity

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **RPM34**.
Status: exact same-law maximal estimates for the RAW passive posterior, and a bounded-current deletion consequence. No analogous claim is made for an arbitrary noisy observer, native feature posterior, or non-Markov continuation.

Complete inputs read: RPR34, `duality_raw_posterior_energy_and_regression_tail.md`, exact **8b5104804d244ab94f9702aa14a9b06238b33dad**; GST34 **fc831c5ac8fd45a437d35f9509c3c75beb07c7dd**; UNW34 **aee5cd5dae00e0bbf3cce3dd8be775817bd58e06**; and TDP34 **301a78ee51cf9631920dd14fe1927989dab99e2d**. The proof below uses the actual frozen state-only Markov realization already established there.

## 1. Exact filtration identity

Fix a deterministic horizon T and the conservative common Markov phase process Z. Its finite-stage row was determined by a frozen deterministic marginal flow; after that choice it depends only on current time, phase and mark, not on the initial analysis label I. Let

    r_t(z)=P(I=1|Z_t=z),
    Q(t)=E[r_t(Z_t)(1-r_t(Z_t))],
    F_t^future=sigma(Z_u:t<=u<=T).                (P1)

The Markov property, with the same transition for both entrance cohorts, says that the conditional future path given Z_t is independent of I. Therefore

    E[I|F_t^future]=r_t(Z_t).                     (P2)

This is a reverse-time martingale identity: the future sigma-fields increase as t decreases. It is not a claim that r_t(Z_t) is a forward martingale in the original path filtration. Native distinct initial anchors make I a function of Z_0, but the bounds below also allow a nonzero initial physical risk.

For every finite deterministic time grid `0<=t_0<...<t_n=T`, apply ordinary discrete martingale estimates in the reverse order. All statements concern this same actual law; no reversed stochastic dynamics or new transition kernel needs to be constructed.

## 2. Maximal Brier fidelity

The centred reverse martingale starts at zero after subtracting r_T(Z_T). Its terminal variance is

    E|r_(t_0)(Z_(t_0))-r_T(Z_T)|^2
       =Q(T)-Q(t_0)<=Q(T).                       (P3)

Doob's L2 inequality gives

    E max_k |r_(t_k)(Z_(t_k))-r_T(Z_T)|^2
                                  <=4[Q(T)-Q(t_0)].        (P4)

Also `E|I-r_T(Z_T)|^2=Q(T)`. Thus

    E max_k |r_(t_k)(Z_(t_k))-I|^2
       <=8[Q(T)-Q(t_0)]+2Q(T)<=10Q(T).           (P5)

In particular, for any fixed countable deterministic set of times, exhaustion gives the same estimate for its supremum.

For the integrated research ledger it is useful to have the dt-essential version without imposing an unproved path-continuity convention on the raw posterior. Take independent uniform sample times in (0,T), order each finite collection, and include T. Conditional on this independent grid, P5 applies. Conditional instead on the original path, the supremum over infinitely many uniform samples equals the essential supremum of the jointly measurable time function almost surely. Monotone convergence therefore yields

    E esssup_(0<t<T) |r_t(Z_t)-I|^2<=10Q(T).       (P6)

The essential supremum is with respect to physical Lebesgue time on each path. Isolated-time versions of the raw state posterior are not being silently fixed by this statement.

## 3. Maximal ambiguity has a sharper elementary bound

For the same reverse martingale M, the process `M(1-M)` is a nonnegative supermartingale by conditional Jensen. Stopping its finite-grid version on first exceeding a threshold eta gives

    P(max_k r_(t_k)(1-r_(t_k))>=eta)<=Q(T)/eta.    (P7)

The same independent-grid argument gives

    P(esssup_(0<t<T) r_t(Z_t)(1-r_t(Z_t))>eta)
                                                   <=Q(T)/eta. (P8)

One may use a strict threshold and then a limit to choose either conventional endpoint form. In particular the event of spending a positive-measure set of times with `epsilon<r_t<1-epsilon` has probability at most `Q(T)/[epsilon(1-epsilon)]`.

For tracking a specified initial label, P6 instead gives

    P(esssup |r_t(Z_t)-I|>epsilon)
                                      <=10Q(T)/epsilon^2. (P9)

This also controls near-complete flips between opposite posterior colours, which an ambiguity indicator alone might miss.

## 4. Native mean-only sources make these whole-history errors small

RPR proves on the same conservative state-only continuation that Q is nondecreasing and, for a shorter horizon `T_1<T_*`,

    Q(T_1)<=[int_0^T_* Q(t)dt]/(T_*-T_1).

GST's own-height occupation and true-exit comparison give, after the first j limit,

    Q(T_1)<=C(alpha+d_alpha)/(T_*-T_1),            (P10)

where d_alpha is the actual unnormalized allowance in the occupation constraint. At zero allowance and a fixed positive horizon gap, P6--9 are therefore O(alpha) on the entire earlier physical history.

No conditional height or W-square resource has been used. The raw physical posterior itself is the conditional expectation in P2. This special filtration fact is unavailable for a generic smoothed-output posterior, so the estimate does not settle the old terminal-predictor condition for an unrelated observer current.

## 5. Exact use for deleting a bounded complete current

Let E_bad be the event in P9 on a declared earlier horizon. For any jointly measurable complete current density C(t,Z_t) satisfying the deterministic envelope

    int_0^T_1 |C(t,Z_t)|dt<=L_e                  (P11)

on every path, splitting the ORIGINAL expected current by this event gives

    |E[1_Ebad int_0^T_1 C(t,Z_t)dt]|
                             <=10 L_e Q(T_1)/epsilon^2.    (P12)

This is just a bound on a portion of one already defined path integral. It does not reclassify the conditional law on E_bad as a new source law, insert a future event into a martingale source identity, or alter a feedback constraint.

For the unweighted positive-age quadratic current in UNW, such an envelope is explicit. Since the two first variations lie in [0,1], TDP gives

    int nu(dw)|delta_w^2(K_h^*T_i)(z)|<=C/h.

Consequently the FULL unmasked physical current integrated over e<h<H_t has `L_e<=C T_1 log(H/e)` for a uniformly bounded row. For the genuine finite residual tail the simpler sending/receiving estimate gives `L_e<=C T_1 kappa^(-sigma)log(H/e)`. These are complete-current envelopes, not separate estimates for a source or matrix reserve.

At fixed kappa and `e=exp(-B m_alpha)`, `alpha m_alpha->0` makes the bad-history price in P12 vanish for every fixed epsilon>0. This includes UNW's legal native fine families. If kappa or epsilon also vary, their displayed factors must be retained.

## 6. Scope of the new resource

The good event gives raw posterior purity along almost every physical time of an actual path. It supplies a legitimate full-history deletion estimate for bounded complete currents and a tool for checking source-compatible path geometry. It does not ensure that a prescribed deterministic flight remains in the good region, supply a spatial reference density, or give a lower bound for the remaining signed adjoint action.

If a claim needs every stopping-time value rather than a dt-essential statement, a compatible optional version and its stopping-time identity must be proved separately. The present proof intentionally avoids that additional assertion. Likewise a continuation whose future coefficients depend on an unobserved exit/history flag is outside P2 unless that flag is included in the state and the posterior is changed accordingly.
