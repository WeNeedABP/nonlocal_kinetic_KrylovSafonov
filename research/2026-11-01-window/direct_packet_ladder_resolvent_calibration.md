# Exact finite-ladder resolvent and a contrast-dependent calibration

Date: 2026-11-01. Author: `/root/direct_route`.
Status: exact restricted-model reduction and reproducible numerical
calibration. The displayed computation is floating-point, not an
interval-arithmetic proof of an asymptotic exponent. No arbitrary
packet spatial upper bound is inferred.

## LRC1. One actual coefficient and its integer frequency chain

Set d=1, sigma=1, nu(dw)=|w|^(-2)dw, a0>epsilon>0 and q=epsilon/a0.
Choose an integer base B>=2, J levels A_j=B^j, j=0,...,J-1, and
1<L<=B. On the disjoint symmetric mark bands

    W_j={w:1/A_j<=|w|<=L/A_j}

put k(v,w)=a0-epsilon cos(A_j v), and put k=a0 elsewhere. The common
coefficient is Borel, increment-even, and lies in [a0-epsilon,a0+epsilon].
Its perturbation has finite physical mark activity for each finite J.
Consequently the usual baseline stable process and interlacing give
an actual velocity law from V_0=0. Its characteristic is the positive
Fourier series from PPM.

At zero spatial frequency, the killed frequency chain stays constant
between accepted events. At integer frequency k!=0 the baseline event
rate is a0*pi*|k|. A selected band j contributes shifts +A_j and -A_j,
each with probability p_j(k)/2, where

    p_j(k)=q (2/pi)[F(L|k|/A_j)-F(|k|/A_j)],
    F(u)=Si(u)+(cos u-1)/u,
    F(0)=0.                                           (LRC1)

Indeed F'(u)=(1-cos u)/u^2 and
integral_R (1-cos(eta w))|w|^(-2)dw=pi|eta|.
The remaining probability is killing. Disjointness of the mark bands
gives sum_j p_j(k)<=q. At k=0 the physical clock vanishes and the
frequency freezes with reward one.

Let psi_J(k) be the probability of eventually hitting zero before
killing. It is the unique bounded solution with psi_J(0)=1 of

    psi_J(k)=(1/2)sum_j p_j(k)
                   [psi_J(k+A_j)+psi_J(k-A_j)], k!=0. (LRC2)

Uniqueness follows from the sup-norm contraction q on nonzero states.
The solution is symmetric, takes values in [0,1], and includes all
signed paths, repeated writes, cheap amplification loops, and return
chronologies for this single coefficient. It is not a sum over a
chosen family of favorable words only.

## LRC2. Relation to a finite-time actual characteristic

Multiply every A_j by an integer A_min>=1 and rescale each mark band
by 1/A_min. The embedded integer transition probabilities LRC1 stay
unchanged. Every nonzero integer state has killing rate at least

    kappa=(1-q)a0*pi*A_min.

Let f_t(eta)=E exp(i eta V_t) for this actual coefficient and V_0=0.
The killed-frequency survival representation gives

    psi_J(k)<=f_t(A_min k)
              <=psi_J(k)+exp(-kappa t),        k!=0.  (LRC3)

To see the lower bound, eventual hitting of zero before killing
implies survival to every finite horizon, including horizons before
the hit. For the difference, only paths alive at t and not yet at
zero can contribute; their killing intensity is at least kappa.
The compensator survival inequality bounds their probability by
exp(-kappa t). The accepted event count is dominated by a geometric
tail q^n, so there is no event-explosion ambiguity in this argument.

Thus this is a calibration of exact actual-law Fourier values, not
an unrelated algebraic recursion. LRC3 alone does not transfer a
discrete sample sum into a continuous-frequency energy bound.

## LRC3. Finite-grid lower and upper brackets

For computation retain integer states |k|<=M. Replace every exit
from that grid either by reward zero or by reward one. The former
gives a lower bound on psi_J and the latter an upper bound: on exit,
the true future hitting probability lies between zero and one.
Both finite operators have nonzero-state row mass at most q.

Start lower iteration at zero off k=0 and upper iteration at one.
The lower sequence increases and the upper sequence decreases, and
they bracket the infinite-state answer at every iteration. If r<1
is the maximum retained row mass and Delta_n is the sup-norm change
in one iteration, the distance from the new iterate to its finite
fixed point is at most r Delta_n/(1-r). These are exact mathematical
error statements. The code evaluates the band integrals in ordinary
double precision, so its numerical brackets do not certify roundoff.

The small-u cancellation in F is removed with

    F(u)=u/2-u^3/72+u^5/3600-u^7/282240+O(u^9).

The calculation retains the full frequency-write budget and all
bands. There is no coarse-mark deletion, sign omission, or omission
of repeated visits in the resolvent.

## LRC4. Reproducible finite results

Code: `direct_packet_ladder_resolvent_probe.py`.
Outputs: `direct_packet_ladder_resolvent_probe.json` (B=4,L=3),
`direct_packet_ladder_resolvent_fullbands.json` (B=4,L=4), and
`direct_packet_ladder_resolvent_nearcritical.json` (q=.9999,L=4).

The observation radius is R=B^J, the grid radius is 4R, and the
reported discrete squared sum is

    E_J=sum_(|k|<=B^J) psi_J(k)^2.

For the adjacent bands L=B=4, the last-level values are:

| q | J | E_J, approximate | log_4(E_J/E_(J-1)) |
|---|---:|---:|---:|
| .5 | 7 | 1.3372826486 | .03062450 |
| .8 | 7 | 2.5810469368 | .10634693 |
| .95 | 7 | 5.6705667164 | .21381583 |
| .99 | 7 | 8.1528472451 | .27178806 |
| .9999 | 8 | 13.6954488838 | .29532773 |

The finite-grid upper-minus-lower energy gaps are below 3e-8 in
these displayed cases, and the iteration error bounds are below
2e-11 in sup norm. The gaps are numerical diagnostics with the
roundoff caveat above. The .9999 calculation uses 262145 nonnegative
grid states at J=8 and 269 contraction iterations, taking about
10.7 seconds for the four-level batch in this environment.

These finite slopes grow with contrast and are compatible with a
strict deficit below one. They neither prove convergence of the
slopes nor bound their limiting value. The calculation supports
retaining all compatible loops in a contrast-dependent summation
argument; it does not justify choosing a universal exponent from
the displayed table. Spatial transport and terminal-time packing
remain absent from the pure velocity chain and must be supplied
separately for the full packet problem.
