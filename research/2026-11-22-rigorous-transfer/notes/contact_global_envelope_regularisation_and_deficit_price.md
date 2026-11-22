# Global phase envelope: a.e. transport identity and deficit-sensitive collision price

Date: 22 November 2026. Author: `/root/contact_envelope`.
Status: **written auxiliary theorem; independent audit requested**.
The exact unrestricted target remains open. This note removes the smooth
moving-face premise from JPF at each declared classical stage and improves
its collision price near the top of the obstacle. It does not give an
ABP estimate, source-law communication, or a uniform classical-stage
Hessian estimate.

## 1. Inputs and scope

The exact preceding sources inspected are:

* JPF, `research/legacy-root/notes/2026-10-25/joint_phase_face_transport_20261025.md`,
  Git blob `e4702895d9025952dde867f98f5cd5ec82574feb`.
* ACI30, `research/2026-11-18-afternoon-continuation/notes/forecast_angular_contact_envelope_source_interface.md`,
  Git blob `24e659d24516e5728b6b85f8c781940508091718`.
* JPE34, `research/2026-11-20-duality-regularisation/notes/mollification_joint_phase_envelope_final_check.md`,
  Git blob `26fa2b1055d94d51794700d700c45b106509166f`; J5 audit
  `fc83cc7a1d32353f66bf31951db5cf151db4c896`.
* ACH34, `research/2026-11-20-duality-regularisation/notes/mollification_actual_source_contact_height_transfer.md`,
  Git blob `35bb207c4373f797db340e3c4b72c469944bbd08`; audit
  `83ba1f9fed05024bd44f7d0ff59a787fba2bd36a`.

Set n=2d and z=(x,v). Fix a compact time interval I, 0<sigma<2,
0<lambda<=Lambda and a constant linear kinetic drift b(z)=Bz,
with B(x,v)=(v,0), or B(x,v)=(-v,0) for reversed time.
Write Y=partial_t+b dot grad_z. Let Q(t) be a C1 positive definite
matrix satisfying Q'+B^T Q+QB=0, and q(t,z)=z^T Q(t)z/2.
Thus Yq=0. Its smallest eigenvalue is bounded away from zero on I.

Let f:I times R^n -> [0,M] be continuous and, locally in all phase
variables, C1 in time and C2 in phase, with these derivatives continuous.
Only local derivative bounds at this fixed classical stage are assumed.
For every source point at which the PDE is invoked, all velocity
receivers are the actual bounded values of this same f. A bounded
extension in spatial variables is auxiliary data, not an extension of
the original PDE. The PDE need hold only at the genuine contacts used.

Put g=q-f, Gamma=conv_z(g), U=q-Gamma, and W=U-f.
At a legal genuine contact y=(X,V), suppose a row k(t,y,w), even in w,
satisfies lambda<=k<=Lambda and

    Yf(t,y) <= L_k f(t,y) + A(t,y) - B_f(t,y),       (1)
    B_f>=0,
    L_k a(y)=(1/2) int delta_w^2 a(y) k(t,y,w) nu(dw),
    nu(dw)=|w|^(-d-sigma) dw.

This is a pointwise contact hypothesis. An essential bound on A is not
silently evaluated on a possibly singular contact selection. If only a
viscosity/Pucci inequality with a bounded source is available, one may
apply the version below without B_f using the maximizing even Pucci
row; retaining the original B_f requires the actual pointwise (1).

## 2. Attainment and individual contact localization

For every (t,z), there are m<=n+1, theta_i>0, sum theta_i=1 and y_i
such that

    z=sum theta_i y_i,
    Gamma(t,z)=sum theta_i g(t,y_i),
    g(t,y_i)=ell(y_i),  ell<=Gamma<=g,              (2)

where ell is one common supporting affine function to Gamma at z.
Moreover

    q-M <= Gamma <= q,
    0<=f<=U<=M,
    |Q(t)^(1/2)(y_i-z)| <= 2 sqrt(2M).            (3)

Here and below a zero-amplitude case M=0 is immediate.

Proof of attainment. The lower bound q-M makes Gamma finite and gives
quadratic coercivity. One can define Gamma(z) by minimizing int g dmu
over probability measures with mean z. A minimizing sequence has a
uniform second moment bound. It is tight; its first moments are uniformly
integrable, so a weak limit has the same mean. The quadratic lower bound
and lower semicontinuity give an attained minimum. This infimum is convex
in z, is bounded above by g using delta_z, and dominates every convex
minorant by Jensen; it is therefore Gamma.

Choose a supporting affine ell to this finite convex Gamma at z.
The minimizing measure is supported on {g=ell}, because g-ell>=0
and its integral is zero. This set is compact by quadratic coercivity.
Caratheodory's finite-dimensional convex-hull theorem replaces that
measure by at most n+1 points of the same contact set with mean z.
Since g=ell there, the resulting measure still realizes the envelope.

For the individual bound write p=grad ell and c=inf(q-ell).
The global inequality ell<=q implies c>=0 and

    q(y)-ell(y)=(1/2)|Q^(1/2)(y-Q^(-1)p)|^2+c.

At z this difference is U(z)<=M, and at each y_i it is f(y_i)<=M.
The triangle inequality proves (3), independently of theta_i.
In particular contacts above a compact sender set and a compact time
interval stay in one fixed compact set.

## 3. Spatial C1,1 and time differentiation without smooth moving faces

Gamma and U are locally C1,1 in phase, uniformly for t in a compact
subinterval at this fixed classical stage. They are jointly locally
Lipschitz in (t,z). Their phase gradients are jointly continuous.
For almost every (t,z), every attained representation (2) satisfies

    partial_t Gamma(t,z)=sum theta_i partial_t g(t,y_i),
    grad_z g(t,y_i)=grad_z Gamma(t,z),
    YU(t,z)=sum theta_i Yf(t,y_i).                (4)

The classical-stage C1,1 constant is allowed to depend on local second
derivatives of f. No uniform derivative bound for the original solutions
has been inferred.

Proof. Fix a compact sender neighborhood. By (3), its active contacts
and their sufficiently small common translations lie in one compact
set K. For an active representation at z, translated contact points
give admissible competitors at z+h and z-h. Consequently

    0 <= delta_h^2 Gamma(t,z)
       <= sum theta_i delta_h^2 g(t,y_i)
       <= C_K |h|^2.                             (5)

Convexity supplies the first inequality, and local C2 bounds on g give
the last. A convex locally semiconcave function is C1,1 locally: this
also follows directly by applying the midpoint inequalities to one-
dimensional restrictions and polarizing their distributional Hessians.
Thus 0<=D_z^2 Gamma<=C_K Id in distributions, and its gradient has a
locally Lipschitz representative. U=q-Gamma has the same local C1,1
regularity and D_z^2 U<=Q in distributions.

For t,s close, freeze an active representation for Gamma(t,z).
It is an admissible competitor at s, whence

    Gamma(s,z)-Gamma(t,z)
      <= sum theta_i[g(s,y_i)-g(t,y_i)] <= C_K |s-t|.

Interchanging s,t proves local time Lipschitz continuity. Together with
the spatial bound this gives joint local Lipschitz continuity. Locally
uniform convergence of the convex functions Gamma(t,.) and the uniform
local spatial C1,1 estimate give joint continuity of their gradients.

At a time-differentiability point (t,z), freeze ANY active representation.
The differentiable function sum theta_i g(s,y_i) lies above Gamma(s,z)
and agrees at s=t. Their derivatives at t are therefore equal. Every
g(t,.)-ell has an interior minimum zero at y_i, so grad g(t,y_i)=p,
where p=grad Gamma(t,z). Since b is linear,

    b(z) dot p=sum theta_i b(y_i) dot p.

Combining these identities and Yq=0 proves (4). Rademacher's theorem
supplies the required joint almost-everywhere differentiability set.
Neither moving vertices nor differentiability of a coefficient row
has been used.

## 4. Full receiving gaps and the sharpened collision comparison

At each active contact set

    D_i=int W(t,X_i,V_i+w) k(t,y_i,w) nu(dw)>=0.   (6)

This full receiving integral is finite. Near zero, W is C1,1, nonnegative
and vanishes at y_i with gradient zero, hence W(y_i+(0,w))=O(|w|^2).
At infinity W is bounded by M. The same argument makes every generator
of f and U used below finite. At the contact,

    L_k f(y_i)=L_k U(y_i)-D_i.                   (7)

Let L_lambda denote the constant row lambda. Put
q_v=||(Q(t))_vv||, e_i=M-f(t,y_i), delta=M-U(t,z), and
gamma=1-sigma/2 in (0,1). Then

    sum theta_i L_(k_i) U(y_i)
      <=L_lambda U(z)
        +C_(d,sigma)(Lambda-lambda) q_v^(sigma/2)
                                      sum theta_i e_i^gamma
      <=L_lambda U(z)
        +C_(d,sigma)(Lambda-lambda) q_v^(sigma/2) delta^gamma.
                                                        (8)

Proof. Jensen at the shifted barycenters in (2) gives, for EVERY w,

    sum theta_i delta_w^2 U(y_i) <=delta_w^2 U(z).

The excess beyond the baseline lambda is bounded above by

    (Lambda-lambda)/2
         int sum theta_i (delta_w^2 U(y_i))_+ nu(dw).

Semiconcavity D^2U<=Q and the global bound U<=M give simultaneously

    (delta_w^2 U(y_i))_+
       <=min(w^T Q_vv w, 2[M-U(y_i)])
       <=min(q_v |w|^2,2e_i).                   (9)

If e_i=0 the expression vanishes. Otherwise split at
r_i=(2e_i/q_v)^(1/2). Direct radial integration gives

    int min(q_v|w|^2,2e_i) nu(dw)
      = |S^(d-1)| 2^gamma [1/(2-sigma)+1/sigma]
                         q_v^(sigma/2) e_i^gamma.

This retains all receivers, including the tail beyond r_i; it is not
a discarded-tail approximation. The exact contact identity is

    delta=sum theta_i e_i
             +(1/2)sum theta_i|Q^(1/2)(y_i-z)|^2. (10)

Concavity of r^gamma and (10) imply sum theta_i e_i^gamma<=delta^gamma.
This proves (8). In the constant-row case Lambda=lambda the excess
vanishes exactly, as it should.

Combining (1), (4), (7) and (8), at almost every legal (t,z), gives

    (Y-L_lambda)U(t,z)
      <= C_(d,sigma)(Lambda-lambda) q_v^(sigma/2)
                                         [M-U(t,z)]^gamma
         +sum theta_i A(t,y_i)
         -sum theta_i B_f(t,y_i)-sum theta_i D_i.  (11)

The inequality holds for every active representation whose contacts
are legal and satisfy (1). It is also a distributional inequality on
an open region where these hypotheses and a common bounded A hold,
after discarding the favorable nonnegative terms if no measurable
contact representation has been selected. If those terms are retained
under integration, use a specified Borel active representation; the
finite-stage compact contact multifunction also admits such a choice.

Equation (11) is the substantive improvement over JPF3.5: its contrast
price vanishes with the actual ENVELOPE deficit, not merely with the
quadratic. The statement includes the full original contact birth and
full receiving gap with their favorable signs.

## 5. Native exponential specialization and limits of propagation

For ACH's G=exp(-alpha F/2), after explicit time reversal, M=1 and
(1) has A=alpha G A_original/2 and B_f equal to the full nonnegative
convex exponential chain remainder. Thus (11) retains both negative
terms rather than losing them in a constant error. Every contact must
still be within the original classical source region; (3) is a sufficient
finite-stage legality test on expanding native domains with a fixed Q.

For Q(t)=q Q_bar(t) on a fixed bounded time interval, the upper error
has scale C q^(sigma/2) delta^(1-sigma/2). The orientation is essential:
(11) gives (Y-L_lambda)delta>=-R, hence

    (-Y+L_lambda)delta<=R.

Thus an upper Dynkin comparison uses the constant-row process running
BACKWARD in the physical time of (11), with phase drift -b and stable
velocity generator L_lambda. It does not use the forward Y process.
On a declared backward time slab with the required initial/terminal and
exit values, discarding the two favorable terms and paying source
C alpha leads to the scalar upper majorant

    delta' <= C q^(sigma/2) delta^(1-sigma/2)+C alpha,

where the prime denotes increasing elapsed time of that backward process.

With alpha=0, its nonzero outgoing solutions have scale
delta(t)~q t^(2/sigma). Thus the contact variance bound delta/q has
scale t^(2/sigma), not the divergent q^(sigma/2-1) from the earlier
constant-error ledger. This is an improved UPPER-BOUND mechanism,
not a proof that the actual kinetic envelope deficit obeys a scalar
ODE along an unspecified path. A valid semigroup/stopping comparison
must retain its own initial/terminal and spatial boundary conditions.

If a source measure has int(1-G)dmu=O(alpha), the original ACH contact
variance remains O(alpha/q) on that very measure. After propagation,
one may use only the deficit actually paid by the new inequality.
No O(1) original-height resource is transferred to a changed law merely
because its bounded exponential feature stays close to one.

## 6. Remaining obligation and next test

The finite-stage nonsmooth-face interface is now supplied in the stated
regularity and global-extension scope. A complete target proof still
needs a quantitative connection between these envelope fields/contact
laws and the two original complementary cohorts. In particular, closeness
of contact phases cannot be substituted into the varying native obstacle
using an unproved uniform modulus.

The next concrete test is whether the retained B_f and D_i terms pay the
interaction of two complementary envelopes. Their own original contact
heights and the exact identity (10) should be used, rather than replacing
a contact source by a contact-set indicator or by Lebesgue measure.
The bounded-source premise and all actual time/space/velocity faces
remain part of any later propagation argument.
