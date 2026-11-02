# The focal inverse clock is a state coefficient on the selected extreme law

Date: 2026-11-02. Author: /root/direct_contact.
Status: auxiliary theorem using the audited EOS stopped-future conclusion.
It strengthens FSI's clock interface; it does not prove propagation of
absolute continuity or the exact Holder target.

Dependencies: EOS, `rank_extreme_occupation_sourced_uniqueness.md`
(initial audited blob `fe96093eb5ff81840b0ddfdd509d852e04a2dad4`, later
scope clarification `3f0538e8451315384d70d951d44146c414594a29`); FSI,
`direct_focal_source_clock_interface.md`,
`ccad54eb529e6ea33e84f3f44f9fce2c343b0871`; PSC and SEB as cited there.
All laws, source marks, partners, and charts below are recomputed from
the selected extreme feedback law. A universal right-process family
is not assumed.

## FCS1. Precise setting

Use one fixed nonnegative compact velocity test eta and its deterministic
partial cumulative chart

 S_t(x)=x+U_eta(t,x),       Q(t,S_t(x))=x.

Along each actual upper source cohort, stopped before its prescribed
band/buffer/horizon exit, SEB and PSC give

 y_t=S_t(X_t),
 dy_t=(V_t+G_eta(t,X_t))dt+dN_t,
 V_t+G_eta(t,X_t)>=b>0,                         (FCS1)

where N is continuous increasing. Thus y is continuous strictly
increasing and its inverse physical clock tau(y) is continuous and
1/b-Lipschitz on the open level interval of that cohort. Almost every
level therefore has a common two-sided derivative

 alpha_y=d tau(y)/dy in [0,1/b].                (FCS2)

The source is the genuine constant-rate annular channel attached to
the selected law. Its source times tau_j are enumerated as actual
stopping times. The cohort restriction at birth is measurable at that
source. Future paths are never replaced.

EOS7--8 says that at every bounded randomized stopping rule in this
marked filtration, the entire actual future phase segment is
conditionally independent of the enlarged past given physical
(t,X_t,V_t). This is the only new input beyond FSI.

## FCS2. Sampling a typical level is a genuine physical stopping rule

First fix a source index j and a bounded deterministic level interval
I. Reveal an independent uniform level Y in I initially. After the
j-th birth, stop on first reaching Y, provided Y lies strictly between
the cohort's birth and exit levels; otherwise use the cemetery value.
Equivalently one may form the first hitting rule and retain the
past-measurable event that it occurs in the cohort interior. By strict
continuity of y, on that event

                  y_tau=Y.                    (FCS3)

For fixed paths, the inverse clock is Lipschitz, so its two-sided
derivative exists for Lebesgue almost every Y in the interior. Fubini
therefore proves this at almost every actual sampled event. Birth and
exit levels themselves have zero uniform-level probability.

The left difference quotients of tau(Y) use only past hitting times.
Consequently their limit alpha is measurable at this physical stop.
The right difference quotients are Borel functions of the actual future
phase segment and the current physical state: start at the present
level S_tau(X_tau), and take the future first hitting time of that
level plus h. For sufficiently small h, the cohort is still in its
open band and before its exit, so this is the same inverse clock.
The derivative is independent of the source index or past remaining
age cap. Outside the event where the limit exists, define and clamp
that future functional to [0,1/b]. This makes a bounded Borel future
functional F satisfying

                  F=alpha almost surely        (FCS4)

under the interior level-sampling measure.

The assertion about a future functional uses only the deterministic
chart S and the future first phase path. It does not require a
right derivative of S in ambient space, a spatial derivative of the
feedback row, or a new independent partner after the stop.

## FCS3. A variable measurable from both sides is a state variable

Let Z=(X,V). By EOS, for every bounded past test H at this stop and
bounded future functional F,

 E[H F | tau,Z_tau]
       =E[H | tau,Z_tau] E[F | tau,Z_tau].        (FCS5)

This formula is understood on the actual finite birth measure of the
sampling rule, including its interior restriction. Apply it with
H=alpha and F from FCS4. Since alpha=F, it gives

 E[alpha^2 | tau,Z_tau]
          =E[alpha | tau,Z_tau]^2.               (FCS6)

Hence alpha=A(tau,Z_tau) almost surely, for a Borel version A of its
conditional mean. The bound 0<=A<=1/b is retained.

One Borel version can be used for all source cohorts and all bounded
level windows of this fixed chart. To see this, mix the countably
many source indices and integer level windows with strictly positive
summable weights, using an independent initial selector. The resulting
sampling rule is still a bounded randomized physical stopping rule.
Its sampling measure dominates each of the constituent measures up
to its positive weight. The same argument produces one A on their
union. Exhaustion then gives, for the actual source-cohort level
occupation,

             d tau(y)=A(tau(y),X_tau(y),V_tau(y))dy.       (FCS7)

Equality is dy-almost everywhere for almost every retained cohort.
There is no claim about states outside that occupation support.

The marked source filtration is important. The future-independence
input is for the actual selected feedback martingale problem and its
legal independent at-jump marking. Averaging an arbitrary adapted
row would not establish FCS5.

## FCS4. The crossing share is also a state coefficient

By FCS1 and FCS7, the continuous crossing measure along a cohort obeys

 dN(y)=[1-(V_tau(y)+G_eta(tau(y),X_tau(y)))A(tau(y),Z_tau(y))]dy.
                                                               (FCS8)

The bracket is nonnegative and at most one. Thus both the physical
time share and the partner-crossing share of the focal level clock
are Borel state coefficients on actual cohort occupation. This is a
pathwise Radon--Nikodym conclusion; it does not identify the crossing
share with a formula involving ambient derivatives of Q on a singular
receiving set.

## FCS5. Closed focal martingale equation with a possibly zero speed

Choose c larger than the temporal Lipschitz bound for Q, as in FSI,
and use the quantitatively invertible base transformation

 z=Q(t,y)-ct,       W=V-c,       t=T(z,y).

The Borel inverse gives a focal state coefficient

 a(y,z,W)=A(T(z,y),Q(T(z,y),y),c+W),
                         0<=a<=1/b.             (FCS9)

The transformed feedback row is the Borel function

 k^f(y,z,W,w)=bar k(T(z,y),Q(T(z,y),y),c+W,w).

The actual time-changed stopped paths have drift and jump compensator

 dz=W a(y,z,W)dy,
 dW has compensator a(y,z,W) k^f(y,z,W,w)nu(dw)dy.          (FCS10)

This follows from the same optional time-change calculation as FSI,
now with the previously predictable clock slope identified as a state
coefficient. Bounded jumps and bounded physical duration make the
velocity martingales and their optional time changes integrable.
The row retains increment evenness, but its lower floor is multiplied
by a and can vanish.

Let rho be the finite actual born-cohort occupation measure in
(y,z,W), beta its birth measure, and e its true stopped exit measure.
For every compact smooth test phi, the exact closed weak equation is

 integral [partial_y phi
       +a(W partial_z phi+L_(k^f) phi)] d rho
                  + integral phi d beta-integral phi d e=0.      (FCS11)

Here L_(k^f) acts in W with the source-state row k^f; no receiver
symmetry or hidden adjoint simplification is used. FSI gives a
bounded full-phase density for beta after the genuine diffuse mark
is translated before averaging the incoming history.

Writing p=a rho, this can be displayed distributionally as

       partial_y rho+partial_z(W p)
                       =(L_(k^f))^*p+beta-e.          (FCS12)

The whole-graph property only puts p, the physical-time-weighted
occupation, on W=u(T(z,y),Q(T(z,y),y))-c. It does not put all of rho
there. Regions where a=0 can carry level-clock occupation without
physical-time occupation.

## FCS6. Exact remaining gate

The new conclusion is that FSI's scalar speed is genuinely a state
coefficient on the actual selected cohort law, rather than an
unidentified history-dependent predictable coefficient. It does not
supply any positive lower bound for a, nor does it propagate absolute
continuity from beta to p or rho.

The formal smooth-coordinate identity

              a=q/(c+W-Q_t)

remains justified only on the actual portion where the Lipschitz
chart is differentiable in the needed ambient sense (in particular
on a suitable absolutely continuous occupation component). FCS3
does not make ambient almost-everywhere derivatives valid on a
singular path occupation.

A concrete remaining question is therefore whether the actual
nonnegative solution of FCS11, with the bounded full-phase birth
from FSI and the intrinsic strictly increasing physical clock, can
have its entire active measure p on one velocity graph while the
actual row has its uniform small-mark floor. This is a stronger,
closed-state interface than a generic history-dependent-clock model,
but it is not answered here. Generic cone-current locality or a
small second-moment endpoint estimate does not answer it either.
