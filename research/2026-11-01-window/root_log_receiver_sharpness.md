# Exact iterated-logarithm sharpness for a log-integrable receiver

Date: 2026-11-01. Author: `/root/audit_root`.
Status: written auxiliary proof; independent reconstruction requested.
This is a full-unmarked-path calibration of SRG3. It is not a lower
bound for phase entropy, a source-current obstruction, or a counterexample
to the target Holder estimate.

## LSN1. One exact normalized model

Fix d>=1, 0<sigma<2, beta>0 and lambda>0. Let the unmarked velocity
jumps on `0<|w|<1` have Poisson intensity
`lambda |w|^(-d-sigma)dw dt`. Independently added large jumps do not
enter the calculation. Write `S=S_(d-1)` and use the probability receiver

    Gamma(w)=(beta/S)|w|^(-d)[log(e/|w|)]^(-1-beta)
                                  1_(0<|w|<1).

Indeed its mass in a radius-r ball is exactly

    integral_(|w|<r) Gamma(w)dw=[log(e/r)]^(-beta),
                                                   0<r<=1.

Choose `0<q<=lambda S/beta`, put `a=q beta/(lambda S)<=1`, and
independently select an actual jump of radius r with probability

    p(r)=a r^sigma [log(e/r)]^(-1-beta).

The selected finite channel has total rate q. The unmarked path does not
use its fresh Bernoulli seeds. All selected births are accepted, so the
retained carrier is the whole spacetime. Set

    W_t=2^(-N_t),
    C_h(t)=sum_(t-h<u<=t,selected) W_(u-)/2,
    F_t=E[W_t | complete unmarked path],
    Y_t=-log F_t=sum_(u<=t) g(|Delta V_u|),
    g(r)=-log(1-p(r)/2).

The finite sum of conditional probabilities, `E sum_(u<=T)p_u=qT`,
makes the infinite product positive. The exact conditional formulas are

    F_t=product_(u<=t)(1-p_u/2),
    c_h(t)=E[C_h(t)|unmarked path]=F_(t-h)-F_t,
    R_h(t)=c_h(t)/[h(2-F_t)]
      =exp(-Y_(t-h))(1-exp(-D_h))/[h(2-exp(-Y_t))],
    D_h=Y_t-Y_(t-h).

Here Y is a driftless finite-mean subordinator, with mean
`mu=E Y_1` satisfying `q/2<=mu<=q`. All expectations below are under
the ORIGINAL unmarked probability law. The old whole-population path
weight occurs in R_h's denominator.

## LSN2. Exact high-frequency Laplace asymptotic

Let

    phi(u)=lambda S integral_0^1
                     (1-exp(-u g(r)))r^(-1-sigma)dr.

Then

    phi(u) ~ D u/[log u]^beta,       u->infinity,
    D=q sigma^beta/2.                              (LSN1)

Here is a direct proof of the constant, without inverting g. As r tends
to zero, `g(r)~p(r)/2`, uniformly on shrinking radius intervals. Therefore

    lambda S integral_0^r g(v)v^(-1-sigma)dv
                         ~ (q/2)[log(e/r)]^(-beta).  (LSN2)

Fix `0<epsilon<1` and define

    r_-(u)=u^(-(1+epsilon)/sigma),
    r_+(u)=u^(-(1-epsilon)/sigma).

On `0<r<=r_-(u)` we have `u g(r)<=C u^(-epsilon)->0`.
Thus `1-exp(-u g(r))=(1+o(1))u g(r)` uniformly there. LSN2 gives

    liminf phi(u)/[u/(log u)^beta]
                            >=D(1+epsilon)^(-beta).

For the upper bound, use `1-exp(-u g)<=u g` on `(0,r_+(u))`.
Its contribution is at most
`(1+o(1))D(1-epsilon)^(-beta)u/(log u)^beta`. The outer contribution
is bounded by its total original jump rate,

    lambda S integral_(r_+(u))^1 r^(-1-sigma)dr
                               <=C u^(1-epsilon),

which is negligible on the required scale. Letting epsilon tend to zero
proves LSN1. The leading constant is independent of lambda and d because
the finite receiver is normalized and its total selected rate is q.

Continuity, positivity, finite mean, and LSN1 also give fixed constants
`0<c<C<infinity` such that, for every u>0,

    c u/[log(e+u)]^beta <= phi(u)
                            <= C u/[log(e+u)]^beta.  (LSN3)

## LSN3. Deterministic small-time limit and logarithmic integrability

For `0<h<e^(-1)` write

    ell_h=log(1/h),
    b_h=h/ell_h^beta,
    X_h=Y_h/b_h.

For each u>0, LSN1 gives

    h phi(u/b_h) -> D u,
    E exp(-u X_h) -> exp(-D u).

Consequently `X_h->D` in distribution, equivalently in probability.
The limit is a deterministic positive constant, not a nondegenerate
stable variable of index below one. LSN1 has regular variation index one.

To pass to logarithmic means, the following bounds are sufficient and
hold uniformly for h sufficiently small:

    sup_h E X_h^(-r)<infinity       for every r>0,
    sup_h E X_h^p<infinity          for every 0<p<1.  (LSN4)

We reconstruct them explicitly. For u>=1, LSN3 and
`log(e+u/b_h)<=log u+C_beta ell_h` imply, for every `0<delta<1`,

    h phi(u/b_h)
      >=c u/(1+log u)^beta >=c_delta u^(1-delta).    (LSN5)

The Mellin formula

    E X_h^(-r)=Gamma(r)^(-1) integral_0^infinity
                    u^(r-1)exp[-h phi(u/b_h)]du

is uniformly bounded by splitting at u=1 and using LSN5 on the tail.
This also verifies that X_h is strictly positive almost surely.

For the positive moments we need an upper estimate near u=0. On
`sqrt(b_h)<=u<=1`, LSN3 and
`log(e+u/b_h)>=log(1/b_h)/2>=ell_h/2` give
`h phi(u/b_h)<=C u`. On `0<u<sqrt(b_h)`, finite mean gives

    h phi(u/b_h)<=mu ell_h^beta u
                              <=C_delta u^(1-delta),

because `ell_h^beta b_h^(delta/2)` is bounded. Combining the two
intervals proves

    h phi(u/b_h)<=C_delta u^(1-delta),       0<u<=1.

For a specified 0<p<1 choose `0<delta<1-p`. The fractional moment
formula, `1-exp(-x)<=min(1,x)`, and the last display give

    E X_h^p
      <=C_p integral_0^1 u^(1-delta)u^(-p-1)du
                        +C_p integral_1^infinity u^(-p-1)du
      <infinity

uniformly in h. This proves LSN4. A positive and a negative moment
give uniformly integrable positive and negative parts of log X_h, so

    E log X_h -> log D.                              (LSN6)

The uniform logarithmic statement is stronger than convergence in
probability and is essential for the constant term below.

## LSN4. The exact iterated-logarithm cost

Stationary increments identify D_h in LSN1's path ratio with Y_h in
law. Also

    -y<=log[(1-exp(-y))/y]<=0,
    E D_h=h mu.

Thus LSN6 yields

    E log(1-exp(-D_h))
        =log h-beta log log(1/h)+log D+o(1).

For every fixed t>0, take logarithms of the exact path ratio:

    E[-log R_h(t)]
        =beta log log(1/h)+C_t+o(1),                 (LSN7)

where

    C_t=E Y_t+E log(2-exp(-Y_t))-log(q sigma^beta/2).

All terms in this constant are finite. The mean older weight satisfies
`E Y_(t-h)->E Y_t`, and the old-population denominator is evaluated at
the fixed time t.

For any 0<p<1, `R_h<=D_h/h` and LSN4 give

    E R_h^p<=C_p[log(1/h)]^(-beta p)->0.

It follows that `E log_+ R_h<=E R_h^p/p->0`. Therefore the same
constant survives in the negative-part formula:

    E log_- R_h(t)
        =beta log log(1/h)+C_t+o(1).                 (LSN8)

This verifies the exact iterated-logarithm order and coefficient of
the full-path calibration for SRG3's logarithmically integrable receiver.
The small marks collectively determine this scale. A calculation based
only on the largest recent mark would lose a power of the logarithm.

## LSN5. Observation and receiver dependence remain essential

The receiver, q, and beta are fixed before h tends to zero. Altering the
receiver alters the selected births and their weights. No entropy or
escape rate from another receiver is held fixed by this calculation.

The phase recent density averages c_h/h over all unmarked histories
with the same current phase point; the phase old density averages
2-F_t there. This observation can eliminate the pathwise lower tail.
Neither LSN7 nor LSN8 supplies a lower bound after that averaging.

The model uses the whole spacetime carrier and accepts every selected
birth. It contains no transverse rejection or carrier escape. The exact
path cost does not establish the source-weighted sharpness of SRG13,
and it does not settle the unrestricted entropy gate.

## Optional generalization: the inverse-Laplace scale

A general driftless finite-mean subordinator whose Laplace exponent
is regularly varying at infinity with index `theta in(0,1]` admits a
related calibration. Define a_h>0 by

    h phi(1/a_h)=1.

Then `Y_h/a_h` converges to the positive theta-stable law with transform
`exp(-u^theta)` when theta<1, and to 1 when theta=1. Upper and lower
regular-variation power bounds give uniform positive moments of orders
less than theta and all negative moments, exactly as in LSN3. Hence its
logarithmic mean converges as well. When `a_h/h->0`, the same path
argument gives

    E log_- R_h(t)
       =log(h/a_h)+E Y_t+E log(2-exp(-Y_t))
                          -E log Z_theta+o(1).      (LSN9)

For theta=1 the limiting logarithmic mean is zero. Driftlessness gives
`phi(u)/u->0`, hence `a_h/h->0`. Under index one the divergence in
LSN9 is slower than log(1/h), but need not be bounded.

LSN9 is conditional on REGULAR VARIATION OF THE ACTUAL phi. It should
not be inferred merely from an arbitrary receiving ball-mass gauge:
that gauge can have flat derivative intervals, and a one-sided killing
bound alone does not identify the exact Laplace asymptotic. The exact
log receiver above proves the needed asymptotic directly.
