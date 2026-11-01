# Exact contrast convexity for one positive packet shape

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: exact finite-history inequality and POA corollary.
No new spatial L2 occupation conclusion is asserted.

Fix the baseline `a0` and one family of nonnegative Fourier measures
`bar mu_(s,w)` with mass at most `a0`. For `0<q<1`, use the actual
positive packet with accepted measures `q bar mu` and denote its
phase-origin characteristic/survival probability by `F_q`.

At each fixed terminal frequency and horizon, its exact Neumann series is

    F_q=sum_(r>=0) q^r a_r,            a_r>=0,        (PCC1)

where `a_r` is the r-event history integral for the SAME normalized
family `bar mu` and the same baseline attenuation. The total normalized
accepted rate is at most the baseline rate. Hence

    sum_(r>=0) a_r<=1.                              (PCC2)

PCC2 follows by finite-frequency and finite-event localization. At
contrast one, an explosion or a missing infinite history may lose mass;
no global nonexplosion or actual physical law at contrast one is needed.

Adjoin the missing mass as a cemetery outcome with value zero. Jensen's
inequality for `x->x^theta`, `theta>=1`, gives

    F_q^theta <= sum_r a_r q^(theta r)
               =F_(q^theta).                       (PCC3)

In particular `F_q^2<=F_(q^2)`. This is a lower-contrast majorant with
the identical Fourier support and mark/time dependence, not a freely
chosen sequence of coefficient rows. For `q^theta<1` it has the ordinary
positive lower stable floor. The inequality is valid also for
time-dependent packet shapes.

## A fixed-contrast Frostman exponent suffices

Choose a structural velocity projection Frostman exponent `0<beta_0<1`
valid uniformly for all majorants with contrast at most `1/2`, and put
`p=1+sigma`. For `0<q<1`, let

    theta(q)=max(1, log(1/2)/log q),
    delta(q)=(beta_0/p)/theta(q)
       =(beta_0/p)min(1, |log q|/log 2).             (PCC4)

Then `q^theta(q)<=1/2`. Apply the positive occupation estimate POA to
`F_(q^theta(q))`, and use PCC3 followed by Holder in time. On every
fixed buffered time interval `I`,

    integral_I |f_q(t,xi,0)|dt
       <=integral_I F_q(t,xi,0)dt
       <=C_I (1+|xi|)^(-delta(q)).                  (PCC5)

Here `f_q` may be any original characteristic dominated by `F_q`.
The constant can be chosen uniformly in `q`, with the fixed baseline,
dimension, order, and time interval retained: the POA estimate is used
only at contrast at most one half, and taking a `1/theta` power does
not enlarge a fixed constant beyond its maximum with one.

For autonomous packets, the pointwise POA bound at this lower contrast
instead gives

    sup_(t>=a) |f_q(t,xi,0)|
                        <=C_a(1+|xi|)^(-delta(q)).  (PCC6)

In particular `delta(q)>=(beta_0/p)(1-q)`. This supplies an explicit
linear-in-gap positive exponent without needing a quantitative formula
for the Frostman exponent at the original contrast close to one.

For the squared time trace first use `F_q^2<=F_(q^2)` and repeat the
same argument. Its exponent can be taken as

    delta_2(q)=(beta_0/p)min(1,2|log q|/log 2).       (PCC7)

These exponents still do not imply a decaying full spatial-frequency
shell in general. The critical occupation summation problem is not
closed by contrast convexity alone. At `q=0` the free law directly
supplies the usual stronger spatial decay.
