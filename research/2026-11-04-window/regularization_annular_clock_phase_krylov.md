# Full phase occupation for one-dimensional annular jump densities

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Abbreviation: APK. Status: complete auxiliary candidate.

Inputs are LCK, frozen `3082050377f656297ae941eaa8c534b2b005c9ab`, ACK,
frozen `4f34127fb305394634834bd22f1ce55ac16b91b9`, and their BMK input.
The new point is a full `(t,x,v)` estimate for a finite annular process
in dimension one, using an upper density bound in the mark variable.
No assertion is made for an additional infinite small-mark component.

## APK1. Model and statement

Let `0<epsilon<=1`, with spatial and velocity dimension one. Let V be
a pure-jump martingale with no continuous part or drift and compensator

    n_t(dw)dt=b_t(w)dw dt,
    b_t(w)=b_t(-w),
    0<=b_t(w)<=M epsilon^(-3) 1_{c epsilon<=|w|<=C epsilon},
    int b_t(w)dw>=lambda epsilon^(-2).               (APK1)

All constants are fixed positive numbers. The predictable density may
depend on the whole past and on an initial tag. Let `X'=V` exactly,
with deterministic initial phase. A fixed Galilean change can remove
that phase.

There are structural p>1 and K<infinity such that the actual full
phase occupation decomposes as

    E int_0^1 delta_(t,X_t,V_t) dt
          = eta_epsilon+r_epsilon(t,x,v)dt dx dv,
    ||eta_epsilon||<=2epsilon^2/lambda,
    ||r_epsilon||_(L^p((0,1)xR^2))<=K.              (APK2)

Here eta is exactly the occupation before the second actual jump. The
exponent p can be the phase exponent supplied by BMK for the covariance
bounds following from APK1. The constants are independent of epsilon,
the initial phase, and the history dependence of the rates. In
particular, for nonnegative Borel g,

    E int_0^1 g(t,X_t,V_t)dt
       <=K ||g||_(L^(p'))+(2epsilon^2/lambda)||g||_infinity. (APK3)

Unlike the nearest-neighbor LCK conclusion, this is a full phase
estimate. The continuous upper density in the mark variable is used
essentially. It would be false without a remainder for fixed epsilon,
because the no-jump event still has positive probability.

## APK2. Conditional full phase two-flight kernel

At a stopping source tau with retained state (x_0,v_0), let the first
next jump occur at relative time s with mark w. At subsequent age u
before the second next jump, the physical phase is

    t=tau+s+u,
    x=x_0+v_0(s+u)+wu,
    v=v_0+w.

The actual conditional hazard and survival bounds, proved in LCK2 and
ACK2 without conditioning on a future rate path, imply

    E[int_(S_1)^(S_2) g(t,X_t,V_t)dt | F_tau]
      <=M epsilon^(-3) int_(c epsilon<=|w|<=C epsilon) dw
        int_(s,u>=0) exp(-lambda(s+u)/epsilon^2)
          g(tau+s+u,x_0+v_0(s+u)+wu,v_0+w) ds du.    (APK4)

The change of variables

    ell=s+u, y=v_0 ell+wu, z=w

has absolute Jacobian |w|. Since |w|>=c epsilon, the kernel with
respect to `(ell,y,z)` is bounded by

    K_epsilon(ell,y,z;v_0)
      <=(M/c) epsilon^(-4) exp(-lambda ell/epsilon^2)
          1_{|z|<=C epsilon} 1_{|y-v_0 ell|<=C epsilon ell}. (APK5)

The rectangle on the right enlarges the exact triangular support,
which is harmless for nonnegative tests.

## APK3. Actual jump births and source-law rectangle

As in LCK3, the second flight following each source birth S_j, j>=1,
partitions the entire occupation after S_2. Apply APK5 there and use
Campbell's identity with the actual compensator. Its total rate is at
most `2CM epsilon^(-2)`, and a source jump shifts the source velocity
by at most `C epsilon`. The regular occupation is consequently bounded
against nonnegative g by

    K epsilon^(-6) int_0^1 ds int_0^(1-s) d ell
       exp(-lambda ell/epsilon^2)
       E int_(R^2) g(s+ell,x,v)
          1_{|v-V_s|<=2C epsilon}
          1_{|x-X_s-ell V_s|<=2C epsilon ell} dx dv.  (APK6)

Both the source time s and the target time `t=s+ell` are retained.
The law at s is the old actual law. The velocity shifts have been
bounded only after Campbell's exact postjump-source identity.

## APK4. A Gaussian rectangle obtained from the BMK copy

The covariance lies between structural positive bounds because the
total rate is at least `lambda epsilon^(-2)` and every mark is at
least `c epsilon` in absolute value. The fourth moment is at most a
structural multiple of epsilon^2. A fixed structural rescaling by
`max(C,1)` meets BMK's normalization on the maximum jump size.

Choose a single observation age `h_0=C_1 epsilon^2`, with C_1 the
structural BMK threshold, and extend the process after one if needed.
The physical BMK copy at source time s has, after the shear
`(x,v)->(x+ell v,v)`, Gaussian covariance

    Q_ell=2a_* int_0^(h_0)
               (ell-r,1) tensor (ell-r,1) dr.       (APK7)

Its full density has a uniform L^p norm integrated in `0<s<1`, because
the shear has determinant one. Define the larger diagonal covariance

    D_ell=A diag(epsilon^2(ell+h_0)^2,epsilon^2),      (APK8)

where A is a sufficiently large structural number. Then
`D_ell-Q_ell` is positive semidefinite for every ell>=0. To see this,
conjugate by `diag(epsilon(ell+h_0),epsilon)`: the resulting Q_ell has
uniformly bounded entries, since

    (Q_ell)_(xx)<=K h_0(ell+h_0)^2,
    (Q_ell)_(vv)=2a_*h_0,
    |(Q_ell)_(xv)|^2<=(Q_ell)_(xx)(Q_ell)_(vv),
    h_0=C_1 epsilon^2.

Taking A larger than the uniform operator norm proves the claim.
Therefore the density

    f_s^ell(x,v)=E gamma_(D_ell)
                         (x-X_s-ell V_s,v-V_s)      (APK9)

is the sheared BMK copy followed by an additional independent Gaussian
convolution. Such convolution does not increase its L^p norm. Hence

    sup_(ell>=0) ||f_s^ell||_(L^p(ds dx dv;0<s<1))<=K. (APK10)

On the rectangle in APK6 the two coordinates, divided by their
Gaussian widths, are bounded by structural constants. Its volume
scale is `epsilon^2(ell+h_0)`. Thus

    1_{|z|<=2C epsilon}1_{|y|<=2C epsilon ell}
      <=K epsilon^2(ell+h_0) gamma_(D_ell)(y,z).       (APK11)

This enlargement is useful for long flight lags. The bare covariance
Q_ell has a much thinner conditional x width; directly dominating the
whole rectangle by it would be incorrect when ell>>h_0.

## APK5. Integrable lag payment and conclusion

Combining APK6 and APK11 bounds the regular occupation by the density

    rbar_epsilon(t,x,v)
      =int_0^t w_epsilon(ell) f_(t-ell)^ell(x,v)d ell,
    w_epsilon(ell)=K epsilon^(-4)(ell+h_0)
                                  exp(-lambda ell/epsilon^2). (APK12)

Its weight has a uniformly bounded integral,

    int_0^infinity w_epsilon(ell)d ell
       =K[lambda^(-2)+C_1 lambda^(-1)].              (APK13)

For each fixed ell, translating source time to target time preserves
the L^p bound in APK10; restricting to ell<t<1 only reduces it.
Minkowski's inequality proves `||rbar_epsilon||_p<=K`. The actual
occupation after S_2 is dominated by this density against every
nonnegative test, so it has an L^p density bounded by rbar_epsilon.
The conditional mean of each of the first two waiting times is at
most epsilon^2/lambda. Their occupation has the mass in APK2, completing
the proof.

## APK6. Scope of the stable-annulus specialization

The one-dimensional finite-annulus stable rows in ACK8 meet APK1.
Thus their true full phase occupation, under arbitrary predictable
increment-even coefficients, has the stated uniform L^p density plus
O(epsilon^2) remainder after diffusive normalization.

The proof uses finite activity and the exact affine phase during each
flight. An infinite smaller-jump component removes that affine formula.
The theorem does not authorize deleting such a component, transferring
an original profile to a new law, or passing an annular ratio to zero.
The unrestricted nonlocal kinetic Holder target remains unresolved.

