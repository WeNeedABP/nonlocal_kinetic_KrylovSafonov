# A spatial focal clock makes the velocity noise nondegenerate

Date: 2026-11-02. Author: /root/direct_contact.
Status: exact auxiliary source-cohort interface. The remaining singular
spatial transport is retained. No receiving density theorem is claimed.

Dependencies: PSC, SEB, FSI (`ccad54eb529e6ea33e84f3f44f9fce2c343b0871`),
FCS (`9dc315e88a3cfe07050297bd4f02e9b47810d531`), and the selected
actual EOS feedback law. The chart and all cohorts are recomputed from
that law, with its actual annular source and actual continuations.

## FSC1. A stronger available band is explicit

Let S_t(x)=x+U_eta(t,x), x=Q(t,y), and |Q_t|<=L. Choose c>L.
Retain an upper actual source band and stop before leaving a strictly
larger velocity buffer so that throughout every retained segment

             0<w_0<=W_t=V_t-c<=w_1<infinity.             (FSC1)

The allowed annulus/truncation must actually contain this source band.
It is a stronger choice than merely separating V from the support of
eta. Also retain the original physical position, time and age exits.
All exits below are those actual stops.

The focal spatial coordinate is

             z_t=X_t-ct.

It is absolutely continuous and strictly increasing, with

             dz_t=W_t dt.                               (FSC2)

Its inverse physical clock theta(z) is therefore bi-Lipschitz on the
traversed interval and satisfies

           d theta/dz=1/W_theta(z),
                      1/w_1<=d theta/dz<=1/w_0.         (FSC3)

This identity is the elementary inverse theorem for an absolutely
continuous function whose derivative is bounded above and below. It
does not require differentiability of the partial cumulative chart.
Hitting a prescribed focal level is a true physical stopping time.

## FSC2. The noise is uniformly comparable in this clock

Put Y_z=S_theta(z)(X_theta(z)) and keep W_z=V_theta(z)-c.
By FSI's quantitatively invertible base map,

        theta(z)=T(z,Y_z),
        X_theta(z)=Q(T(z,Y_z),Y_z).                       (FSC4)

The optional time-change theorem applied to the actual stopped
velocity martingale gives zero velocity drift and compensator

 [bar k(T(z,Y_z),Q(T(z,Y_z),Y_z),c+W_z,w)/W_z]
                                               nu(dw)dz. (FSC5)

Thus the velocity row remains increment even, retains the same
bounded jump support, and has small-mark lower and upper bounds
lambda/w_1 and Lambda/w_0. These constants are strictly positive.
No degenerate clock factor remains in the velocity generator. The
change of clock has not changed any receiving state or future path.

The phase-dependent row is Borel on actual occupation. EOS supplies
conditional actual future kernels at these physical stopping rules;
no universal off-support right-process family is needed.

## FSC3. The spatial coordinate retains a positive singular current

SEB gives, in physical time,

 dS_t(X_t)=(V_t+G_eta(t,X_t))dt+dN_t,

with N continuous increasing on the upper separated band. Therefore

 dY_z=b(z,Y_z,W_z)dz+dN^z_z,
 b(z,y,W)=[c+W+G_eta(T(z,y),Q(T(z,y),y))]/W.         (FSC6)

Here N^z=N composed with theta is continuous increasing. The separated
band makes b bounded above and bounded below by a positive constant.
N^z need not be absolutely continuous with respect to dz. Its expected
finite mass on the stopped cohorts is supplied by the actual partner
clock estimate; it is not an independent control.

The common deterministic Lipschitz time coordinate is retained exactly:

                   d[T(z,Y_z)]=(1/W_z)dz.               (FSC7)

In particular there is no additional singular part on the right of
FSC7. One cannot replace its left side by ambient derivatives of T
at a singular path occupation without proving the required trace.
The identity is a pathwise composition identity already known from
FSC4, not an illicit ambient chain rule.

## FSC4. Bounded full-phase birth and full ordinary graph occupation

FSI proved that the genuine marked birth measure has bounded density
in (z,y,W), after translating the diffuse velocity mark before
averaging the incoming history. Calling this measure beta, its bound
is the same FSI bound involving the incoming eta lower bound, mark
upper density, and c-L. Reordering the coordinates to use z as time
does not change that measure.

Let mu be the actual cohort occupation measure obtained by integrating
dz along each retained trajectory, and let n be the corresponding
positive measure obtained by integrating dN^z, retaining (z,Y,W).
The true exit measure is e. All are locally finite on the buffered
source window.

Unlike the level-clock formulation FCS, there is now no vanishing
weight in the ordinary occupation: dz=W dt with W in [w_0,w_1].
The whole physical graph therefore implies

 mu is carried by
   W=u(T(z,y),Q(T(z,y),y))-c.                            (FSC8)

This says nothing about the velocity support of n. Crossing times
sample a different clock and may carry off-graph phase states.

For every smooth compact test phi(z,y,W), finite variation in Y and
Itô's formula in W give the exact weak equation

 integral [partial_z phi+b partial_y phi+L_(k/W)phi]dmu
       +integral partial_y phi dn
       +integral phi d beta-integral phi de=0.           (FSC9)

The singular spatial current is positive and directed in increasing y.
It is not dropped, averaged into b, or treated as a bounded drift.
The generator in FSC9 uses the source-state row in FSC5 and no receiver
symmetry. The birth and exit faces are both present.

## FSC5. What the reparameterization resolves and leaves

This exact interface has bounded full-phase birth, uniformly
nondegenerate even velocity noise, and an ordinary graph carrying
all dz occupation. Its remaining extra object is the continuous
positive singular y-current n, coupled to the same deterministic
partial-cumulative geometry by FSC7 and to the actual partner law.

Uniform velocity noise by itself does not establish receiving
absolute continuity in the presence of that current. Treating n as
arbitrary would also lose substantial actual-law information. EOS/SCF
can identify its actual future kernel and compare it to the genuine
source kernel on any proved overlap of their phase measures. Such
an overlap or a new bound on n relative to the bounded full-phase
birth is still needed; it is not a consequence of FSC9 alone.

The precise next question is whether the actual positive crossing
current in FSC9, with its common Lipschitz time coordinate FSC7 and
its two-sided even-source counterpart, can support a full graph
ordinary occupation after bounded full-phase births. The present
note isolates this question without a zero-speed coefficient in the
velocity operator, while preserving the singular current where the
original degeneracy moved.
