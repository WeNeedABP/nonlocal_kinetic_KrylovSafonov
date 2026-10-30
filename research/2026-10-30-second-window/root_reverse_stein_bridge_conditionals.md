# Endpoint-conditioned estimates for the actual Stein dilation bridge

Date: 2026-10-30. Author: `/root`.
Status: direct consequence of the audited SDK/SDR stationary reversible
construction. Independent review requested. This is a bridge statement,
not a spatial communication theorem.

Use the exact bounded positive Stein kernel tau and its stationary
reversible OU realization from SDK/SDR. Write ell I<=tau<=L I and
Y_u=sqrt(u)Z_logu, 0<u<=1, with the continuous entrance Y_0=0.

## RSB1. Reverse dynamics conditional on the original endpoint

For p-almost every endpoint w, condition on Y_1=Z_0=w. Reversibility
identifies the law of (Z_-t)_(t>=0), under that conditioning, with the
forward OU martingale-problem law started at w. This uses the full path
reversibility retained in SDR; it does not require uniqueness of the
rough Markov problem. Set r=1-u and write

    Ybar_r=Y_(1-r)=sqrt(1-r) Z_(-log(1-r))^reverse.

Time change and Ito, first on r<=1-epsilon, give

    dYbar_r=-Ybar_r/(1-r) dr
             +tau(Ybar_r/sqrt(1-r))^(1/2) dW_r,
    Ybar_0=w.                                           (RSB1)

A Brownian representation can be taken on an extension because the
continuous covariance is uniformly positive; the equivalent local
martingale formulation suffices. In particular, variation of constants
is exact:

    Y_u=u w+u integral_0^(1-u)
       (1-r)^(-1) tau(Ybar_r/sqrt(1-r))^(1/2)dW_r.         (RSB2)

Thus SDK's linear reverse regression also has uniform conditional
fluctuation estimates.

## RSB2. Conditional covariance and tails

The centered integral in RSB2 has conditional mean zero. Ito isometry
and the deterministic ellipticity bounds give

    ell u(1-u) I <= Cov(Y_u | Y_1=w)
                              <= L u(1-u) I,             (RSB3)

for every 0<u<1 and p-almost every w. The same common endpoint full set
can be taken for rational fractions and extended as needed by continuity.
For every vector e and real lambda, the exponential martingale bound is

    E[exp(lambda e.(Y_u-u w)) | Y_1=w]
       <=exp(lambda^2 L |e|^2 u(1-u)/2).                  (RSB4)

Indeed the scalar bracket of the right integral in RSB2 is at most
L |e|^2 u^2 integral_0^(1-u)(1-r)^(-2)dr
=L |e|^2 u(1-u). Bounded bracket pays the exponential inequality without
an endpoint-dependent constant. For every k>0 this also gives

    E[|Y_u-u w|^k |Y_1=w]<=C_(k,d,L)[u(1-u)]^(k/2).       (RSB5)

These are not assertions of Gaussian conditional laws or uniform
conditional density bounds.

## RSB3. What survives attachment to a given physical law

At an original clock atom, let its actual jump be Delta V and its
transported variance be Q. SDR attaches sqrt(Q)Y with endpoint
w=Delta V/sqrt(Q). Conditional on the ENTIRE original physical path and
clock, the auxiliary bridge law depends only on its frozen parameter
and endpoint. Consequently

    E[V_bridge(u) | original path,clock]
                           =V_pre+u Delta V,             (RSB6)

and its conditional covariance around this mean lies between
ell Q u(1-u)I and L Q u(1-u)I. Its conditional exponential and moment
bounds are the scaled RSB4--5, independent of the physical future.
The weighted endpoint measure in SDR10 covers all exceptional pairs,
so these statements hold at every actual atom almost surely.

In particular, for a bounded observable F of the ORIGINAL complete
physical path and clock,

    E[(V_bridge(u)-V_pre) F | prehistory,clock]
                          =u E[Delta V F | prehistory,clock],

whenever the displayed conditional moments are defined; the centered
increment formulation avoids unassumed moments of V_pre.

An observation that itself depends on the auxiliary current bridge
coordinate is not such an F. In particular the incoming posterior in
the Gaussian entropy rectangle is not removed by RSB6. Applying this
linear regression directly to that posterior would be an invalid
conditioning step. The actual-current trace problem remains open.
