# One selected jump gives sharp-order short-slab spatial domination

Date: 2026-11-04. Author: `/root`.
Status: complete auxiliary theorem; independent reconstruction requested.
Abbreviation: OJD.

The inherited OSD construction pays two large jumps to force one event whose final path segment crosses a whole fixed spatial interval. For a measure lower bound, the witnessing event may depend on the tested measurable set. A predictable choice of the side carrying at least half that set makes one jump sufficient. The physical law is unchanged. The resulting short-time exponent is `2+sigma`, and this exponent is optimal under the stated generic compact-start hypotheses.

## OJD1. Actual-law statement

Work in one spatial dimension, `0<sigma<2`, with

    nu(dw)=|w|^(-1-sigma) dw.

Let `(X,V)` be a conservative actual kinetic process with `dX=V dt`, no continuous velocity martingale, zero symmetric-truncation drift, and predictable increment-even multiplier

    lambda <= k_t(omega,w) <= Lambda.

Arbitrary dependence on the retained history is allowed. Fix `s>=0`, a deterministic `0<h<=1` within the available horizon, and an event `A in F_s` such that on A

    |X_s|<=R, |V_s|<=R.

Let B be a fixed bounded spatial interval, contained in `[-B_0,B_0]`. There is a constant `c>0`, depending only on `sigma,lambda,Lambda,R,B_0`, such that for EVERY Borel set E,

    E[1_A integral_s^(s+h) 1_E(X_t)dt]
               >= c P(A) h^(2+sigma) Leb(E intersect B).       (OJD1)

The constant is uniform over s, h and the actual history-dependent law. No new process or normalized survival law is introduced. The sign convention `dX=-V dt` is handled by replacing V by -V.

## OJD2. Predictable selection toward half of the tested set

Set `E_B=E intersect B` and `m=Leb(E_B)`. The result is trivial for m=0. For m>0 define

    sign_E(x)=+1 if Leb(E_B intersect [x,infinity)) >= m/2,
              -1 otherwise.                                 (OJD2)

The cumulative Lebesgue mass is a continuous function of x, so this sign is Borel. The point x has zero Lebesgue mass, and therefore the chosen side contains at least m/2. Because X is continuous and adapted, `sign_E(X_(t-))` is predictable.

Choose a small fixed `0<eta<1`, then a large fixed C_0, in the order specified below. Put

    L=C_0/h.

A large mark means `|w|>eta L`. During the first half of the interval, call a large mark selected when

    w in sign_E(X_(t-)) [L,2L].                              (OJD3)

At every incoming history, its intensity is at least

    c_sel L^(-sigma),
    c_sel=lambda (1-2^(-sigma))/sigma>0.                       (OJD4)

The total large-mark intensity is at most

    Q=C_big eta^(-sigma)L^(-sigma),
    C_big=2 Lambda/sigma.                                    (OJD5)

Both estimates hold without conditioning on any future event. Selecting a channel here only records marks of the original jump measure; it neither suppresses nor adds them.

## OJD3. One rare event and its correctly scaled small-noise error

Let G be the event that exactly one large jump occurs during `[s,s+h]`, that its time tau lies in `[s,s+h/2]`, and that its mark is selected by (OJD3). The predictable upper hazard bound gives a conditional no-large-jump survival probability at least `exp(-Q l)` over any remaining interval of length l, from each actual stopping history. Compensation for the selected jump, with survival before it and conditional survival afterward, therefore gives

    P(G | F_s) >= (c_sel/2) h L^(-sigma) exp(-Qh).             (OJD6)

One can read this as integrating the selected intensity against the indicator of no earlier large jump and the conditional probability of no later large jump. The latter is bounded below using its hazard, not treated as a predictable compensator weight. This proves (OJD6) for the unchanged actual law.

Let M be the compensated velocity martingale formed from marks `|w|<=eta L`, starting at s. Evenness and zero symmetric-truncation drift give the path decomposition

    V_t=V_s+M_t+sum_(s<u<=t, |Delta V_u|>eta L) Delta V_u.    (OJD7)

The sum on the right is finite on this interval. It is not assigned a first moment at infinity. We may choose C_0 so large that `eta L>=1`; changing the finite truncation from one to eta L contributes zero drift by evenness.

The conditional bracket and Doob inequalities yield

    E[sup_(s<=t<=s+h)|M_t|^2 | F_s]
                      <= C_sm h (eta L)^(2-sigma),

    P(sup |M_t|>L/8 | F_s)
                      <= C_fail h eta^(2-sigma)L^(-sigma).   (OJD8)

The constants depend only on sigma and Lambda. In particular, multiplication by `1_A` preserves these bounds with factor P(A).

Choose eta small enough that

    C_fail eta^(2-sigma) <= c_sel/8.

Then choose C_0 large enough that `Qh<=log 2` for every `h<=1`, as well as the geometric and truncation conditions below. This is possible because

    Qh = C_big eta^(-sigma) C_0^(-sigma) h^(1+sigma).

With `H={sup |M_t|<=L/8}`, subtract (OJD8) from (OJD6), after restriction to A. The result is

    P(A intersect G intersect H)
                         >= (c_sel/8) P(A) h L^(-sigma).     (OJD9)

Only one rare large-jump event is paid before this subtraction. Its scale `h L^(-sigma)` matches the small-martingale failure scale. There is no invalid subtraction of a first-order error from a two-jump probability.

## OJD4. The successful path covers half the target mass

Choose C_0 also so that

    C_0>=8R,  C_0>=8(R+B_0+1),  C_0>=1/eta.                 (OJD10)

On `A intersect G intersect H`, before tau one has `|V_t|<=L/4`. Thus

    |X_tau| <= R+C_0/8.

After its selected jump of size between L and 2L in the chosen sign, (OJD7) gives throughout the remaining interval

    L/2 <= sign_E(X_tau) V_t <= 3L.                         (OJD11)

There are no other large jumps, and the small martingale is already controlled for the whole interval. The remaining duration is at least h/2, so the displacement in the chosen sign is at least C_0/4. By (OJD10), the final point is beyond the corresponding end of B. The path after tau is strictly monotone and therefore crosses every point of E_B lying on that chosen side of X_tau.

The chosen part has Lebesgue mass at least m/2. The upper speed bound in (OJD11), by the elementary change of variables for an absolutely continuous monotone path, gives

    integral_tau^(s+h) 1_E(X_t)dt >= m/(6L).                 (OJD12)

Combining (OJD9) and (OJD12) proves

    E[1_A integral_s^(s+h)1_E(X_t)dt]
                >= c P(A) h L^(-1-sigma)m
                 = c C_0^(-1-sigma) P(A) h^(2+sigma)m,

which is (OJD1).

The witness G depends on E, which is permitted for proving a measure inequality separately for every Borel E. We do not assert one common event on which the path covers all of B. The probability law, its compensator, and the tested occupation remain the original ones in every case.

## OJD5. Uniform tagged restarts and sharp-failure proxies

Suppose a retained tag has mass at least p_*>0 and the actual family has a uniform positive beta moment of `(X_s,V_s)` on a fixed horizon. Choose R large enough that

    P(I=i, |X_s|<=R, |V_s|<=R) >= p_*/2

uniformly over deterministic s and both tags. Apply OJD1 with this event in F_s. It follows that

    E[1_(I=i) integral_s^(s+h)1_E(X_t)dt]
                  >= c h^(2+sigma) Leb(E intersect B),        (OJD13)

with one constant for all admitted s,h and laws. The event is not used to normalize the population. The original OLU laws satisfy these moment and tag assumptions on each fixed horizon.

This improves the generic short-slab exponent `3+2sigma` extracted from the inherited two-jump OSD proof. An excursion-count argument may use OJD13 for different deterministic sets in different disjoint time cells, because every application is to the same unchanged occupation.

## OJD6. Optimality of the generic small-time exponent

The exponent `2+sigma` cannot be replaced by a smaller exponent with a positive uniform constant under only OJD1's compact-start assumptions. Start from one deterministic point with V_s=0 and X_s at fixed positive distance d_0 from B. If the position reaches B within h, then

    sup_(s<=t<=s+h)|V_t| >= d_0/h.

The standard stable upper-tail bound here follows directly: split at marks of size d_0/(2h), bound their occurrence probability by `C h (d_0/h)^(-sigma)`, and use the truncated small-martingale bracket and Doob inequality for the remaining marks. Therefore

    P(X_t in B for some t in [s,s+h]) <= C h^(1+sigma),

    E integral_s^(s+h)1_B(X_t)dt <= C h^(2+sigma).             (OJD14)

The estimate applies in particular to the constant additive stable kernel, which is an admissible actual law. A uniform lower bound with exponent less than `2+sigma` would contradict (OJD14) for sufficiently small h. This optimality refers to the generic compact-start short-slab statement; a special sharp family could have additional favorable occupation structure.

## Scope and provenance

The inherited OSD source is
`../2026-10-28-window/label_rigidity_original_law_spatial_domination.md`,
Git blob `40a62e217e9118f54d889d1f7dd9528051782d2c`.
TVD and its audit recovered OSD completely and retained its two-jump loss. OJD uses the same actual finite-channel, conditional-hazard, and small-martingale conventions, with the new predictable choice of side. It does not infer a fixed-time position density, a density of a selected crossing time, or simultaneous overlap of the two colors. The unrestricted Holder target remains unresolved.
