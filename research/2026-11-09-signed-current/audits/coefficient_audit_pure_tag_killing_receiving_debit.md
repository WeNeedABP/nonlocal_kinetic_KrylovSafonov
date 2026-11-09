# Independent audit: pure-tag killing and the receiving debit

Date: 2026-11-09 UTC. Reviewer: `/root/coefficient_potential`.

Frozen source: `notes/pure_tag_killing_and_singular_receiving_entropy_debit.md`
(KRD), blob `892916e9a2e51b56a9d10b259626cd802ecf8f86`.

Verdict: **NO_GAP_FOUND in the stated finite-state calibration.**

I read the source in full and reconstructed its common-chain,
observation, gradient, and fine-face calculations. I authored the BPC
note which motivates the question, but did not construct this example.
This review does not identify its freely chosen binary observation with
a genuine kinetic stable copy.

The fair two-state chain has the one common flip generator of rate
`delta`. First-jump killing leaves exactly mass `m=exp(-delta t)` split
equally between the original pure tag states. The common binary channel
commutes with the flip. Its output total mass is `m/2` at each point,
with posteriors `epsilon` and `1-epsilon`, so the finite-measure power
entropy is exactly `m[epsilon(1-epsilon)]^p`.

For the full physical generator, the output posterior derivative at
the first output is `delta(1-2epsilon)`. Since

    phi'(epsilon)=p[epsilon(1-epsilon)]^(p-1)(1-2epsilon),

the backward full-chain term is exactly KRD7. Write the receiving
operator as `J=Q+delta Id`. Homogeneity of the perspective gives
`sum_i P_i f_i=E_p`; therefore its backward removal debit is the
negative of KRD7 plus `delta E_p`, which is precisely KRD8. This also
proves KRD9 without separately approximating either singular term.
The displayed physical and removed-receiving signs are correct.

At every positive observation floor the calculation is finite. As
`epsilon` tends to zero, its removed-receiving term is asymptotic to
`m delta p epsilon^(p-1)`. Small total killed mass consequently gives
neither a floor-uniform pointwise bound nor a bound proportional to
the copied entropy times the death rate.

On the diagonal `t=L-tau` with `epsilon=c tau^gamma`, the complete
alive derivative has terms of orders `tau^(gamma p)` and
`tau^(gamma p-1)`, both integrable at zero. The separated positive
receiving term has order `tau^(-gamma(1-p))`, which is nonintegrable
exactly in the range claimed in KRD12. Its divergence is canceled by
the full physical negative term. Thus discarding that term before
taking the fine limit would be invalid in this example.

The source correctly limits the conclusion. It does not rule out an
integrated payment for a particular genuine copy (including a channel
with linear small-time crossover), a same-current estimate retaining
the compensating collision term, or a native-field argument. Nor is
this first-jump killing asserted to equal an OPS posterior-threshold
stopping rule. It is an exact observation-stable calibration showing
which receiving term such a reduction would have to pay.
