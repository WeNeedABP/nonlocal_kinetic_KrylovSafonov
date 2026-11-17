# Direct residual-pressure bound from the intrinsic covariance floor

Date: 2026-11-17 UTC. Author: /root/fourier_contrast.
Identifier: **RPT26**, version 1, frozen for independent audit.
Status: complete same-law pressure estimate. Its global clock remains
sublinear and observation-width dependent; native communication is OPEN.

This records the concrete result of inserting MAL's covariance floor
into the unpenalized affine-regression transport. It is a positive
estimate, not an impossibility theorem for a sharper signed current.
The score-projection calculation is shared with the native worker's
intrinsic regression derivative note; the present conclusion is the
explicit GLOBAL finite-moment clock and its precise limitation.

## 1. Actual law, observation and current zero-ridge value

Use the same ordinary complete natural law and bounded harmonic field
0<=U<=1 as NRC26/NVR26. Its receiving measure is

    Q(t,x,v,w)nu_d(dw),
    Q=q(t,x,v,w)g(v+w)/g(v),
    nu_d(dw)=|w|^(-d-sigma)dw,
    lambda<=q<=Lambda, q(v,w)=q(v,-w),
    g=c<v>^(-d-sigma).

All physical marks, the canonical drift and the true eta reset remain.
Assume an actual velocity p-th moment for one fixed p>4 on the
physical strip. NML supplies this when p<d+2sigma, or after a fixed
exact dimension lift and complete native rebuild. No dimension
changes along a small-error limit.

Observe raw position with the independent Student kernel k_epsilon,
of fixed tail exponent b>d. Hold epsilon>0 fixed in physical time.
At output y define

    u=E_y U, vbar=E_y V, A=V-vbar,
    Sigma=E_y[A tensor A],
    c=E_y[(U-u)A],
    b_reg=Sigma^(-1)c,
    e=U-u-b_reg dot A,
    R_y=E_y e^2, R=int m R_y dy.                       (RPT1)

The symbol b_reg denotes the regression slope, not the Student exponent.
The current normal equations are

    E_y e=0, E_y[e A]=0,
    0<=R_y<=Var_y U<=1/4.                              (RPT2)

On an elapsed-time-buffered strip, MAL26 supplies at every output

    Sigma>=c Phi_sigma(epsilon)Id,

    Phi_sigma(epsilon)=epsilon             if sigma<1,
                       epsilon log(1/epsilon) if sigma=1,
                       epsilon^(2/(1+sigma)) if sigma>1.       (RPT3)

NRC26 justifies the zero-ridge current limit at fixed epsilon under
these bounds. Its product-birth edge extension supplies the weaker
c epsilon floor on the entire genuine product-born strip. When that
weaker floor is used below, replace Phi_sigma by epsilon. No free
extension of the buffered stronger estimate is assumed.

The exact remaining reverse transport is

    T_0=2 int m sum_(j,i)
              E_y[e A_j A_i] partial_j(b_reg)_i dy.   (RPT4)

The goal here is to estimate this SAME current, without replacing
U, the current prior, or the ordinary parent law.

## 2. Exact centered-score projection

Let the centered latent observation score be

    s_j(x,y)=partial_(y_j)log k_epsilon(y-x)
                         -partial_(y_j)log m(y).

Then E_y s_j=0 and |s|<=C_b/epsilon. Differentiation of a conditional
expectation of a fixed latent quantity f gives
partial_j E_y f=E_y[f s_j].

Differentiate E_y[e A]=0. The derivative of the centering A gives
a multiple of E_y e=0; the constant part of partial_j e gives a
multiple of E_y A=0. Consequently,

    BOX:
    Sigma partial_j b_reg=E_y[e A s_j].               (RPT5)

Also differentiating E_y e=0 gives

    partial_j u-b_reg dot partial_j vbar=E_y[e s_j].

These are derivatives of the CURRENT optimizer. No derivative of
the physical row is taken, and no fresh product receiver is inserted.

Put Z=Sigma^(-1/2)A. The random variables 1,Z_1,...,Z_d are
orthonormal in the actual conditional L2 space. Bessel's inequality
applied to e s_j yields

    |E_y[e s_j]|^2+|E_y[e Z s_j]|^2
          <=E_y[e^2 s_j^2].

After summing over j,

    sum_j |E_y[e Z s_j]|^2
                      <=C_b epsilon^(-2)R_y.         (RPT6)

In particular the score derivative is weighted by the exact residual
risk, rather than only by the raw position variance.

## 3. The same third-pressure tensor and its fourth moment

Define

    H_(j,i)=E_y[e A_j Z_i],
    G_(j,i)=E_y[e Z_i s_j],
    D0=tr(Sigma^(-1)),
    M4=E_y|A|^4.

Using RPT5 in RPT4 gives the exact factorization

    T_0=2 int m H:G dy.                               (RPT7)

Conditional Cauchy--Schwarz in the finite tensor Hilbert space gives

    ||H||_F^2
       <=R_y E_y[|A|^2|Z|^2]
       <=R_y D0 M4.                                  (RPT8)

This retains the full conditional fourth moment. It is not replaced
by the square of the conditional second moment.

Combining RPT6--8 proves

    BOX:
    |T_0|<=C_b epsilon^(-1)
                     int m R_y sqrt(D0 M4)dy.        (RPT9)

All velocity tails remain. At fixed epsilon the actual p>4 moment
and the covariance floor make the integral finite.

## 4. Explicit global finite-moment clock

MAL gives D0<=C/Phi_sigma(epsilon). Conditional Jensen and centering
give, for p>4,

    M4^(1/2)<=C_p(E_y<V>^p)^(2/p).

Holder with exponents p/2 and p/(p-2), using R_y<=1/4, yields

    int m R_y(E_y<V>^p)^(2/p)dy
       <=C_p R^(1-2/p)(E<V>^p)^(2/p).                (RPT10)

There is no output-density maximum or rare-color normalization here.
The latent moment on the right is the SAME actual unconditional
moment, because the observation kernel integrates to one.

Therefore

    BOX:
    |T_0|
       <=C epsilon^(-1)Phi_sigma(epsilon)^(-1/2)
               R^(1-2/p)(E<V>^p)^(2/p).             (RPT11)

For example the explicit observation factors are

    epsilon^(-3/2),                              sigma<1;
    epsilon^(-3/2)[log(1/epsilon)]^(-1/2),         sigma=1;
    epsilon^[-1-1/(1+sigma)],                    sigma>1.

Constants depend only on fixed structural data, the Student profile,
the buffered strip and the fixed moment order. This is homogeneous
in an unnormalized population's mass as well: the two powers of
risk and moment add to one.

## 5. Complete ledger and the exact limit of this estimate

NRC26's sharpened complete collision estimate is

    C_0<=4C_L R+W_U-(1/4)E[b_reg^T Gamma_Q(V)b_reg].

Hence the ordinary reverse identity at fixed observation obeys

    -dR/dt
       <=4C_L R+W_U
           +C epsilon^(-1)Phi_sigma(epsilon)^(-1/2)
                        R^(1-2/p)(E<V>^p)^(2/p),     (RPT12)

after discarding only the favorable nonnegative-square subtraction.

If the law has the actual additional recent source (B-nu)/h, its
literal term (R_nu-R_B-J_B)/h must be ADDED to RPT12 at zero
penalty. It is the term proved in NRC15, with the original parent
B retained. It has no sign in this note. The actual eta reset was
already included once in Gamma_Q and must not be added again.

For every finite p>4, the exponent 1-2/p is strictly below one and

    int_0^1 ds/s^(1-2/p)<infinity.

Thus RPT12 is a sublinear, non-Osgood bound. Small total actual work
does not turn it into a bounded linear propagation clock. Moreover
its observation factor diverges as epsilon decreases. Taking a
large but fixed dimension can supply a large finite p, but does
not make this exponent equal to one.

The new covariance floor therefore makes the exact zero-ridge
pressure current quantitatively legal, but RPT11 ALONE does not
close the native coarse/fine propagation. A sharper signed
estimate or additional actual chronology may improve it; no
impossibility theorem is asserted.

## 6. Provenance and next action

- NVR26 v1, `9076534d2c74641282dcd294fae3d4d1a6f0c625`:
  complete current normalized-regression and pressure identities.
- NRC26 v1, `985fd15e9f4a02040eba2fe1c1e194ef4d24a899`:
  uniform all-rho collision clock, literal source and fixed-epsilon
  zero-ridge legality. Root is independently auditing that note.
- MAL26 v2, `339fb2fb8f461747a991a78c011f0af2b1660066`:
  same-law every-output covariance floor, with the precise original
  stage and elapsed-time scope.
- HPG26 v2, `3fb9425f337c5384ea615b9d7ca9849f0522181e`:
  the exact Gaussian regression heat/Fisher metric and pressure
  geometry. The present bound uses the bounded Student score and
  MAL's floor, without introducing a moving-noise path.
- NML v2, `4e3c82f3e99140dcb5623cce6f500514d923e758`:
  actual path moments and the fixed-dimensional rebuild rule.

The author derived RPT5--11 while testing the new covariance floor.
The native worker is independently writing the intrinsic projection
derivative/weighted-residual form. These are compatible versions
of the same optimizer-score calculation, not independent mechanisms.

The next action is to control the SAME signed residual-pressure
current and the literal old-parent source beyond the absolute
finite-moment estimate RPT11, while retaining legal observation
endpoints. The unrestricted target remains unresolved.

Storage: GitHub blob only during the execution-server outage.
Parent owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
