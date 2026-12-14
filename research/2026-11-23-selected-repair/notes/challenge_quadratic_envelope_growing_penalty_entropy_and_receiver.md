# Uniform growing-penalty consequences of the quadratic Euler entropy

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **QGK37**.
Status: proved same-prior entropy, moment, weighted-gradient and
markwise receiver comparison. No complete stable current is claimed.

## 1. Sources and notation

Use QSE37, exact `ffc8eb9089f566b50757e9585d72eb0c371b3139`, on its
own QSL37 law when a history is needed. QER37 is
`challenge_quadratic_envelope_euler_relative_entropy.md`,
exact `ea9beca66786d691b30a2857554ed377b1b197bb`, independently audited
at `15eb22316b4773e4b0518f1087fcd6fcf2f932ba`.
The full-second-moment observation below was independently pointed
out by that auditor and is credited here.

Keep QER's actual two-slot measures and notation: M=mu(1),
`m=2/p`, `c=(k+1)/k`, `C_i=s_i^mB_i=k s_i(v_i-s_i)`,
`pi_i=2C_i/s_i`, actual conditional rho_i, nonnegative native gap
Z, and original gray G=int(1-v_0-v_1). Now assume k>=1.

## 2. Constants uniform as k grows

Since 1<=c<=2, QER's exact E10 and E3 give

    p sum_i int C_i Ent(rho_i||K_z)dmu
       <=C[Z log(4eM/Z)+kG].                         (G1)

The constant C is numerical, independent of k and p. Indeed
`Z_s<=Z/c`, and x log(2eM/x) is increasing on [0,2M].
The native mismatch coefficient in E10 is at most Ck.
All zero-gap expressions have their continuous interpretation.

For xi=Gamma^(-1/2)(Y-z), the Gaussian entropy variational inequality
with test |xi|^2/4 gives

    E_rho |xi|^2<=4 Ent(rho||K_z)+2n log 2,

where n is the Gaussian dimension. Since sum_i int C_i<=2M,

    p sum_i int C_i E_rho|xi|^2dmu
          <=C_n[Z log(4eM/Z)+kG+pM].                (G2)

This is a full second moment, not an exponential-moment assertion.

For a physical derivative D=L^T grad with
`L^T Gamma^(-1)L=kappa^2 I`, QER E15 and G1 yield

    sum_i int C_i|Dlog s_i|^2dmu
       <=C k p sum_i int|Dv_i|^2dmu
           +C p kappa^2[Z log(4eM/Z)+kG].           (G3)

No stage-uniform derivative bound for v is assumed. If
Gamma=(pk)Sigma, the last coefficient is the natural inverse
Sigma scale divided by k. This scaling is a statement about G3,
not a full current or Fisher-coercivity conclusion.

## 3. Exact price-ratio identity at every true receiver

At any oriented physical receiver z+h where the slot is positive,
put

    theta=s_i(z+h)/s_i(z),
    T=(B_i(z)/B_i(z+h))^eps,
    eps=1/(m-1)=p/(2-p).

The canonical source equation implies EXACTLY

    theta/T=[pi_i(z+h)/pi_i(z)]^eps.                  (G4)

Both prices are the actual quadratic-envelope prices. They are
bounded by 2k everywhere, even off the support of the prior.
Let a=pi_i(z)/2 and a_h=pi_i(z+h)/2. Since s_i(z+h)<=1,

    C_i(theta-T)_+
      =a s_i(z+h)[1-(a/a_h)^eps]_+
      <=eps a log(k/a),                              (G5)

on the only nonzero case a_h>a>0. Else the positive part is zero.
Zero source or receiver slots are interpreted by continuity.

There is an independent-of-k integral price bound. Conditional
Holder in the same actual Gaussian posterior gives

    int a dmu=int s_i^(m-1)B_i dmu
       <=int P R_i^(p/2)dy<=M.                       (G6)

For r=(int a)/M<=1, concavity implies

    int a log(k/a)dmu<=M r log(k/r)
                        <=M(1+log k).               (G7)

Equations G5-G7 therefore prove the uniform all-receiver bound

    sum_i int C_i(theta_i-T_i)_+dmu
                      <=C p M(1+log k).             (G8)

No positive-time PBO lower bound, native derivative constant,
polynomial posterior price, or source-law transfer is used.
This improves a crude pointwise kp bound to p log k after using
the actual Euler price mass.

## 4. Precise limitation

G8 is markwise and has no small-mark quadratic factor. It cannot
be integrated through the infinite stable mass at zero. It is
useful only after an honest mark localization or an additional
small-mark estimate. G1-G3 likewise do not bound the entire
finite-shift source-minimum adaptation in QSE Q18.

In particular these statements do not pay the growing-k stronger
bridge by themselves. The true two-slot incoming penalty,
receiving Bregman remainder, constant Gaussian floor, original
native energy, and literal observer copy must keep their declared
allocations. No complete contradiction is inferred here.
