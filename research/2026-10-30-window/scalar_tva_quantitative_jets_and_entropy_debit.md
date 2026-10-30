# Quantitative jets for the TVA equation, and the angular entropy scale debit

Date: 2026-10-30. Author: /root/scalar_defect.
Status: complete auxiliary estimate and explicit limitation of its available
rate; independent reconstruction requested. This is not a closure of the
unrestricted kinetic Holder problem.

## TJR0. Sources and exact scope

The following sources were read in full at the repository's initial head:

- TVA, two_sided_classical_viscosity_approximation_20261027a.md,
  blob 4ea38731d3b7478b40173aba2bde5e2674200c79.
- TRC, two_sided_approximation_receiving_compacts_20261027a.md,
  blob 2d24c74775559c122ae5a6a56065a4d7b00a1d0d.
- QOC, quantitative_order_continuation_radius_20261027a.md,
  blob a16a82478a9de4c5cff30a9a867580817b200959.
- Its separate TVA reconstruction,
  quantitative_continuation_tva_audit_20261027a.md,
  blob c03de72498d78119c6d9cc90ddb03e5ac36ea13f.
- ARE, research/2026-10-28-window/
  entropy_approximation_angular_remainder_entropy.md,
  blob 80f27c89b8ba4381093aac254b18ec0273b12e6d.

A targeted inherited-tree search found QOC's second-barrier-jet bound,
but no quantitative high-jet estimate for the single TVA solution.
TVA5 proves qualitative smoothness by a Gronwall induction. The favorable
linearization below improves that induction: its highest derivative does
not incur an exponential in the finite jump intensity.

All estimates below are at fixed order 0<sigma<2. Uniformity on a compact
order interval [sigma_-,sigma_+] inside (0,2) is also valid. Constants
may depend on that interval, dimension, ellipticity, the fixed smooth
cutoff functions, and the explicitly retained geometric parameters.
No differentiability of the original measurable kernel is used.

## TJR1. Positive linearization with a nonpositive potential

Work on [0,T] after the moving-coordinate change y=x-tv. A velocity
increment j becomes the phase increment e_t(j)=(-tj,j). Write

    D_j W(y,v)=W((y,v)+e_t(j))+W((y,v)-e_t(j))-2W(y,v).

The baseline A_t is the full constant stable generator from TVA5.
Let N_epsilon=int_{|j|>epsilon}nu(dj)<infinity, and put

    F_+(W)=c_sigma int_{|j|>epsilon}p_eta(D_j W)nu(dj),
    F_-(W)=-c_sigma int_{|j|>epsilon}p_eta(-D_j W)nu(dj),
    G(W)=F_+(W)-F_-(W)>=0.

Here p_eta(r)=r beta(r/eta), with the fixed nondecreasing smooth beta
of TVA. In particular p_eta'>=0,

    ||p_eta'||<=C,
    ||p_eta^(l)||<=C_l eta^(1-l),  l>=2,                (TJR1.1)

and |p_eta(r)|<=|r|. The TVA equation is

    partial_t W=A_t W+F_-(W)+theta(t,z,W)G(W)+q(t,z,W).

Its coefficient functions obey

    theta_r<=0,
    q_r=theta_r(2H+A+B)<=0,                            (TJR1.2)

because the correction functions A,B and the source bound H are
nonnegative. All coefficients here are already in moving coordinates.

The Frechet derivative of the nonbaseline right side at W, applied to
a bounded function h, is exactly

    L_{t,W} h+c_{t,W} h,                              (TJR1.3)

where

    L_{t,W} h
      =c_sigma int_{|j|>epsilon}
          [theta p_eta'(D_j W)
             +(1-theta)p_eta'(-D_j W)] D_j h nu(dj),

    c_{t,W}=theta_r G(W)+q_r<=0.                      (TJR1.4)

The coefficient in the paired integral is nonnegative and uniformly
bounded by C c_sigma. It may depend on the point, time and increment;
no regularity or independent Markov assertion is needed for its
maximum principle.

Consequently any bounded classical solution of

    partial_t h=(A_t+L_{t,W})h+c_{t,W}h+R

satisfies

    ||h(t)||_infinity
      <=||h(0)||_infinity+int_0^t||R(s)||_infinity ds. (TJR1.5)

Indeed the right side is a spatially constant supersolution for h and
for -h. The positive stable convolution evolution plus the bounded
positive finite-jump perturbation gives comparison, as in TVA5. The
nonpositive potential helps this comparison. The finite rate is used
for construction, but is absent from the multiplicative factor in
(TJR1.5).

This does not assert that the nonlinear evolution is derivative
contractive: explicit space dependence of theta and q still forces the
derivatives. It identifies that forcing correctly.

## TJR2. A polynomial bound for three phase derivatives

Take K>=2 to dominate the following quantities on the whole time slab:

1. the value bound of W and the C_b^3 norm of its initial datum;
2. N_epsilon and eta^(-1);
3. every mixed derivative partial_z^beta partial_r^l theta and q with
   |beta|+l<=3, for the value range actually attained by W.

Fixed structural factors such as c_sigma can be absorbed into K.
Let X_k(t) denote the maximum of the sup norms of all phase derivatives
of W of order at most k, with the value norm already bounded separately.

For each multiindex beta of length k=1,2,3, differentiate the equation.
The terms containing a derivative of W of exact order k are precisely

    (A_t+L_{t,W})D^beta W+c_{t,W}D^beta W.

All other terms contain only derivatives of W of order at most k-1.
There is no transport commutator in these coordinates, and D_j commutes
with every phase derivative. Faà di Bruno's formula, (TJR1.1), and the
finite measure of {|j|>epsilon} give the deliberately coarse bounds

    ||R_1||<=C K^3,
    ||R_2||<=C K^4(1+X_1)^2,
    ||R_3||<=C K^5(1+X_1+X_2)^3.                     (TJR2.1)

For example, a differentiated p_eta term contains N_epsilon times
eta^(1-l) times a product of l lower derivatives. A differentiated
theta factor has norm at most K, and its undifferentiated G factor has
norm at most C N_epsilon||W||<=C K^2. A differentiated q term has norm
at most K times a polynomial in lower derivatives. These observations
cover the largest factors in (TJR2.1); the remaining finitely many terms
have lower powers.

Apply (TJR1.5) successively. Enlarging constants that depend only on
dimension and fixed cutoffs gives

    X_1<=C(1+T)K^3,
    X_2<=C(1+T)^3 K^10,
    X_3<=C(1+T)^10 K^35.                             (TJR2.2)

The exponents are harmless overestimates, not optimal estimates.
Transforming back to original phase coordinates costs at most
C(1+T)^3 at third order. Thus

    ||w||_{C^3_{x,v}}<=C(1+T)^13 K^35.               (TJR2.3)

The differentiations are legitimate for the smooth solution already
constructed by TVA. Alternatively they apply to the smooth Picard
approximants on local intervals, followed by the same comparison bound.
This is an a priori refinement of the existing construction, not a new
existence theorem.

## TJR3. Dependence of K on the prescribed barriers

Let a,b be the corrected TVA barriers, with b-a>=2tau. Put

    J=2+||a||_{C^5_{x,v}}+||b||_{C^5_{x,v}}
         +||Ta||_{C^3_{x,v}}+||Tb||_{C^3_{x,v}}
         +H+tau^(-1)+epsilon^(-1)+eta^(-1).           (TJR3.1)

All these norms are whole-space norms on the construction slab; moving
coordinates add powers of 1+T.

Every mixed derivative of theta(z,r)=Theta((r-a)/(b-a)) of total order
at most three is bounded by a fixed polynomial in J. Derivatives need
only be estimated where Theta is nonconstant, where r lies between a
and b; outside this region the derivative vanishes.

The forcing corrections are

    A=zeta psi(Ta-P^+a-H),
    B=zeta psi(P^-b-Tb-H),

with the fixed smooth psi from TVA. Its derivatives of positive order
up to three are bounded, and its value is at most C(1+|r|). A derivative
of order at most three of the baseline stable operator applied to a
barrier is bounded by its phase C^5 norm and C^3 norm: use a quadratic
second-difference bound at small marks and boundedness at large marks.
For the finite nonlinear part, differentiate under its finite measure
and use (TJR1.1). Thus the C^3 norms of A,B, and then the mixed C^3 norms
of q, are bounded by a fixed polynomial in J.

The initial datum is (a+b)/2. Therefore there are finite constants C,N,
independent of alpha, tau and the particular barriers, for which

    K<=C(1+T)^N J^N,
    ||w||_{C^3_{x,v}}<=C(1+T)^N J^N.                 (TJR3.2)

The second occurrence of N may be enlarged. This is the useful form of
the quantitative improvement: the high jets of the single interpolating
solution depend polynomially on the input jets and inverse finite-cutoff
parameters, rather than exponentially on the finite jump rate.

For the TVA cutoff choices one may take, with structural small constants,

    epsilon=min(1,[c tau/(1+||D_v^2a||+||D_v^2b||)]
                                                        ^(1/(2-sigma))),
    eta=c tau epsilon^sigma.                         (TJR3.3)

They pay both errors in TVA3.3. The logarithms of their inverses are
therefore bounded by a fixed multiple of the logarithms of the barrier
jets and tau^(-1).

## TJR4. What QOC then gives as alpha tends to zero

Fix a bounded normalized construction cylinder and fixed order interval.
Suppose the bounded profile has Euclidean modulus exponent

    kappa=alpha/(1+sigma_+)

with a structural modulus constant, as supplied by QOC's sharp-profile
localization on a fixed radius. Let 0<tau<1/4 be the requested value and
one-sided source accuracy.

QOC3 constructs envelopes with Lipschitz/semiconcavity bound

    B<=C tau^(-2/kappa)

on fixed geometry, and mollifies them at radius

    delta_env=(tau/(C B))^(1/theta_0),
    theta_0=1-sigma_+/2>0.                            (TJR4.1)

Consequently

    log(2+delta_env^(-1))
       <=C kappa^(-1) log(C/tau).                    (TJR4.2)

Every fixed-order derivative of a mollified bounded envelope is bounded
by its value norm times a fixed power of delta_env^(-1). The spatial and
velocity patches add polynomial factors. The velocity patch radius is
polynomial in tau^(-1), and Ta costs only one further derivative and
that radius. Therefore (TJR3.1)--(TJR3.3) give

    log(2+||w||_{C^3_{x,v}})
       <=C alpha^(-1) log(C/tau).                    (TJR4.3)

This is uniform for fixed geometry and structural value/modulus bounds.
More generally the right side must retain the logarithms of the
radius, value/modulus constants and inverse geometric margins. For a
shrinking time margin, one must choose both the envelope displacement
and convolution radius inside that margin. If its inverse logarithm is
O(alpha^(-1)log(C/tau)), this additional choice is still within the same
rate, provided the other geometric coefficients have only fixed-power
dependence on that margin. An arbitrary unquantified dependence on a
margin is not silently absorbed into C.

For tau=alpha^p with fixed p>0, the available upper bound is

    log(2+||w||_{C^3})<=C_p alpha^(-1)log(1/alpha).
                                                               (TJR4.4)

This improves the naive derivative-Gronwall upper bound, which could
be exponential in an already exponentially large finite jump rate.
It does not give a polynomial jet bound in alpha^(-1).

## TJR5. Smooth selector rows: angular reference and logarithmic cost

Consider the SSN selector, at a fixed point and time where w is smooth,

    q_w(j)=m-a S(w) H(D_j w/[alpha eta_0(t) m_0(j)]),
    m_0(j)=min(|j|^2,1),

where H is the fixed bounded Lipschitz soft sign and eta_0(t)>0 is the
deterministic time weight. On a fixed time slab suppose eta_0 is bounded
below. For j=r theta with r<1, Taylor's theorem gives

    D_{r theta}w/r^2
       =theta^T D_v^2w theta+O(r ||D_v^3w||).          (TJR5.1)

The angular row

    q_0(theta)=m-a S(w)
                  H(theta^T D_v^2w theta/[alpha eta_0(t)])

has the same ellipticity bounds. Its remainder obeys

    |q_w(r theta)-q_0(theta)|
       <=C min(1,r L),
    L=(1+||D_v^3w||)/(alpha inf eta_0).               (TJR5.2)

Hence its small-mark critical square cost is bounded by

    int_{|j|<1}|q_w(j)-q_0(j/|j|)|^2 |j|^(-d)dj
       <=C[1+log_+ L].                               (TJR5.3)

Indeed integrate min(1,L^2r^2)dr/r. For the actual-entropy ARE1.2
weight, the large-mark tail costs only a structural constant. Thus on
each fixed slab the available entropy upper bound for this smooth
selector row is at most

    C[1+T+T log_+ L].                                (TJR5.4)

No angular regularity is needed. The row may depend on phase and time.
This is an application on the SAME actual law.

The fixed-horizon integrability hypotheses of ARE1 are retained here.
For example, one may assume a finite initial beta moment in the range
used there, or first condition the sharp-family initial law to its
compact phase box. The initial-data constants enter (TJR5.4); a smooth
selector row alone is not asserted to bound them.

This finite-horizon entropy statement is different from ARE6's uniform
GLOBAL logarithmic row norm, whose large-mark requirement is stronger.
One can localize or separately handle the large-mark part for the
finite-horizon entropy statement; no global restart bound is inferred
from (TJR5.3) alone.

Insert (TJR4.3). For tau=alpha^p, the available entropy constant is
O(alpha^(-1)log(1/alpha)). Nothing here proves that the true entropy is
that large; it is the quantitative guarantee furnished by this route.

## TJR6. Why the current rate does not close the sharp contradiction

There are two distinct unpaid interfaces.

First, TVA/TRC do not preserve the exact sharp Holder seminorm. Uniform
value error tau gives only the tolerant modulus

    |w(z)-w(z')|<=|U_alpha(z)-U_alpha(z')|+2C tau.

At observation radius exp(-s), the useful deficit in the original
sharp modulus is of order alpha s. Thus keeping the original fixed-s
classifier requires at least tau=O(alpha), and retaining its leading
coefficient without an added loss requires tau=o(alpha). Merely taking
tau to zero without comparison to alpha does not suffice.

Second, suppose optimistically that a valid subsequent argument charged
only alpha times the entropy in (TJR5.4). With the available estimate,
this would still leave an upper-bound debit of order log(1/alpha) for
tau=alpha^p. Such an upper bound does not tend to zero and cannot prove
the desired contradiction.

If approximation and source errors instead replace the small budget by
alpha+tau, the corresponding sufficient bound has the scale

    [(alpha+tau)/alpha] log(C/tau).                   (TJR6.1)

Taking tau=alpha log(1/alpha) worsens this expression to logarithmic
square order, and already spoils the fixed-s classifier. Within this
displayed algebra, the small-tau minimizer is of order
alpha/log(1/alpha); its value remains of order log(1/alpha).
This optimization concerns the AVAILABLE bound only. It is not a lower
bound on an actual occupation entropy and is not a counterexample to a
better approximation or cancellation theorem.

A separate elementary diagnostic explains why the modulus alone cannot
promise polynomial smoothing scales. A worst-case C^kappa function
has a local smoothing error of size delta^kappa (for instance a clipped
|x|^kappa cusp). To guarantee error tau from that modulus alone requires
delta on the order of tau^(1/kappa). For kappa proportional to alpha
and tau comparable to alpha, its inverse logarithm has order
alpha^(-1)log(1/alpha). A polynomial delta=alpha^M does not give a
vanishing worst-case error. The cusp diagnostic is not asserted to
solve the ancient extremal sandwich or retain the two anchors.

The exact remaining opportunity is therefore a new consequence of the
PDE/ancient two-anchor geometry: a better approximation on the relevant
actual occupation, a sharper source-error mechanism, or a cancellation
that removes the logarithmic coefficient budget. The polynomial
high-jet refinement above alone does not supply any of these.

