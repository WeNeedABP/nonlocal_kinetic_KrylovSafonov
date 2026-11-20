# JPE34 — Full phase convexification: recovered identity and exact remaining gate

**20 November 2026, final targeted probe. Author checked; independent
delta review requested. The unrestricted target remains open.** This is
a prior-attempt recovery and a scaling refinement, not a new kinetic
ABP theorem. The complete three sources below were reread in this run.

## 1. Exact earlier work

* JPF, `research/legacy-root/notes/2026-10-25/joint_phase_face_transport_20261025.md`,
  exact **e4702895d9025952dde867f98f5cd5ec82574feb**: joint phase
  convexification removes the affine kinetic transport face
  commutator, retains barycentrically transported source, and pays
  the full collision comparison by a transported quadratic.
* ACI30, `research/2026-11-18-afternoon-continuation/notes/forecast_angular_contact_envelope_source_interface.md`,
  exact **24e659d24516e5728b6b85f8c781940508091718**: the full-phase
  active-contact comparison is valid under its explicit attainment,
  differentiability and legal-receiver hypotheses. The bounded smooth
  example u(t,x,v)=-t phi(x) proves that the resulting source cannot
  be replaced by the original source times the contact indicator.
* CTB, `research/legacy-root/notes/2026-10-25/causal_tent_budget_obstruction_20261025.md`,
  exact **9cfefc25be91f20a54bccf1511f7ac46e81d2482**: the canonical
  velocity-causal normal budget alone does not control envelope
  height in any finite projected Lq norm. Its examples do not have
  uniformly bounded original PDE source away from the selected
  contacts. This does not refute the full-phase or full-PDE route.

## 2. What is actually preserved at attained phase contacts

Write z=(x,v), Y=partial_t+v dot grad_x, and let

    M_t(x,v)=(x+t v,v),
    Q_t=M_t^(-T) Q_0 M_t^(-1),
    q_t(z)=(1/2) z^T Q_t z.

Then Y q=0. For a bounded whole-phase auxiliary function
0<=f<=M, let Gamma be the global convex envelope below q-f and
U=q-Gamma. Under JPF's smooth attained genuine-contact hypotheses,
z=sum theta_i z_i and one common full phase supporting gradient give

    Y U(t,z)=sum_i theta_i Y f(t,z_i).             (J1)

The common spatial gradient and affine velocity drift are what cancel
the transport commutator. Velocity-only convexification does not give
J1. No new nonsmooth face-creation theorem is asserted here.

JPF proves, retaining its full nonnegative receiving contact gaps D_i,

    Y U <= L_ell U + C Lambda M^(1-sigma/2)
                         ||Q_vv(t)||^(sigma/2)
                    +sum theta_i h(t,z_i)-sum theta_i D_i. (J2)

Here the original equality is Yf=L_k f+h, and every contact row
is the actual row at z_i. Full velocity tails were paid in that
comparison, not discarded. The whole-phase auxiliary extension and
legality of each contact in the original source domain remain premises.

If the ORIGINAL source is pointwise bounded, |h|<=A at every legal
contact, then its barycentric value in J2 is also bounded by A.
Therefore the earlier failure of an arbitrary projected-source L1
transfer is not, by itself, an obstruction to this bounded-source
specialization. It does not make an illegal boundary contact legal.
For a dual costate the reward includes its actual height price and
the selected-contact pullback has to be retained; it is not the
unchanged original source merely because J1 holds.

## 3. Exact kinetic cost of the transported quadratic

Choose, at the start of an interval of length T,

    Q_0=M diag(R_x^(-2) I, R_v^(-2) I).

Then exactly

    (Q_t)_vv=M [R_v^(-2)+t^2 R_x^(-2)] I.

Since 0<sigma<2, integrating the collision price in J2 yields

    int_0^T C Lambda M^(1-sigma/2)||Q_vv(t)||^(sigma/2) dt
       <=C Lambda M [T/R_v^sigma
                       +T^(1+sigma)/R_x^sigma].    (J3)

Thus its dimensionless smallness conditions are the expected kinetic
short-time conditions. This is an explicit consequence of JPF's
already-paid collision bound, not a new regularity estimate for f.

There is also an exact barycentric contact moment. At an attained
active representation, Gamma(z)=sum theta_i[q(z_i)-f(z_i)] and
Gamma(z)<=q(z)-f(z)<=q(z). Hence

    (1/2)sum theta_i (z_i-z)^T Q_t(z_i-z)
       =sum theta_i q(z_i)-q(z)
       <=sum theta_i f(z_i)<=M.                    (J4)

The moment J4 by itself controls only weighted displacement. The
WHOLE-phase boundedness assumption, however, gives a stronger bound
for EACH contact. This refinement was identified by `/root` after
the first scoped review and is proved next.

Indeed q-M<=Gamma<=q globally. Let ell(z')=Gamma(z)+p dot(z'-z)
be the common supporting affine function, and put z_c=Q_t^(-1)p.
Since ell<=Gamma<=q on the WHOLE phase space, completing the square
gives

    q(z')-ell(z')=(1/2)|Q_t^(1/2)(z'-z_c)|^2+c,
    c>=0.

At the current point q(z)-ell(z)=q(z)-Gamma(z)<=M; at every
genuine active contact q(z_i)-ell(z_i)=f(z_i)<=M. Consequently

    |Q_t^(1/2)(z_i-z)|<=2 sqrt(2M)                (J5)

for EVERY active contact, independently of its weight. Thus a fixed
transported quadratic and a fixed globally bounded extension do keep
all these contacts in a fixed transported ellipsoid. In an expanding
native source domain they are legal once that ellipsoid is contained
in the domain. If the auxiliary extension bound or the quadratic
changes with the native stage, its actual ellipsoid and the J3 price
must be tracked. For a finite-domain envelope, the supporting plane
is only known below q on that domain, so the global square argument
cannot simply be asserted without an interior/boundary justification.

## 4. Remaining obligation

A useful theorem must join J1--J5 to a quantitative contact/normal-
image estimate, with the actual finite time/space/velocity boundary,
legal source contacts, all nonlocal receivers and a return from the
envelope to the original oscillation. No such estimate is proved here.
Global convexification of a sublinear function is constant when it
has a finite convex minorant, and its useful infimum/contact may not
be attained; replacing that by a finite box introduces real faces.
The kinetic transported quadratic avoids that immediate global
degeneracy, but its actual source/boundary/contact-map problem remains.

This recovery rules out rediscovering the already-known affine-face
transport cancellation as a new closure. It leaves a precise positive
question: exploit the bounded FULL original source at all legal
contacts, rather than only the normal budget that CTB shows can lose
the incoming transport information.

Version provenance: exact first candidate
**6d4a7436e054b509884665fff303fbfee7325bef** is preserved in
`versions/mollification_joint_phase_envelope_6d4a743.md`; its scoped
audit is **805c5cc8ea911da9e7b663e7fac6bf81fc232836**. J5 is a new
root-identified improvement and correction of the earlier discussion
of possible remote contacts, not covered by that earlier byte audit.
