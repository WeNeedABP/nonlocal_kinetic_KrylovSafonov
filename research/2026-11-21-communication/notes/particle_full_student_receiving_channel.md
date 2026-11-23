# STR36 — Full Student receivers preserve the bounded-resolvent budget

21 November 2026. Author: /root/height_particles.
The need for this extension and the product inequality were identified
jointly with /root/contact_current. This is a scoped extension of the
audited BRR36, not a new source-age communication theorem.

## 1. A full-tail physical subchannel

Write m=d+sigma and fix ell>0. Let

    rho_ell(u)=c_(d,sigma) ell^(-d)<u/ell>^(-m).

This is a smooth strictly positive probability density on all velocity
space. The triangle inequality gives, for every u,v,

    |u-v| <= |u|+|v|
            <= C_ell <v><u/ell>.

Consequently there is c0=c0(d,sigma,lambda,ell)>0 such that

    j(v)rho_ell(u) <= lambda |u-v|^(-m),
    j(v)=c0<v>^(-m).                                  (F1)

The right side is interpreted as infinity at u=v. This single-point
convention has no effect on the absolutely continuous jump measure.
Thus j(V_-)rho_ell(u)du is a genuine finite-rate thinning of every
original physical full stable row. Source-increment evenness is retained
for the complete row; the selected bookkeeping subchannel itself need
not be even. The unselected complement is never removed from the law.

## 2. BRR's proof does not require receiving compactness

For the actual HSP height and R>0, further thin by

    w_R(H_-) = R^2/(R+H_-)^2.

The expected all-mark receiving measure has the exact product factor

    beta(dt,dx,du,dh)
       =dt xi(t,dx)rho_ell(u)du kappa(t,x,u,dh).        (F2)

The actual post-jump height h can depend arbitrarily on u. No tilt of
rho_ell by that receiving height is performed. Every actual receiving
velocity, including large ones, remains present.

The pointwise BRR estimate

    w_R(h)h' <= 6D_R(h,h')+2R

and the full actual semimartingale concavity debit give, for a probability
parent on a horizon delta,

    int h' beta <= 6 E phi_R(H_S)+(6A+2Rc0)delta
                 <=6R+(6A+2Rc0)delta.                 (F3)

Only the upper rate j<=c0 enters this estimate. In particular no moment
of the receiving velocity is used. Its finite first-moment conclusion
is about the actual limiting auxiliary height, exactly as in BRR, not
an unproved uniform-integrability statement for finite-stage height
marks before a vertical relaxation.

BRR's inverse-rate persistence likewise concerns the sender function

    <V>^(-m)(R/(R+H))^2.

Its full-row generator and singular-height signs do not involve rho.
Therefore the same quantitative rate-persistence and first-event lower
bounds hold with rho_ell once F1 has been fixed.

## 3. The receiving-domain obligation is unchanged

This extension is available only on an actual particle construction
whose full physical row, actual height, and source/exit ledger include
all receivers appearing in F2. If the current construction has only a
compact legal velocity region, a positive Student tail may leave it.
Its true exiting receivers and their height/payment must be retained
under that construction's existing exterior extension or stopped law.
Deleting the tails, projecting them to a boundary, or continuing a
stopped process as though it still had a full stable row is not F1--F3.

The local geometric RLE36 argument may independently use a compact
receiving density supported where its native same-time comparison is
legal. The full Student version here serves source-age arguments that
actually require positive global receiving tails and provide the
matching full-law boundary interface.

## Frozen source

BRR36:
`particle_bounded_resolvent_receiver_and_inverse_rate.md`,
Git blob `ccdb94ff0fec0979e51eb7a9b05972db879b187a`.
Its independent audit:
`../audits/current_audit_bounded_resolvent_receiver.md`,
Git blob `a8b6d886e2d317a744e27f431bd7a1772331534a`.

