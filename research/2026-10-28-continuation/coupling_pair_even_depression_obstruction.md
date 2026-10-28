# Zero-velocity obstruction and a contrast budget for smooth log profiles

Date: 2026-10-28. Author: /root/final_coupling_audit.
Status: exact necessary conditions for the PCS/PSR safe controlled
log-generator criterion. These are not obstructions to the original
PDE, to all couplings, or to arbitrary smooth profiles at fixed contrast.

Use the notation and actions of
`coupling_pair_strict_log_power_equivalence.md`. For periodic C2 psi
on the projective circle, define its centered even part

    e(theta)=[psi(theta)+psi(-theta)]/2-psi(0).

At z=0, S=1, theta=0, b_0=b_1=0. Thus kinetic transport contributes
exactly zero, while every centered velocity increment and every
selected pair increment sees only

    g(eta)=log S(eta)+e(theta(eta)).                     (EDO1)

In particular the entire odd part of psi disappears at this state.
The residual contribution is

    (Lambda-lambda) integral g(eta)_+ |eta|^(-1-sigma)deta.

For a finite target u!=0 the selected contribution is

    (lambda 2^(sigma+1)/sigma) g(u)/|u|^sigma.          (EDO2)

The optional PSR favorable reflection contributes

    lambda 2^sigma integral min(g(eta),0)m_{-u}(eta)deta,

where 0<=m_{-u}(eta)<=|eta|^(-1-sigma). At u=0 both selected
and reflection contributions vanish. The reflection-only action uses
the full stable weight and no selected term.

## 1. Arbitrary odd angular tilts fail, not only one sine mode

If e(theta)>=0 for all theta, then g(eta)>=0 for all eta.
Every admitted safe action at z=0 consequently has nonnegative
generator. It cannot satisfy the strict negative criterion in SLP.

This rules out every profile

    psi(theta)=constant+an arbitrary odd periodic C2 function,

including all finite sums of sine modes, regardless of their size,
the chosen state-dependent targets, sigma, or contrast. The favorable
reflection option cannot fix this, since its negative integrand is
then identically zero at z=0. The conclusion also applies at Lambda=
lambda: omitting selected jumps gives zero, not strict negativity.

By the exact power-to-log comparison SLP3, no positive power profile
f=exp(alpha psi) in this class can supply a strict safe power barrier
either. A successful smooth profile therefore needs a genuinely
negative even depression relative to its value at theta=0; merely
moving its global minimum to a negative ratio with an odd tilt is
insufficient.

## 2. Quantified depth/curvature requirement at arbitrary contrast

Put

    A=max_theta (-e(theta))_+,
    B=||e''||_infinity.

The preceding result says A>0 is necessary. Then B>0, since
e(0)=e'(0)=0 and a constant e must vanish. Taylor's formula and
|theta(eta)|<=|eta| give

    e(theta(eta)) >= -min(A, B eta^2/2),
    g(eta) >= -min(A, B eta^2/2).                       (EDO3)

Also log S(eta)>=log|eta|, so

    integral g_+ |eta|^(-1-sigma)deta
      >= 2 integral_{exp(A)}^infinity
                           (log eta-A)eta^(-1-sigma)deta
       = 2 exp(-sigma A)/sigma^2.                       (EDO4)

Let

    D=A^(1-sigma/2)(B/2)^(sigma/2).

The two elementary identities needed to bound the negative controls
are

    sup_{r>0} min(A,Br^2/2)r^(-sigma)=D,
    integral_R min(A,Beta^2/2)|eta|^(-1-sigma)deta
                              =4D/[sigma(2-sigma)].     (EDO5)

Both follow by splitting at r_0=sqrt(2A/B). The full safe generator
for any PCS action at z=0 is therefore bounded below by

    2(Lambda-lambda)exp(-sigma A)/sigma^2
                          -lambda 2^(sigma+1)D/sigma.   (EDO6)

For any PSR action, including reflection-only and omitted-selected
actions, a common lower bound is

    2(Lambda-lambda)exp(-sigma A)/sigma^2
          -lambda 2^(sigma+1)(4-sigma)D/[sigma(2-sigma)]. (EDO7)

The reflection bound uses its nonnegative weight bounded by the
stable kernel and min(g,0)>=-min(A,Beta^2/2). It does not assume the
worst residual and most favorable reflection are separately realizable;
it is a necessary bound for the displayed safe operator itself.

Thus strict negativity requires respectively

    (Lambda/lambda-1)exp(-sigma A) < 2^sigma sigma D
                                                        (PCS),
    (Lambda/lambda-1)exp(-sigma A)
                < 2^sigma sigma(4-sigma)D/(2-sigma)      (PSR). (EDO8)

In particular no family of angular profiles with uniformly bounded
even-depression depth A and curvature B can satisfy the strict safe
criterion as Lambda/lambda tends to infinity. A full-contrast profile
construction must allow its even depression or curvature to grow.
The odd component, though essential elsewhere for transport and the
location of a global minimum, cannot pay this condition at z=0.

These bounds leave open profiles with contrast-dependent A and B.
For example a depth of logarithmic order in the contrast can make
the left side small, so EDO8 supplies no universal obstruction.
The next concrete search should include cosine/even modes from the
start, enforce EDO8, and separately control the negative-ratio minimum
and the glued far tail. No such complete construction is proved here.
