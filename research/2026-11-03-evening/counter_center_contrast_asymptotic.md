# The true radial maximum requires contrast of order p^(-3/2)

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete written asymptotic; independent audit requested.
Abbreviation: TCA.

This companion sharpens FSO's center test for HCP's actual power family.
It gives an exact leading constant for the **necessary center contrast**.
It is not sufficient to realize the equation at every phase point and
therefore is not the final contrast threshold for the full family.

## TCA1. The exact one-dimensional radial integral

Fix d>=1 and 0<sigma<2. For 0<p<sigma choose

    theta_p=arctan(1/p),
    sin(theta_p)=1/sqrt(1+p^2),
    cos(theta_p)=p/sqrt(1+p^2).

At a scale r with log(1/r)=theta_p modulo 2 pi, the velocity section
of HCP's profile at x=0 has its **radial derivative** zero at v=0.
For w=r y, let tau=(1/2)log(1+|y|^2). The exact uncut increment is

    [F_r(0,r y)-F_r(0,0)]/r^p
          =sin(theta_p) H_p(tau),
    H_p(tau)=exp(p tau)[cos(tau)-p sin(tau)]-1.              (TCA1)

Its derivative is

    H_p'(tau)=-(1+p^2) exp(p tau) sin(tau).                 (TCA2)

In particular H_p is nonpositive between tau=0 and its first positive
excursion, and its successive positive maxima occur at tau_n=2 pi n,
n>=1, with heights exp(p tau_n)-1.

Define the per-unit-sphere-area positive and negative curvature masses

    P_sigma(p)=sin(theta_p) integral_0^infinity
                         (H_p(tau))_+ W_sigma(tau) d tau,
    N_sigma(p)=sin(theta_p) integral_0^infinity
                         (H_p(tau))_- W_sigma(tau) d tau,
    W_sigma(tau)=exp(2 tau)[exp(2 tau)-1]^(-(sigma+2)/2).     (TCA3)

The radial substitution |y|=sqrt(exp(2 tau)-1) proves these formulas.
The full d-dimensional masses multiply both by S_d=|S^(d-1)|, so their
ratio is independent of dimension. At the regularized center,
`(1/2)delta_w^2 F_r=F_r(w)-F_r(0)` because the section is even.

Let

    D_sigma=integral_0^infinity [1-cos(tau)] W_sigma(tau)d tau,
    A_sigma=(4 sqrt(2)/3) sum_(n>=1)
                          (2 pi n)^(3/2) W_sigma(2 pi n).  (TCA4)

Both constants are finite and strictly positive. Then

    N_sigma(p)->D_sigma,
    P_sigma(p)/p^(3/2)->A_sigma       as p decreases to zero, (TCA5)

and consequently

    N_sigma(p)/P_sigma(p)
              ~ (D_sigma/A_sigma) p^(-3/2).               (TCA6)

The constants in (TCA4) are exact, not fitted numerical values.

## TCA2. Reconstruction of the positive-mass asymptotic

Partition tau>=pi into the intervals
`I_n=[(2n-1)pi,(2n+1)pi]`, n>=1. The remaining interval [0,pi]
has no positive part by (TCA2). On I_n, tau_n is the unique maximum.
For each fixed n, put tau=tau_n+sqrt(p)u. Taylor expansion at the
actual maximum gives, uniformly for bounded u,

    H_p(tau_n+sqrt(p)u)/p -> tau_n-u^2/2.                   (TCA7)

The positive support has width O(sqrt(p)) for this fixed n. Thus

    p^(-3/2) integral_(I_n) (H_p)_+ W_sigma
       ->W_sigma(tau_n) integral_R (tau_n-u^2/2)_+du
       =(4 sqrt(2)/3) tau_n^(3/2) W_sigma(tau_n).           (TCA8)

Here is a uniform summable bound, needed before interchanging the
limit and the infinite sum. For p<=min(1/4,sigma/2), the maximum
height obeys

    exp(p tau_n)-1 <=p tau_n exp(p tau_n).

If p tau_n is smaller than a fixed positive constant, integrating
(TCA2) away from its maximum shows

    H_p(tau_n+u)<=exp(p tau_n)-1-c exp(p tau_n)u^2

throughout the portion of I_n where H_p can be positive. Indeed the
positive excursion is then contained in |u|<pi/2, and
`|sin u|>=2|u|/pi` there; the exponential factors vary by a bounded
factor. The positive-support width is therefore at most C sqrt(p tau_n).
If p tau_n exceeds that fixed constant, the trivial width bound 2 pi
is also at most C sqrt(p tau_n). For all n and p in this range,

    integral_(I_n) (H_p)_+ W_sigma
            <=C_sigma (p n)^(3/2) exp[-(sigma-p)tau_n]
            <=C_sigma p^(3/2) n^(3/2) exp[-sigma pi n].      (TCA9)

On I_n the weight is bounded by C_sigma exp(-sigma tau_n), uniformly
in n>=1. The last sequence after dividing by p^(3/2) is summable.
Dominated convergence applied to the sum proves the positive limit
in (TCA5). The factor sin(theta_p) tends to one.

## TCA3. Negative mass and an equivalent gamma-function constant

For tau near zero, (TCA2) gives |H_p(tau)|<=C tau^2 uniformly for
small p. The weight has size tau^(-1-sigma/2), so this product is
integrable because sigma<2. At infinity, for p<=sigma/2,

    |H_p(tau)| W_sigma(tau)<=C_sigma exp(-sigma tau/2).

Dominated convergence now gives the negative limit D_sigma, since
H_0=cos(tau)-1<=0. The same estimates establish finiteness and positivity
of D_sigma; exponential decay gives finiteness of A_sigma.

There is also a useful exact complex beta-integral formula. For
`Re z<sigma` and z in the domain connected to zero by the integral,

    J_sigma(z):=integral_0^infinity [exp(z tau)-1]W_sigma(tau)d tau
       =z/(2sigma) Gamma(1-sigma/2) Gamma((sigma-z)/2)
                                            /Gamma(1-z/2). (TCA10)

It follows by the same radial substitution and integration by parts
as FSO12; the boundary terms vanish since 0<sigma<2 and Re z<sigma.
The integral at zero is O(tau^(-sigma/2)) and is absolutely integrable.
In particular,

    D_sigma=-Re J_sigma(i),
    P_sigma(p)-N_sigma(p)
               =sin(theta_p) Re[(1+i p)J_sigma(p+i)].        (TCA11)

The exact series/integral definitions in TCA4 remain sufficient for
the proof; (TCA10)--(TCA11) are an independent computational form.

## TCA4. Transfer to the complete cutoff classical family

Keep p fixed before r tends to zero. Let

    r_n=exp[-theta_p-2 pi n]

and use HCP's complete cutoffs. After rescaling w=r_n y, the normalized
full curvature masses at x=v=0 converge to

    S_d P_sigma(p),       S_d N_sigma(p).

The cutoff changes only receivers with |y| tending to infinity.
Its error is bounded by the tail of C(1+|y|^p)|y|^(-d-sigma), which
tends to zero because p<sigma. All true departures are unchanged.
No simultaneous limit in p and r is used here.

At this phase point the transport is zero. If Lambda P_sigma(p) is
strictly less than lambda N_sigma(p), the maximal admissible generator
is at most a negative fixed multiple of r_n^(p-sigma), for every row
in [lambda,Lambda]. The same extremal-continuity argument as in FSO
makes this a lower bound on the **essential** forcing norm on a
positive-measure neighborhood. Since p<sigma, that norm diverges.
Therefore any bounded-forcing realization of this complete family
must satisfy the exact necessary condition

    Lambda/lambda >= N_sigma(p)/P_sigma(p).                 (TCA12)

In particular, for all sufficiently small p it requires

    Lambda/lambda >=c_sigma p^(-3/2).                       (TCA13)

This is a necessary center condition. It does not say that selecting
this contrast makes the equation feasible at the other positions and
velocities. HCP presently gives a complete sufficient condition of
order p^(-(sigma+3)/2). An additional nonzero-velocity receiver-alignment
cost may be responsible for that difference; it is not discarded here.

For each p the original Holder exponent obstruction is still p/q,
and taking p to zero changes the necessary contrast. Equations
(TCA12)--(TCA13) therefore reinforce, rather than bypass, the original
fixed-tuple quantifier requirement.

## Sources and review scope

The full profile and classical realization are in
`counter_high_contrast_power_families.md`; the universal-row/essential-
source justification is in `counter_fixed_contrast_slow_envelope_obstruction.md`.
All asymptotic analysis is supplied above. Any numerical evaluation of
TCA4 or TCA11 is a diagnostic, not a proof premise. Independent audit
is requested for this note.

## Numerical diagnostic (not a proof premise)

The executed script `counter_center_contrast_probe.py` and its JSON output
compare the exact predicted constant with 40-peak floating-point quadrature.
For sigma=0.5,1,1.5 the predicted D_sigma/A_sigma values are approximately
1.1673694468, 10.4470698149, and 117.5197320141. At p=0.001 the computed
p^(3/2) N_sigma(p)/P_sigma(p) values are 1.1654269022, 10.4238052579, and
117.0582744117. The positive-mass quotients P/(A_sigma p^(3/2)) are
1.0024834489, 1.0031633794, and 1.0047214377 respectively. These values
support the analytic asymptotic but provide no certified error bound;
the proof is TCA2--3. The saved JSON records the arithmetic and settings.
