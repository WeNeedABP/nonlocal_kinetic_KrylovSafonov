# Independent audit of the actual receiver-core mirror gain

Date: 20 November 2026. Reviewer: `/root`.

Reviewed source: `../notes/mollification_receiver_core_mirror_gain.md`,
Git blob `6b55bc9f7bce0d1f69cb29620b80c5c61634ab29` (RCG34).
Read its complete actual SDR source
`ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4` and complete mirror source
`616a33b81a313985455bd5f4588a0ac6f3de2456`. The reverse endpoint argument
is reconstructed below; its independent written review is
`mollification_audit_reverse_stein_endpoint.md`, exact
`dfb2214ca464eb00eaff568eaa129b79221ad397`.

Verdict: **NO_GAP at the declared separated physical-core scope**, including
the full positive tail allowance. The extra small-lag powers are supported.
The native spatial/source purification and true-tail payment are excluded
from this verdict and remain open.

## R1. Conditioning and reversal

SDR3--4 give an actual stationary reversible continuous path law with the
exact OU martingale problem, jointly with its row parameter. Reversal of
that stationary path law therefore gives the same martingale problem in
the reversed natural forward filtration. Markov uniqueness is unnecessary.
Writing `R_u=Z_(-u)` and `dR_u=-R_u du/2+dN_u`, variation of constants
gives

    W_s-sW_1=sqrt(theta) s int_0^(log(1/s))exp(u/2)dN_u.

Its directional bracket is at most
`L theta s(1-s)|xi|^2`. The conditional exponential supermartingale
inequality starts at `R_0`, so the subGaussian bound holds conditional
on the actual endpoint, row and incoming parameters. SDR6--7 cover those
parameters and endpoints at every original atom and attach no further
physical-future information. This verifies the conditioning required by
the endpoint-weighted classifier.

An endpoint feature depends on that receiver and its original incoming
labels, not on the private intermediate bridge path. Weighting by it thus
preserves this conditional upper concentration estimate. Conditional
Jensen separately bounds the arithmetic-height feature by the endpoint
feature on the same output channel.

## R2. The exact split of the projected noise

With `q=Q(1-s)`, `K=S2-S1^2/S0`, and
`beta=S1/(S0+q)`, direct algebra gives

    D_q-K=S1^2 q/[S0(S0+q)],
    beta^2 Qs(1-s)=s[S0/(S0+q)](D_q-K).

The mean after the output shear is
`x+beta[(1-s)v_pre+s v_post]`. Both physical endpoint velocity bounds
therefore suffice for the geometric separation, even though the
intermediate velocity has no bound. The independent Gaussian residual
can be split in law into covariances `2bK` and `2b(D_q-K)`.
Combining the second with the conditional reverse-martingale residual
gives a proxy `C_b(D_q-K)`, with structural `C_b=C_*(1+b)`.

The actual reverse noise has no small factor b. RCG retains this correctly
in its mixed term; only the pure future term carries the power of b from
`2bK`. Conditional Gaussian/subGaussian tails and Cauchy--Schwarz on each
decision set prove C7, with the exponent constants changed by that Cauchy
step. Performing this before clock averaging is necessary.

## R3. Receiver dilution must precede the Palm change of variables

For an original Q mark the actual endpoint density is at most
`C Q^(-d/2)` at every velocity, because its transported variance is
structurally comparable to Q and its Gaussian tilt is bounded. Hence
the endpoint feature mass in `|v_post|<=V_rec` is at most
`CM min(1,V_rec^d Q^(-d/2))`, uniformly in all incoming row labels.
Both colours satisfy the same bound, so their geometric mean does too.

This is applied before integrating `(Q,eta)`. Tonelli then gives the
exact scalar carrier

    w_V(q)=c_a int_q^infinity Q^(-1-a)m_V(Q)dQ
          <=C q^(-a)min(1,V_rec^d q^(-d/2)).

There is no assumption that a posterior source budget is independent
of Q or the future clock. The conditional parent mass bound M is still
a premise on every fibre where the estimate is used.

## R4. Recalculation of both powers

On `K>h`, the inequality `c0>=K/r^2` and the beta integral give

    int w_V(q)/(q+c0)dq<=C (r^2/h)^a.

The trimmed-clock tail is at most `Cr^2(r^2/h)^(2a)`. Their product
is the C10 term `Cr^2(r^2/h)^(3a)`.

For the mixed branch, `D_q-K<=r^2 min(q,S0)`. Put `z=h/r^2`.
The event forces both `q>z` and `S0>z`, and

    P(S0>z)<=Cr z^(-a),
    int_z^infinity w_V(q)/(q+c0)dq
                          <=C V_rec^d z^(-a-d/2).

Multiplication gives C11. Neither calculation uses a full stable-clock
first moment. Layer cake against the two exponentials is legitimate by
Tonelli and finite Gamma integrals. The score normalization contributes
`1/(2b)`, resulting in

    H_good(r)<=CM[
       b^(3a-1)r^(2+6a)delta_x^(-6a)
       +b^(-1)C_b^(2a+d/2)V_rec^d
                      r^(1+4a+d)delta_x^(-4a-d)].

For `sigma=2a`, the powers exceed the former critical
`r^(1+2sigma)` by `1+sigma` and d, respectively. This is a strict
order improvement with b, physical cores and separation fixed. It
is not uniform under an unpriced growth of those cores with r.

## R5. Tails and source matching remain literal

Subadditivity of square roots gives C14 for the full endpoint population.
The elementary inequality
`1-sqrt((1-x)(1-y))<=x+y` also proves C15, with the complete output first
variations `T_i(full)`. These are distinct valid ways of recording the
same omitted population; neither grants a free bound for it.

In particular, a fixed small bad mass has a singular mirror weight and
cannot be removed before the fine-age limit. The actual arithmetic-source
weights cannot be replaced by endpoint or physical-pre weights merely
because Jensen bounds the corresponding densities. A native application
must prove that matching or retain the displayed tail cost.

The estimate establishes the spatially separated physical-core part of
the actual history. It supplies neither the source cost of near-position
pairs nor a lower bound for the same final coarse communication term.
