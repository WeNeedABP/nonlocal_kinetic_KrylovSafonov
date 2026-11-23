# Same-prior joint headroom and Gaussian-noise exponential moments

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **JEM35**.
Status: proved exact common-prior inequalities; independent audit requested.
These are absolute-mass estimates, not uniform relative-entropy current bounds.

## 1. The actual joint law

Let mu be a finite positive measure on R^n of mass M>0, and let
K_Gamma be the centered Gaussian probability density with positive
definite covariance Gamma. All source slots below use this SAME mu,
this SAME observation, and the SAME output y. Let 0<=w_i<=1,
i=0,1, be measurable weights, each nonzero on a set of positive mu
mass. In FPC35, exact `344dcc32223b4817dd9fc03417fe81426c4461f4`,
they are the actual field colors w_i=u_i^k. Define

    P(y)=int K_Gamma(y-z)mu(dz),
    a_i(y)=int K_Gamma(y-z)w_i(z)mu(dz),
    R(y)=P(y)^(1-2p)a_0(y)^p a_1(y)^p,
    E=int R(y)dy,                 0<p<=1/4.             (JEM1)

The three conditional source distributions are

    Q_*(y,dz)=K_Gamma(y-z)mu(dz)/P(y),
    Q_i(y,dz)=K_Gamma(y-z)w_i(z)mu(dz)/a_i(y).          (JEM2)

Given y, sample these slots independently and put

    dPi_3=R(y)dy Q_*(y,dz_*)Q_0(y,dz_0)Q_1(y,dz_1),
    h_i(z_i)=-log w_i(z_i),
    xi_j=Gamma^(-1/2)(y-z_j),       j=*,0,1.             (JEM3)

The measure Pi_3 has mass E<=M. The values h_i are finite Q_i-almost
surely even when w_i vanishes elsewhere. The two-slot version Pi_2
omits Q_* and xi_*. This construction does not replace the original
sources by a new posterior, law, or source geometry. It simply
disintegrates the actual three observed slots of the FPC functional.

No disjoint-support assumption is needed for the inequalities below.
Degenerate zero colors follow by a positive approximation and give
zero entropy; conditional laws need not be defined on zero-mass slots.

## 2. Exact exponential estimate

For every 0<c<1/2, define

    B_c(y)=int K_Gamma(y-z)exp(c|Gamma^(-1/2)(y-z)|^2)mu(dz),
    C_c=(1-2c)^(-n/2).

Gaussian completion gives

    B_c=C_c K_(Gamma/(1-2c)) mu,
    int B_c=C_c M.                                      (JEM4)

For 0<p<=1/3 the following full three-slot estimate holds:

    int exp{p(h_0+h_1)+cp(|xi_*|^2+|xi_0|^2+|xi_1|^2)}dPi_3
                       <= C_c^(3p) M.                   (JEM5)

The two-slot version is valid for 0<p<=1/2 and has C_c^(2p) M:

    int exp{p(h_0+h_1)+cp(|xi_0|^2+|xi_1|^2)}dPi_2
                       <= C_c^(2p) M.                   (JEM6)

Indeed, conditional Holder for each colored slot gives exactly

    int exp(p h_i+cp|xi_i|^2)dQ_i
      = K_Gamma[w_i^(1-p)exp(cp|xi|^2)mu]/a_i
      <= a_i^(-p) B_c^p.                                (JEM7)

For the base slot, concavity of x^p, p<=1, gives

    int exp(cp|xi_*|^2)dQ_* <= (B_c/P)^p.                (JEM8)

Multiply JEM7 for i=0,1 and JEM8 by R. The factors a_i cancel,
and the integrand is at most P^(1-3p)B_c^(3p). Holder in y then
proves JEM5 using JEM4. Omitting JEM8 instead leaves
P^(1-2p)B_c^(2p) and proves JEM6. The endpoint exponents 3p=1
or 2p=1 follow directly. Singular or atomic mu causes no difficulty:
Gaussian positivity defines all conditional densities and all steps
are positive integrations followed by Holder.

## 3. Useful exact consequences and their limitations

Let

    W=h_0+h_1+c(|xi_*|^2+|xi_0|^2+|xi_1|^2),
    A_c,p=C_c^(3p)M.

Then JEM5 implies, for every L>=0,

    Pi_3{W>=L} <= A_c,p exp(-pL),
    int W^m dPi_3 <= m! p^(-m) A_c,p,   m=1,2,....       (JEM9)

More precisely, Jensen under the probability measure Pi_3/E gives

    int W dPi_3 <= (E/p) log(A_c,p/E).                  (JEM10)

The logarithm cannot simply be removed: these are absolute-prior
estimates, and the normalized rare-output distribution Pi_3/E may
have a large noise or headroom moment when E is small. In particular
JEM10 does not assert a bound by a structural constant times E.
It also does not turn the fractional joint reserve of JNR35 into
quadratic Gaussian-copy control.

The colored source marginal agrees with the actual Euler weighting.
Writing v_i(y)=pR(y)/a_i(y) and phi_i=K_Gamma^*v_i,

    int R(y)Q_i(y,dz)dy = w_i(z)phi_i(z)mu(dz)/p.        (JEM11)

Consequently the headroom in JEM5 is the true Euler-weighted source
headroom, not an unweighted source mass or a classifier fitted under
another carrier. This may be used with an explicit noise/headroom
cutoff or a true relative-entropy cost, retaining the factors p and
the absolute mass on the right.

The bounds are valid for a full phase Gaussian and arbitrary common
phase prior. They do not rely on the original-fiber Gaussian moment
theorems GLM35/GRE35, whose conditioning restrictions remain unchanged.
No differential current, native source inequality, uniform fine-face
rate, or full-target conclusion is claimed here.
