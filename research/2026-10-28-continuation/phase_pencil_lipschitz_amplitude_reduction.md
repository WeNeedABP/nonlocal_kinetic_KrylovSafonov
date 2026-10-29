# Reduction of the exact target to base-Lipschitz amplitudes

Date: 2026-10-28. Authors: `/root/lph_audit` and `/root`, who
independently developed the extremal-selection and localization steps.
Status: complete auxiliary candidate; independent audit requested.
All Lipschitz constants constructed here are individual and may diverge.
This is useful only for estimates UNIFORM in those constants.

## LAR1. Compact-profile selection lemma

Write sigma=2s in (0,2), `b=(t,x,v)`, and
`nu(dw)=|w|^(-d-sigma)dw`. Let K be a compact equation-base cylinder
contained in an open classical region. Suppose g is bounded, is C1
in (t,x), C2 in v with jointly continuous classical jets, and has
compact velocity support on a neighborhood of K's (t,x) projection.
All velocity derivatives there are bounded individually. Extend g in
base variables slightly beyond the compact sets used below if needed;
only an interior compact restriction will be used.

Suppose its extremal sandwich is

    M^- g-H <= Tg <= M^+ g+H                         (LAR1.1)

on K, where T=partial_t+v.grad_x, H>=0, and the extremal kernels have
even amplitudes between lambda and Lambda. For every epsilon>0 there
is an even measurable amplitude a_epsilon(b,w) in [lambda,Lambda],
Lipschitz in ALL base variables b uniformly over w!=0 on K, such that

    |Tg-I_(a_epsilon)g| <= H+epsilon on K.            (LAR1.2)

It can be extended as a globally base-Lipschitz amplitude without
changing its values on K or its interval/evenness properties. The
associated stable kernel is `a_epsilon(b,w) nu(dw)`. No approximation
of the original arbitrary Borel kernel is asserted or needed.

The statement also holds on the closure of an interior cylinder when
(LAR1.1) is originally known almost everywhere: the extremal operators
and Tg below are continuous, so the sandwich extends to that closure.

## LAR2. Continuous near-extremal amplitudes and their mollification

Put

    q_b(w)=[g(t,x,v+w)+g(t,x,v-w)-2g(t,x,v)]/2,
    omega(w)=min(|w|^2,1).

On the relevant compact base neighborhood,

    |q_b(w)| <= A omega(w),
    integral omega(w) nu(dw)=C_(d,sigma)<infinity,    (LAR2.1)

with an individual finite A. The map `b -> q_b(w)/omega(w)` is
uniformly continuous uniformly over w!=0. For |w|<=1 this follows
from the integral Taylor formula and joint uniform continuity of
D_v^2 g on the receiving compact set. For |w|>=1 it follows from
uniform continuity of g, including its compact velocity support.
This does not require mixed third derivatives or any uniform bound
across a failure sequence.

Choose a continuous Lipschitz cutoff chi_delta from R to [0,1],
equal to zero on (-infinity,-delta] and to one on [delta,infinity).
Set

    A_delta^+(b,w)
       =lambda+(Lambda-lambda) chi_delta(q_b(w)/omega(w)),
    A_delta^-(b,w)=lambda+Lambda-A_delta^+(b,w).

These amplitudes are even in w, uniformly continuous in b uniformly
in w, and lie in [lambda,Lambda]. The extremizers differ only where
`|q_b(w)|<=delta omega(w)`, hence

    |I_(A_delta^+)g-M^+g|
      +|I_(A_delta^-)g-M^-g| <= C delta.              (LAR2.2)

Mollify A_delta^+ in the BASE variables with a nonnegative compactly
supported smooth mollifier at a sufficiently small radius, and define
the minus amplitude as its complement. Use only the available open
base neighborhood; equivalently extend the amplitudes boundedly first
and choose a radius smaller than the distance of K from its boundary.
The resulting a^+,a^- preserve evenness and [lambda,Lambda], are
globally Lipschitz in base on K uniformly in w, and approximate the
preceding amplitudes uniformly there. By (LAR2.1), their operators
approximate uniformly as well. We can arrange, for any eta>0,

    |Q-M^+g|<=eta,       |P-M^-g|<=eta,
    Q=I_(a^+)g,         P=I_(a^-)g.                 (LAR2.3)

Both P,Q are continuous in b by dominated convergence. They need not
retain the ordering P<=Q after approximation; the next step does not
assume that ordering.

## LAR3. A continuous selector, including coincident endpoints

Let R=Tg. The sandwich and (LAR2.3) imply

    dist(R,[min(P,Q),max(P,Q)]) <= H+eta.            (LAR3.1)

Indeed the unordered interval has an endpoint at most M^-g+eta and
an endpoint at least M^+g-eta.

For gamma>0 put Delta=Q-P and define

    theta(b)=clip_[0,1]( Delta(R-P)/(Delta^2+gamma) ). (LAR3.2)

This is continuous even where Delta=0. It is the unique minimizer
over theta in [0,1] of

    |R-P-theta Delta|^2+gamma theta^2.

Comparing with an exact distance-minimizing theta gives

    |R-P-theta Delta| <= H+eta+sqrt(gamma).          (LAR3.3)

Extend theta continuously into a neighborhood of K and approximate
it uniformly there by a Lipschitz function theta_l with values in
[0,1]. For example a bounded continuous extension followed by a
positive mollifier has these properties. Since Delta is bounded,
the error `|(theta_l-theta)Delta|` can be made arbitrarily small.
Set

    a_epsilon=(1-theta_l)a^-+theta_l a^+.

This amplitude is base-Lipschitz uniformly in w, even, and remains
in [lambda,Lambda]. Choose eta, sqrt(gamma), and the final mixture
error with sum less than epsilon. Equations (LAR3.3) and linearity
of the operator prove (LAR1.2).

For a global base extension one may first work on a slightly larger
compact cylinder, then blend with the constant (lambda+Lambda)/2
using a smooth base cutoff equal to one on K. This preserves all
interval and symmetry constraints and gives a finite global base
Lipschitz constant. Values of g outside the chosen base neighborhood
are immaterial to the target equation on K.

## LAR4. Localize an original instance without uncontrolled forcing

Let f be an arbitrary bounded classical solution in the COMPLETE
authoritative target. Write M=||f||_infinity and H=||h||_infinity.
Choose a small fixed kinetic scale r>0 depending only on sigma and
the fixed interior margins. Around any interior target point choose
a Galilean cylinder of scale r whose enlarged spatial and velocity
balls of rescaled radius three remain inside the original classical
region. Take its top time T strictly below 1 and its bottom time
T-r^sigma strictly above zero. For points approaching time 1, the
top time may approach 1; the scale r remains fixed. A concrete choice
for a reference time t_* is

    T=t_*+min(r^sigma/8,(1-t_*)/2).

The reference point then lies in the rescaled interior time range,
and a fixed small neighborhood below it does also. The cylinder has
a classical open neighborhood because each individual T is below 1.
Galilean spatial displacements are bounded using |v_*|<=1/2, so r
can be fixed independently of the original solution and reference
point. The rescaled source has bound r^sigma H and the rescaled
function F retains the whole-velocity bound M.

Take smooth rescaled cutoffs chi_x,chi_v equal to one on B_2 and
supported in B_3. Define

    g(t,x,v)=chi_x(x) chi_v(v) F(t,x,v)

on that enlarged classical region and extend by zero in phase outside
the supports. On the unit equation cylinder, g=F and Tg=TF. At its
receiving velocities of magnitude at most two the functions also
agree. Any changed receiving velocity has distance at least one from
the current |v|<=1. Consequently, for the ORIGINAL rescaled kernel,

    |I_k g-I_k F| <= C_(d,sigma,Lambda) M.           (LAR4.1)

This is a tail estimate. No velocity-cutoff commutator is estimated
at transition bases, and no derivative of F enters its constant:
all equation bases are inside the region where the cutoffs equal one.
The spatial cutoff contributes no transport derivative there either.

Thus g is globally phase-classical with compact phase support on the
time strip, and on the whole closed unit equation cylinder it obeys
the extremal sandwich with

    H_loc <= r^sigma H+C M.                          (LAR4.2)

The jets of g are bounded individually on a neighborhood of that
cylinder. An additional time cutoff outside the equation strip can
be used when constructing global base extensions; it is identically
one near the equation strip. Original exterior values have been
replaced only at the paid tail distance in (LAR4.1).

Apply LAR1 with arbitrarily small epsilon. The SAME localized function
g now solves an equation with a base-Lipschitz stable amplitude and
source bounded by `r^sigma H+C M+epsilon`. Its values near the original
reference point are unchanged.

## LAR5. Exact uniform-estimate and failure-sequence consequence

Suppose the target's structural interior Holder estimate has been
proved for all classical instances whose amplitudes are base-Lipschitz,
with constants independent of the size of their finite Lipschitz norm.
Apply that estimate to each g above, using the same structural scale r.
Let epsilon decrease to zero. It gives the same local exponent and
a constant times M+H on every resulting interior patch.

Every sufficiently close pair of points in the original target's
interior lies in one such patch: use the later time as reference,
center the phase patch at one endpoint, and use the bounded central
velocity to compare the Galilean spatial displacement with Euclidean
distance. The closeness threshold is a fixed positive number depending
only on r,sigma and the interior margins. Pairs farther apart are
controlled directly by 2M divided by that fixed distance to the
Holder exponent. Therefore the COMPLETE unrestricted estimate follows,
with structural constants only.

Contrapositively, any failure of the exact target yields a failure
sequence with base-Lipschitz amplitudes and globally phase-classical
localized functions, while retaining bounded source/supremum norms
up to one fixed structural factor. The Lipschitz norms may diverge
without restriction. This is a reduction of the UNIFORM problem,
not an estimate depending on coefficient regularity.

The same local selection can be applied directly to ROR's growing
compact classical profiles: their already paid tail/source errors
are included in H_loc, and epsilon_j can be chosen to tend to zero.
Thus it is compatible with the sharp-failure route when no additional
coefficient-class constraint must be preserved.

This construction does NOT preserve arbitrary preassigned constraints
such as position independence, a particular focal phase, angular row
budgets, or a shared baseline. It selects a new coefficient through
the particular classical function. Its uses must be limited to the
unrestricted base class or to a separately checked compatible class.
