# Independent audit of a quantitative forecast overlap scale

Date: 19 November 2026 UTC. Auditor: `/root/native_law`.

Candidate: `../notes/alternative_quantitative_forecast_overlap_time_scale.md`,
QFM32 version 1, exact Git blob
`a78c3d0dcb9ab2d53086c514b5e2c9d2ab4592fc`.

Verdict: **NO_GAP_FOUND** in the stated nonoptimal quantitative scope.
The complete candidate, complete NDF source
`0f184cb691962419934f90accfa723bed27e1a36`, complete WFM32 source
`f43407fab16c3ccc23b3dbecd9362e0802275c02`, and WFM's independent
audit `6a0b6a0078e7165e1b7e81e59bf52f75cd2572a8` were read. The
following checks reconstruct the argument, rather than deducing a
rate from WFM's qualitative compactness conclusion.

## 1. Density scales and a positive patch

The two laws must be the actual conservative consistent forecast
Markov families of SFS/SHF, as stipulated by the candidate's setup.
An arbitrary selection of martingale solutions is not sufficient
for NDF. On the stated physical interval the clock `l=t/(1-t)`,
the coefficient multiplier, and the spatial Jacobian are uniformly
comparable to their constant-scale counterparts.

NDF's terminal-velocity-valued Fourier estimate gives spatial
derivative bounds of order `t^(-(d+k)(1+sigma)/sigma)` for derivative
order k. WFM's multiplication by the smooth bounded weight psi and
its bounded derivatives adds, for k=1, only a zeroth-order density
term. For `t<=T0<1` it is dominated by the first-order bound.
Thus QFM3 has exactly the asserted powers.

The original upper-row maximal estimate, applied at time zero with
velocity-increment radius one, leaves probability at least one
half when T0 is sufficiently small. On this event original position
and terminal velocity remain in fixed compact sets. The positive
minimum of psi and the lower bound on the first tag's weight give
a fixed positive weighted mass in a fixed position ball. Averaging
then gives the fixed c0 at some point in that compact. The gradient
bound extends the value to a ball of radius `c1 t^P`, with
`P=(d+1)(1+sigma)/sigma`. No measurable selection of these patch
centers is needed to prove the pointwise-in-time overlap lower
bound; the resulting actual common-mass function is measurable.

## 2. The tube is a genuine event of the second law

In the chart, the original terminal velocity is
`V_t=(Y_t-X_t)/(1-t)`. A center path starting at the actual initial
Y, ending at x_t, and with integral `x_t/(1-t)-A0` therefore reaches
the target original position and zero original velocity. Linear
interpolation plus a triangular tent realizes this prescribed
integral with amplitude `O(t^-1)` and Lipschitz constant `O(t^-2)`.
All initial and target positions are in the fixed compact sets.

For `eta=c2 r_t/t`, a uniform eta tube changes the original terminal
position by at most `(1-t)l eta=t eta`. Taking c2 small gives the
claimed spatial inclusion. Terminal Y is within eta of the bounded
endpoint x_t, so terminal V is uniformly bounded and psi has a
fixed positive lower bound on this event. Here P>1, so eta stays
bounded and tends to zero as t tends to zero.

NDF4 constructs the event by resetting inside each of N actual
clock blocks, not by conditioning a channel-removed process and
declaring its drift unchanged. With `H_gamma<=C t^-2`, the two
conditions for a block are paid by

    N>=C max(l H_gamma/eta, l eta^(-sigma),1).

The exact exponents are

    l H_gamma/eta <=C t^-P,
    l eta^(-sigma)<=C t^(-d(1+sigma)),
    sigma(P-1)=d(1+sigma)+1.

Hence N can be chosen at most `C t^-Q`, with Q as in QFM1.
Every block has a dominated finite receiving channel of rate
`c ell_* eta^(-sigma)`. The original-law pre-jump survival and the
common strong Markov post-receipt maximal estimate each retain
their fixed positive factor. Thus the block probability is at
least `c l eta^(-sigma)/N`, and this is bounded below by
`c' t^(Q-d(1+sigma))`. The large fixed choice of N also makes this
quantity admissibly small. These facts hold for all `0<sigma<2`;
there is no unproved continuous-path support assertion at sigma<1.

Taking the product over the N blocks gives exactly an exponential
lower bound of order
`exp[-C t^-Q(1+log(1/t))]`. Weighting the terminal event by psi
and the positive second tag weight only changes its fixed constant.

## 3. Conversion to overlap and source scope

On the first density's positive patch, the second density is at
most `M_t=C t^(-d(1+sigma)/sigma)`. Increasing C to ensure
`M_t>=c0/2` gives the pointwise inequality

    min(f0,f1)>=(c0/(2 M_t)) f1.

Integrating over the patch and using the actual tube probability
proves QFM9. All constants are uniform over `t in [T/2,T]`, so
integrating in the original physical time supplies the extra T
and proves QFM2. Separate forecast rows are allowed because the
argument uses only each law's own uniform NDF estimate and genuine
tube event. It never glues future paths from two different rows.

The final comparison correctly uses WFM's receiving margin and
actual source-box loss. For any fixed T the displayed positive
margin is sufficient for a native source debt tending to zero.
A polynomial upper debt bound as T tends to zero cannot by itself
beat this particular guaranteed exponential lower scale. This is
not an upper bound on actual overlap and is not an obstruction to
a sharper communication proof. No original-source defect upper
bound or resolution of the unrestricted target follows.
