# Residual suppression costs the probe duration, not the observation window

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary lemma, self-checked; independent audit pending.

This sharpens ACF5 in `fixed_window_additive_crossing_20261026.md`, frozen
`353c00d074207104a0c98cd6889cec545b47fb1b`. The assumptions and notation
of ACF1--5 are retained, including d=1, the actual full-K source paths,
their budgets M_i and E_i, the fixed observation window of length H,
the maintained separation at most l, and c=u_--e-R>0. No source jump is
removed. The independent probe is stopped no later than

    d_l=l/c

after its launch. The entire observation window need not be cleared of
residual proposals to use the common additive field.

## SPR1. One clock per sampled probe

Assume `K=k_add+J`, where J>=0 and its total mass at every admitted state
is at most R_res<infinity. First sample the full actual source paths,
the global additive field Z on J, the launch time r uniform in the first
half of J, and the receiving mark u exactly as in ACF3. For this ONE
sampled probe, take an independent rate-R_res Poisson proposal clock
on its relative-age interval `[0,d_l]`. State-dependent marks and null
marks realize the residual generator J. Their construction is precisely
the bounded-rate construction in ACF5; no common increment density
dominating all states is needed.

Let B be the event that this proposal clock has no point anywhere in
`[0,d_l]`. Then

    P(B)=exp(-R_res d_l),                           (SPR1.1)

and B is independent of the source paths, r, u, and the ENTIRE Z field.
Under B the actual probe coincides with ACF3's common-field additive
probe up to its stop, since that stop occurs by r+d_l. In particular the
conditional law of all quantities used in ACF2--4 is exactly their
additive-probe law Q. For every nonnegative measurable functional G of
these quantities up to the probe stop,

    E_Q G=exp(R_res d_l) E_P[1_B G]
                       <=exp(R_res d_l) E_P G.    (SPR1.2)

The coupling of all hypothetical launches by the one global field Z is
used ONLY to prove their integrated coarea inequality under Q. It does
not require a common residual-proposal clock with no points throughout
J. Separate sampled launches may use separate proposal clocks; their
joint realization is immaterial to their expectation and to SPR1.2.

## SPR2. Improved source-specific crossing inequality

Apply SPR1.2 to the nonnegative stopped value g. Under P the probe has
the full original generator K and satisfies the original observable
identity. The initial receiving comparison and optional stopping in
ACF4.2--3 therefore give

    E_Q[1_launch g(at probe stop)]
      <=exp(R_res l/c)[M_0+C sqrt(E_0/H)+eta l/c].  (SPR2.1)

Under Q, the SOURCE paths still have their full original K laws. The
source event probability p, the additive noise failure q_Z, and the
high-source coarea estimate ACF4.4--5 are consequently unchanged.
Comparison with SPR2.1 proves

    p <= q_Z+M_1+C sqrt(E_1/H)
       +exp(R_res l/c)[M_0+C sqrt(E_0/H)+eta l/c].  (SPR2.2)

The rate R_res may now depend on l. In particular, the same contradiction
argument works whenever R_res(l)*l stays bounded and all the displayed
source costs tend to zero. More generally it works exactly when the
last bracket times exp(R_res(l)*l/c) tends to zero. The source term is
also multiplied by this factor and must not be dropped.

## SPR3. What this does and does not say about cutoff scales

For a target-bounded residual truncated to increments |w|>=epsilon,
polar integration gives

    R_res(epsilon)<=C_(d,s,Lambda) epsilon^(-sigma),
    exp(R_res(epsilon)*l/c)
                   <=exp(C l epsilon^(-sigma)).    (SPR3.1)

Thus a kernel consisting of an additive stable part plus ONLY this
finite residual permits the crossing estimate with uniformly bounded
loss when epsilon>=constant*l^(1/sigma). If the incoming source costs
are exponentially small in some parameter L, a smaller epsilon is
permitted provided C*l*epsilon^(-sigma)=o(L), with the source term
checked separately.

This statement is about kernels whose remaining residual really is
finite. For a general target kernel, splitting its residual into
|w|>=epsilon and |w|<epsilon leaves an infinite-activity state-dependent
part below epsilon. That part remains in every actual probe and is not
included in the common additive field. SPR1 does not justify deleting
it, nor does its small quadratic variation restore the exact coarea
identity. The full-class interface is therefore still open; the new
result identifies its sharper finite-rate benchmark.
