# Explicit cap slack and constants for the squared-hinge fractional reserve

Date: 2026-11-18 UTC. Author: `/root`.
Identifier: **ECS28**, version 1.
Status: auxiliary quantitative refinement of NFS28 for n=2. It does
not remove the low-amplitude sender obligation.

Use NFS28's actual SAC row, `ell=lambda/2`, `U=Lambda+lambda/2`,
and its scalar function

    h_eta(t)=inf_{ell<=q<=U, 0<=x,y<=1+eta}
       q[e^t x^2+e^(-t)y^2-2-2D]+2ell|D|,
    D=x+y-2.                                               (ECS1)

## 1. Exact zero-slack minimum

For fixed q the formula in NFS5 reduces to

    2q(cosh t-1),                       0<=t<=log(1+ell/q),
    2ell-ell(2+ell/q)exp(-t),            t>=log(1+ell/q).

Each branch is increasing as a function of q at a fixed t, and the
branches meet continuously at their moving boundary. Thus the minimum
over q is attained at q=ell, giving the exact even function

    h_0(t)=2ell(cosh t-1),              |t|<=log 2,
    h_0(t)=ell(2-3exp(-|t|)),           |t|>=log 2.          (ECS2)

In particular `0<=h_0<=2ell` and `h_0(t)>=ell` for |t|>=log 3.
For `I_eta=int_R h_eta(t)|t|^(-1-sigma)dt`,

    I_0>=2ell/[sigma (log 3)^sigma].                        (ECS3)

This integral is finite for every 0<sigma<2.

## 2. Explicit perturbation by the cap slack

Fix eta in [0,1]. For x,y in [0,1+eta], set
`x0=min(x,1)`, `y0=min(y,1)`. The receiving exponential-square
terms can only decrease under this projection. The decrease in
x+y is at most 2eta, and the absolute-value term changes by at
most twice that amount times ell. Hence the expression in ECS1
is bounded below by its projected value minus `4(U+ell)eta`.
Therefore

    0<=h_0(t)-h_eta(t)<=4(U+ell)eta.                         (ECS4)

For |t|<=1, dropping the nonnegative absolute-curvature term and
minimizing the remaining quadratic over x,y>=0 yields
`h_eta>=-2U(cosh t-1)`. Also `h_0<=2ell(cosh t-1)`.
Since `2(cosh t-1)<=cosh(1)t^2<4t^2` on that interval,

    0<=h_0(t)-h_eta(t)
                    <=4(U+ell) min(t^2,eta)                (ECS5)

for all real t; outside [-1,1] use ECS4 and eta<=1.
The exact integral

    int_R min(t^2,eta)|t|^(-1-sigma)dt
             =4 eta^(1-sigma/2)/[sigma(2-sigma)]

gives

    I_eta>=I_0-
       16(U+ell)eta^(1-sigma/2)/[sigma(2-sigma)].           (ECS6)

One explicit permitted slack is consequently

    eta_* = min(1,
       [ell(2-sigma)/(16(U+ell)(log 3)^sigma)]
                                      ^(2/(2-sigma))).    (ECS7)

For every eta<=eta_*,

    I_eta>=I_0/2>=ell/[sigma(log 3)^sigma].                  (ECS8)

The poor behavior as sigma approaches 2 is allowed: sigma is fixed
in the target. No uniform-in-order conclusion is asserted.

## 3. Explicit all-mark Gaussian damping

With `b=w^T A w` and xi=a.w, NFS's exact scalar expression is

    T_b=e^(-b/2)T_0+(1-e^(-b/2))C_D,
    C_D=-2q-2qD+2ell|D|.

For eta<=1, `-2<=D<=2`, so `C_D>=-6U`. Because
`h_eta<=h_0<=2ell`, this proves

    T_b>=h_eta(xi)-(2ell+6U)min(b,1).                       (ECS9)

After the exact isotropic stable projection identity,

    int T_b nu(dw)
      >= c_(d,sigma) ell/[sigma(log 3)^sigma] |a|^sigma
                -(2ell+6U) int min(w^T A w,1)nu(dw).       (ECS10)

This applies at every source with `u>=delta/(1+eta_*)`, including
all true receiving marks. The complete current has the additional
factor `g u^2/2`, as in NFS2--3. Its positive coefficient and its
negative width coefficient are explicit structural constants.

The remaining low-sender term and the restriction of the score
moment to these near-cap senders are unchanged. LHM28 gives an
all-mark reason that they cannot simply be omitted.

Sources: NFS28 v1 `9495f8d5f316ed7a139eb4075090b355b61a8dbe`;
root's matching audit `3ccfb17c7f494ee78616703d65bea6612d786e3b`.
The present explicit slack estimate is an additional derivation.

Fixed active deadline: 2026-11-18 04:39:15 UTC.
