# Wide-row near-cap exits: exact native ratios and the true receiver interface

Date: 2026-11-18 UTC. Author: /root/receiving_exit.
Identifier: **WRD28**, version 2.
Version 2 strengthens the transport ratio to every active hinge
by using the shifted curvature directly. Exact version 1 is preserved.
Status: proved sender/continuous-receiver estimates and a precise
large-jump terminal-test interface. The complete signed Gaussian
current is not closed.

The key distinction is between a predictable native compensator
and an actual marked receiver. The latter is not silently replaced
by its sender.

## 1. Actual SBR law and normalized correct coordinate

Use SBR28 v1, blob 9cebeda3f0951d201b2f6ed53ee7a56c8be97306,
at fixed alpha and classical j before taking limits. The original
comparison row lies in [lambda,Lambda]. The actual common auxiliary
row lies in [q_lo,q_hi], with

    0<q_lo<lambda,       q_hi>Lambda.

Fix the unchanged original bit, and use its correct stopped
coordinate a_I. Normalize

    u=a_I/delta in [0,1],       d=1-u.

On the active branch write a=delta-g, with the exact SBR shifted
field g. Before a near-cap stop d<2eta, eta<1/6, this is a smooth
classical branch. Let

    u_t=u_0+M_t+K_t

be its actual bounded submartingale decomposition. The compensator
K is continuous and increasing; before the near-cap stop it has
its classical drift density. Assume E d_0<=epsilon.

The phase law and original bit continue unchanged when the
feature/compensator is stopped. Every threshold receiver is the
actual phase value, including overshoots and box exits.

For a mark w, put

    D_g=delta_w^2 g,
    D_u=delta_w^2 u,
    R>=0,       delta D_u=-D_g+R.

SBR's exact drift lower bound is

    dK/dt >=(1/(2delta)) int [
        (lambda-q_lo)(D_g)_+
        +(q_hi-Lambda)(D_g)_-
        +q R]nu(dw).                                  (WRD1)

The selector error and original classical source were already
paid in SBR's deterministic barrier. No new approximation error
is discarded in WRD1.

## 2. Adverse continuous transport is a small part of K

At every active sender, the original comparison gives directly

    T u >=(1/(2delta)) int k D_g nu.

Therefore

    (T u)_- <=(Lambda/(2delta))int (D_g)_- nu.         (WRD2)

Combining this with WRD1 yields

    (T u)_- <=r_cont dK/dt,
    r_cont=Lambda/(q_hi-Lambda).                      (WRD3)

This is a pointwise inequality on EVERY actual classical active
branch, not an expected-mass comparison. It does not require
u>=1/2 or a vanishing receiving hinge remainder. At an inactive
u=0 sender, the positive-part material derivative has no negative
part; the same conclusion holds with the usual one-sided/Tanaka
convention. This global version is useful for a multiaffine
increasing majority of several bounded coordinates.

## 3. A large relative downward jump uses exactly q_lo

At a near-cap sender let

    ell(w)=u-u(t,x,v+w)>0

be the actual directional drop. Consider marks with ell>=2d.
The opposite receiver is at most one, so

    D_u<=d-ell<=-ell/2.

Since D_g=-delta D_u+R, it follows that D_g>0 whenever ell>0.
The SBR selector therefore uses q=q_lo EXACTLY on these marks,
including marks reaching the zero feature outside the true box.

Using WRD1,

    q_lo int ell 1_(ell>=2d) nu
           <=r_jump dK/dt,
    r_jump=4q_lo/(lambda-q_lo).                       (WRD4)

The factor four is a safe consequence of the paired normalization;
no orientation of the single directional drop is discarded.

For a fixed threshold a in [eta,2eta], let tau_a be its first
actual passage d>=a, with initially bad points recorded separately.
If that passage is a jump with ell>=2d, then

    ell>=max(2d,a-d)>=2a/3.

Thus its predictable hazard is bounded by

    (3 r_jump/(2a)) dK/dt.                            (WRD5)

In particular, for the event L_a of this large-relative jump exit,

    Pr(L_a)<=C [q_lo/(lambda-q_lo)] epsilon/a.          (WRD6)

Before tau_a, conditional optional sampling gives
E[K_(tau_a)-K_s | F_s]<=d_s<a. Hence the conditional future
probability of L_a is at most C q_lo/(lambda-q_lo). This is
a rare-event bound; it is not a small bound on the SIZE of the
actual unit receiving atom.

The case d=0 is interpreted with ell>0 in the marked event.
There is no division by d in WRD4--6.

## 4. Continuous true receivers do admit an NTE payment

Let X_t>=0 be one genuine integrable future submartingale on the
FULL continued phase filtration. It may be a fixed positive
Gaussian test with its actual PKC clock. Write

    m=E X_H>0,       Ent=E[(X_H/m)log(X_H/m)].

Take an independent threshold uniform on [eta,2eta]. CER28 applies
to d=g/delta on the relevant smooth branch. Its regular-level
non-creeping and critical record theorem, including the finite-
variation case sigma<1, give

    (1/eta) int_eta^(2eta)
       E[X_(tau_a) 1_(continuous first passage)]da
       <=(r_cont/eta) E int_0^(tau_(2eta)) X_s dK_s.   (WRD7)

The record and threshold indicators were only dropped in the
favorable direction. At a continuous receiver the actual phase
value equals the sender limit. Nonzero jumps landing on a regular
fixed level have zero compensator, exactly as in CER28.
Initial removals remain separate.

The stopped K has conditional remaining budget at most 2eta and
mean at most epsilon. Applying NTE to this SAME compensator and
the SAME future test gives

    averaged continuous weighted receiver
        <=4 r_cont m Ent
                       +2 r_cont m epsilon/eta.          (WRD8)

Thus the proposed Lambda/(q_hi-Lambda) gain survives for actual
continuous receivers at the fixed-test scope. No posterior is
independently refitted in this estimate.

If the intended source weight is an optimizer changing with time,
or the derivative along a nonlinear removal secant, its status as
this one X is still a separate obligation.

## 5. Why the large marked receiver has a different interface

WRD4 is a sender compensation estimate. It does not imply

    int q_lo X(t,z+w) ell(w)nu(dw)
                 <=r_jump X(t,z) dK/dt.

The true receiving test may correlate with the mark. Its Gaussian
likelihood ratio is not uniformly bounded.

There is nevertheless an exact optional-projection estimate.
At the actual first-passage time,

    E[X_(tau_a) 1_(L_a)]<=E[X_H 1_(L_a)].              (WRD9)

Let P_a=Pr(L_a)>0. The entropy variational inequality gives,
for every b>0,

    E[X_H 1_(L_a)]
        <=(m/b)[Ent+log(1+P_a(exp(b)-1))].             (WRD10)

Taking b=log(1/P_a) when P_a<1 yields

    E[X_(tau_a)1_(L_a)]
          <=m[Ent+log 2]/log(1/P_a).                 (WRD11)

Alternatively, for r>1,

    E[X_(tau_a)1_(L_a)]
              <=||X_H||_r P_a^(1-1/r).              (WRD12)

These retain the TRUE marked receiving event. EGE may supply a
critical terminal moment for an exact Euler test, but then its
actual normalization and PKC continuation must be used.

The continuous-small-budget NTE formula cannot simply be reused
for the unit jump 1_(L_a). Even if its conditional probability is
small, its size is one. For example take
X_H=1_(L_a)/P_a and its conditional-expectation martingale.
Then m=1, Ent=log(1/P_a), and the receiving expectation in WRD9
equals one. A proposed bound C P_a(Ent+1) would tend to zero.
This is a probability-space diagnostic, not a claim that every
such terminal variable is an Euler-Gaussian test.

A concave deficit reservoir J=(d/eta)^theta gives, on d>0, the related
sender estimate

    positive large-jump compensator of J
        <=r_jump theta eta^(-theta) d^(theta-1)dK.

Its native concavity compensator pays this unweighted measure.
The actual receiving J jumps may be large, however, and the same
marked-weight issue remains. No small continuous BMO scale for
those jumps is inferred.

## 6. The actual upper-row Gaussian clock remains

PKC28's exact Gramian, applied to a fixed positive LINEAR test,
has

    gamma_lin=C_(d,sigma) q_hi/q_lo,
    c_t=gamma_lin/(T_*-t),

where C_(d,sigma)=exp(1/2) 2d(2+4/sigma)/sigma in its
displayed normalization. Thus

    X_t=exp(int_0^t c_s ds) G_t(Z_t)

is a valid future submartingale. WRD8 and WRD9--12 apply with
this clock retained.

The smaller Euler-homogeneity clock of a powered nonlinear risk
does not automatically become the clock of this fixed positive
test. In particular, sending q_hi upward and q_lo downward
simultaneously makes gamma_lin larger while making r_cont and
r_jump smaller.

The products calibrating a naive balance are

    gamma_lin r_cont
        =C (q_hi/q_lo) Lambda/(q_hi-Lambda),

    gamma_lin r_jump
        =4C q_hi/(lambda-q_lo).

They do not tend to zero in the wide-row limit. This is not a
no-go theorem for a combined current: it records the exact clock
that must be avoided or paid by a new signed argument.

## 7. Remaining mathematical action

The wide row genuinely makes adverse transport and large-relative
drop intensity small compared with its own native compensator.
The continuous receiving part now has a complete fixed-test
terminal-entropy payment. The large marked receiver still needs
its actual positive Gaussian test or a combined signed jump
cancellation; sender domination alone does not pay it.

A promising next test is the COMPLETE concave-deficit/Gaussian
jump expression for the remaining small-relative jumps, together
with the marked large-drop term and the true clock. The separate
ratios above must not be declared a closed exit ledger.

Sources:
SBR28 v1 9cebeda3f0951d201b2f6ed53ee7a56c8be97306;
CER28 v2, receiving_continuous_threshold_exit_domination.md;
NTE28 v1 2e852ea208ba6e584b5c29e85033314994668c4b;
PKC28 v2 1a2f08e4b985937f2b112bac7dd6f3323ccc9841;
SER28 v1 45f9b6d416c4bb2c961f6db35cb2b7f3188280c6.

Fixed deadline: 2026-11-18 04:39:15 UTC.

Version 1 is preserved at
../versions/receiving_wide_row_near_cap_true_source_ratios_v1.md,
blob dd5e493f2d2ef65daa97ce7fc0b1f4d0379d3350.
