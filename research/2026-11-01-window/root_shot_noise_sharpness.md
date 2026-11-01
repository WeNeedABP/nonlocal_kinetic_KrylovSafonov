# The pathwise recent-weight logarithm has a sharp thinning cost

Date: 2026-11-01. Author: `/root`.
Status: written auxiliary proof; independent reconstruction requested.
This calibrates the new all-mark coverage estimate. It is not an endpoint
entropy obstruction, a current bound, or a counterexample to the target.

## SN1. A genuine small-jump stable model and one finite receiving channel

Fix `d>=1`, `0<sigma<2`, `beta>0`, and `lambda>0`. Let the actual
velocity jump measure on `0<|w|<1` be the deterministic stable measure
`lambda |w|^(-d-sigma) dw dt`. Large jumps may be added independently;
they are not selected below and do not affect this calculation. Thus
the construction can have the full target stable lower bound as well.
Use the compact integrable receiving density

    Gamma(w)=c_beta |w|^(-d+beta) 1_(0<|w|<1),

normalized to mass one. Select its finite channel of rate q>0 small
enough that the actual conditional marking probability is

    p(w)=q Gamma(w)/(lambda |w|^(-d-sigma))
        =a |w|^(sigma+beta),             0<a<=1.

The fresh independent Bernoulli seeds do not enter the unmarked path.
Write `N_t` for the selected count and `W_t=2^(-N_t)`. Take the retained
base set to be the entire spacetime, so all selected births are accepted.
For `0<h<t`, let

    C_h(t)=sum_(t-h<u<=t, selected) W_(u-)/2.

The exact conditional mean given the COMPLETE unmarked jump path is

    c_h(t)=F_(t-h)(1-F_t/F_(t-h)),
    F_t=product_(u<=t)(1-p(Delta V_u)/2).                 (SN1)

Indeed the conditional expected summands are
`(p_u/2) product_(r<u)(1-p_r/2)` and telescope. The products are
positive: `E sum_(u<=T)p_u=qT<infinity`. Put

    Y_t=-log F_t=sum_(u<=t) g(|Delta V_u|),
    g(r)=-log(1-a r^(sigma+beta)/2).

This is a finite-variation subordinator with finite mean. Formula SN1 is

    c_h(t)=exp(-Y_(t-h))(1-exp(-(Y_t-Y_(t-h)))).           (SN2)

The old whole-population path weight, after averaging the same fresh
seeds, is `2-F_t`. The actual ratio on the space retaining the entire
unmarked path is therefore

    R_h(t)=c_h(t)/[h(2-F_t)].                             (SN3)

This full-path observation is stronger than the phase observation in
RDG. It must not be substituted for the latter.

## SN2. The relevant subordinator index is sigma/(sigma+beta)

Let `m=sigma+beta`, `theta=sigma/m in(0,1)`, and let `S_(d-1)` be the
surface area of the unit sphere. The Laplace exponent of Y is

    phi(u)=lambda S_(d-1) integral_0^1
                   (1-exp(-u g(r))) r^(-1-sigma) dr.

Since `g(r)~(a/2)r^m` at zero and g is strictly increasing, the pushed
Levy measure has density asymptotic to

    [lambda S_(d-1)/m] (a/2)^theta y^(-1-theta) dy.

Consequently, by substitution and dominated convergence,

    phi(u)/u^theta -> c_theta,
    c_theta=[lambda S_(d-1)/sigma](a/2)^theta Gamma(1-theta)>0.
                                                               (SN4)

One can verify the domination directly using
`(a/2)r^m<=g(r)<=a r^m` for `0<=r<=1`. These comparisons also show

    phi(u)<=C u^theta                 for all u>0,
    phi(u)>=c u^theta                 for u>=1.          (SN5)

The upper bound at u<=1 uses finite EY_1 and `u<=u^theta`.

Let `Z_h=(Y_t-Y_(t-h))/h^(1/theta)`. Stationary independent increments
and SN4 give convergence in distribution to the positive theta-stable
variable Z with Laplace transform `E exp(-uZ)=exp(-c_theta u^theta)`.
All negative moments of Z_h are uniformly bounded for `0<h<=1`:

    E Z_h^(-r)=h^(r/theta)/Gamma(r)
                    integral_0^infinity u^(r-1)exp(-h phi(u))du<=C_r.
                                                               (SN6)

Split at u=1 and use SN5. For each `0<p<theta`, the fractional-moment
formula and SN5 likewise give

    E Z_h^p<=C_p.                                      (SN7)

For completeness, the formula is
`E Y_h^p=[p/Gamma(1-p)] integral_0^infinity
(1-exp(-h phi(u)))u^(-p-1)du`; insert
`1-exp(-h phi(u))<=min(1,Ch u^theta)` and split at `h^(-1/theta)`.
SN6--7 imply uniform integrability of both parts of log Z_h (use
a positive and a negative moment, and then a smaller exponential
power to control their tails). Hence

    E log Z_h -> E log Z,       |E log Z|<infinity.      (SN8)

## SN3. Exact leading logarithmic cost

For y>0,

    -y<=log((1-exp(-y))/y)<=0.

Since `E(Y_t-Y_(t-h))=h EY_1`, SN8 implies

    E log(1-exp(-(Y_t-Y_(t-h))))
       =(1/theta)log h+E log Z+o(1).

Take logarithms in SN2--3. For every fixed t>0,

    E[-log R_h(t)]
       =(beta/sigma)log(1/h)+C_t+o(1),                (SN9)

where the finite constant is

    C_t=EY_t+E log(2-exp(-Y_t))-E log Z.

There is no missing endpoint factor: `EY_(t-h)->EY_t` and the
whole-population denominator in SN3 is evaluated at the fixed t.
Moreover `R_h<=c_h/h<= (Y_t-Y_(t-h))/h`, so SN7 gives

    E R_h^p<=C_p h^(p beta/sigma) ->0,     0<p<theta.

The elementary bound `log_+ r<=r^p/p` shows that the positive log
part vanishes. Therefore SN9 also yields

    E log_- R_h(t)=(beta/sigma)log(1/h)+C_t+o(1).        (SN10)

Thus the coefficient beta/sigma in a full-path lower-tail estimate
cannot generally be improved using the thinning calculation alone.
For a bounded positive receiver near zero, beta=d, recovering d/sigma.
Making the integrable receiver more singular permits any beta>0 and
an arbitrarily small positive leading coefficient.

## SN4. Why this is not an endpoint obstruction

Let rho be the original phase occupation. The phase recent density is

    b_h(t,z)=E[c_h(t)/h | (t,Z_t)= (t,z)],

and the phase old density relative to rho is
`E[2-F_t | (t,Z_t)=(t,z)]`. Conditional averaging can substantially
increase the typical recent density. Jensen gives upper estimates on
its negative logarithm; it gives no lower estimate transferring SN10
to that phase ratio. Conditioning further only on current position,
or applying the fixed rational velocity observation, loses still more
path information.

In particular the independently reconstructed additive theorem SDE
in `stable_diagnostic_labeled_entropy.md` bounds the relevant recent
endpoint entropy uniformly in h, retaining the complete NON-A CLOCK
but not its Gaussian marks. There is no conflict with SN10: the full
unmarked path here reveals those marks, and SN10 is a different
logarithmic functional with the old path measure as reference.

The source set in this calibration is the entire spacetime, so there
is no transverse source escape or readable spatial label. It is an
actual stable-law sharpness example for an intermediate path estimate,
not an admissible counterexample to the original Holder estimate.

## Next use

When using the all-mark inverse-density result, distinguish the cost
of recovering rare finite births from a fully observed jump history
from the actual physical transport or label communication cost.
To improve SN10 at the endpoint level one must exploit information
lost by the phase observation, as SDE does through independent lower
Gaussian activity. A sharp pathwise log coefficient alone cannot
settle the unrestricted entropy gate.
