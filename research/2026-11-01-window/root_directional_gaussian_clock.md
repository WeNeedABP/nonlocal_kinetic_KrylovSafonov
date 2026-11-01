# A scalar Gaussian clock in each jump direction

Date: 2026-11-01. Author: `/root`.
Status: exact generator and marking construction, awaiting independent audit.
This changes an auxiliary clock representation, not the physical law.

## DGC1. Polar Gaussian decomposition

Put sigma=2s, alpha=sigma/2. Let omega_d be the area of S^(d-1), u_d
its probability surface measure (equal masses at -1,+1 for d=1), and
gamma_q the scalar Gaussian density of variance q. Substitution gives

    integral_0^infinity q^(-1-alpha)gamma_q(r)dq
      =c_sigma |r|^(-1-sigma),
    c_sigma=2^alpha Gamma(alpha+1/2)/sqrt(pi).

Thus the following is an exact identity of nonzero increment measures:

    |w|^(-d-sigma)dw
      =C_d,sigma integral u_d(dtheta) integral_0^infinity q^(-1-alpha)dq
                         integral_R gamma_q(r)dr delta_(r theta)(dw),
    C_d,sigma=omega_d/(2c_sigma).                       (DGC1)

The factor one half accounts for (r,theta) and (-r,-theta). For an
actual predictable multiplier k_z(w) in [lambda,Lambda], even in w,
define

    a_z(theta,Q)=integral k_z(r theta)gamma_Q(r)dr,
    p_(z,theta,Q)(r)=k_z(r theta)gamma_Q(r)/a_z(theta,Q). (DGC2)

The notation z can retain the complete past. The density p is even,
normalized, and between lambda/Lambda and Lambda/lambda times gamma_Q.
In particular its mean is zero and its variance is comparable to Q.
No full-process first moment is assumed.

## DGC2. A deterministic clock without rejected-zero endpoint atoms

Set

    A_z(theta,Q)=integral_Q^infinity a_z(theta,u)u^(-1-alpha)du,
    A_z(theta,Q_z(theta,q))=q^(-alpha)/alpha.           (DGC3)

A is continuous strictly decreasing from infinity to zero, so the
inverse exists and is measurable (test its inequalities at rational Q).
The bounds give

    lambda^(1/alpha)q<=Q_z(theta,q)<=Lambda^(1/alpha)q. (DGC4)

Comparison of upper tails shows that q->Q pushes q^(-1-alpha)dq
to a_z(theta,Q)Q^(-1-alpha)dQ. No derivative of measurable a is used.
Consequently a deterministic clock of intensity

    C_d,sigma dt u_d(dtheta)q^(-1-alpha)dq

with endpoint r distributed by DGC2 at Q=Q_z(theta,q), and physical
increment r theta, recovers exactly k_z(w)|w|^(-d-sigma)dw dt.
There is no null endpoint atom. Centered smooth-test increments have
mean O(q) near zero by evenness and bounded Gaussian tilt; alpha<1
makes this integrable. The q clock above any positive cutoff has
finite rate. Symmetric annular drift remains zero.

## DGC3. Marking an existing actual law

This is a representation of an ALREADY EXISTING pure-jump actual law,
not an existence theorem for arbitrary measurable kernels. At each
physical jump w, choose its two polar representations equally and
attach Q using the disintegration of DGC1--2. Conditional on w the
factor k_z(w) cancels from the scalar-Q conditional density. Transform
Q to q using DGC3. Fresh marks can be attached on an enlarged space.

The resulting marked compensator is the deterministic (theta,q)
intensity times the normalized actual endpoint kernel p. The clock
projection consequently has deterministic Poisson compensator. On
finite clock sets its conditional exponential formula identifies the
Poisson random measure with independent future increments relative to
the enlarged causal filtration; countable exhaustion handles its
sigma-finite intensity. The physical path is unchanged.

Conditional scalar endpoints can still depend on earlier physical
innovations through z. They are bounded even Gaussian tilts, NOT
independent additive Gaussian summands of the physical endpoint.

## DGC4. A possible use of a one-dimensional heat inequality

For one fixed nonzero phase direction e, scalar Gaussian convolution
along e acts separately on its affine lines. A scalar common-prior
entropy inequality with constants uniform over finite positive pairs
therefore applies fiberwise to positive ambient densities by Fubini.
Singular priors require its stated approximation/disintegration
convention; no off-support ratio is invented.

At an actual physical jump e=(0,theta). A future jump transported to
an earlier physical time instead has an oblique direction of the form
e=(ell theta,theta), up to the forward/reflected convention. Rescaling
the line coordinate preserves a full stable-scale ratio, but changes
upper-q cutoffs and their coarse errors, which must be tracked.

A one-dimensional stable-integrated Bregman theorem could thus apply
direction by direction under DGC even in higher velocity dimension.
This uses directional clock-conditioned entropy, not entropy after
averaging isotropic Gaussian observations. FBR's different isotropic
constants would not contradict it: forgetting direction changes the
nonlinear entropy functional.

This does not establish the actual kinetic comparison. An impending
physical q atom can change future accepted births, so its incoming
terminal recent pair contains a q-dependent response. A q atom added
at the terminal time leaves all preterminal births unchanged, but its
heat direction at an earlier state is oblique. The negative deletion
term and the expensive terminal heat term occur at different physical
states. Their same-law comparison is an additional unproved bridge.
The infinite-clock limit and coarse tail are additional obligations.

## Next action

Audit DGC1--3 and the scalar heat theorem. Then write the complete
two-time moving-directional-clock balance, retaining the physical and
terminal derivatives separately. Only an estimate paying their exact
source, response, and observation terms could advance the full target.
