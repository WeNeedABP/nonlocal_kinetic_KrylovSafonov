# A finite Gaussian Fisher bridge and the full kinetic binary-power clock

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **DFG28**, version 1.
Status: complete proposed auxiliary current theorem; an independent written
audit is requested. The full physical current and the actual backward
Gaussian derivative are both included. True killing and live-label source
debits are not included in this theorem. The original Holder problem is
still unresolved.

## 1. The same observed priors and the exact finite reserve

Use the notation of GFC28 v1, frozen blob
`2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd`.
Let `P_i=mu_i*g_Gamma`, `P=P_0+P_1`, where `Gamma>0` is the ACTUAL
Gaussian covariance and the two finite colored measures have positive
masses. For `0<p<=1/2`, put

    a=1-2p, u=P_1/P, R=P^a P_0^p P_1^p, E=int R.

The three indices `j=*,0,1` refer to `P_*=P,P_0,P_1`, with weights
`alpha_* =a, alpha_0=alpha_1=p`. They are nonnegative and sum to one.
Write

    g_j=grad log P_j, g_R=grad log R=sum_j alpha_j g_j.

For a finite displacement `h`, set `b=h^T Gamma^(-1)h`. GFC defines

    m=R(y+h)/R(y),
    z_j=log m-log[P_j(y+h)/P_j(y)],
    psi(z)=exp(z)-1-z,
    D_j=int R[psi(z_j)+psi(z_j^-)],
    C_j=int R[z_j+z_j^-],
    D_h=sum_j alpha_j D_j,
    K_h=int R(m-1)log m.

Here `z_j^-` uses the reverse displacement. The established exact
change of variables and Gaussian semiconvexity give

    |C_j|<=D_j+4K_h,       0<=K_h<=b E.                 (DFG1)

These are observation-integrated identities and inequalities for the
same priors. In particular, one must not reverse a posterior ratio
pointwise when using the change of variables below.

## 2. A defective finite-shift lower bound for heat Fisher information

Define the directional Gaussian heat Fisher reserve

    V_h=int R sum_j alpha_j [h dot (g_j-g_R)]^2.       (DFG2)

Then, for EVERY finite displacement,

    D_h >= (exp(-b/2)/4) V_h
                  -p[4b+2(1-exp(-b/2))]E.            (DFG3)

Consequently, when `b<=1`,

    D_h >= (exp(-1/2)/4) V_h-5p b E.                  (DFG4)

### Proof

For each minority-color index `i=0,1`, let

    Q_i=(1/2)int R[ P_i(y+h)/P_i(y)
                         +P_i(y-h)/P_i(y)-2].

A translation in each of the two exponential terms gives EXACTLY

    Q_i=(D_i+C_i)/2 <= D_i+2K_h.                     (DFG5)

For example, `int R exp(z_i)=int R(y)P_i(y-h)/P_i(y)dy`.
It follows, since `a D_*>=0`, that

    p(Q_0+Q_1)<=D_h+4pK_h<=D_h+4p b E.              (DFG6)

The Gaussian identity `Hess log P_i>=-Gamma^(-1)` implies

    P_i(y +/- h)/P_i(y)
        >=exp[ +/- h dot g_i(y)-b/2].

Using `cosh(v)>=1+v^2/2`, we obtain

    Q_i >= (exp(-b/2)/2)int R(h dot g_i)^2
                                      -(1-exp(-b/2))E. (DFG7)

The two colors satisfy `g_*=(1-u)g_0+u g_1`. Direct variance
calculation therefore gives the pointwise identity

    sum_j alpha_j[h dot(g_j-g_R)]^2
      =[p(1-p)-2p(1-2p)u(1-u)] [h dot(g_1-g_0)]^2
      <=2p[(h dot g_0)^2+(h dot g_1)^2].             (DFG8)

Multiply DFG7 by `p`, sum its two instances, and combine DFG6 and
DFG8. This is DFG3. The bound
`2(1-exp(-b/2))<=b` proves DFG4. No Taylor remainder, row derivative,
frequency cutoff, or enlarged covariance is present.

All these integrals are finite at a fixed positive Gaussian covariance
and fixed `p>0`: the posterior Gaussian moment argument in GFC28 also
pays the squared logarithmic scores. Alternatively one can first
localize the observation integrals and use the already finite shifted
terms and DFG7 to pay their limits. The latter argument does not assume
a latent second moment.

## 3. Integrating every original stable mark

Let `nu(dw)=|w|^(-d-sigma)dw`, `0<sigma<2`, and `h=Lw` for a fixed
linear map `L:R^d->R^n`. The original even sender row lies in
`[lambda,Lambda]`. Write

    kappa=||Gamma^(-1/2)L||,
    V_L=int R sum_j alpha_j |L^T(g_j-g_R)|^2.

The zero map is trivial; assume `kappa>0`. GFC28 proves for every
original mark

    J_h >=(lambda/4)D_h-p C_small b_h E,              (DFG9)

where `C_small` is its stated structural constant. For
`|w|<=kappa^(-1)`, DFG4 consequently gives

    J_(Lw)>=(lambda exp(-1/2)/16)V_(Lw)
                          -p(C_small+5lambda/4)b_(Lw)E. (DFG10)

The isotropic ball integral is exact:

    int_(|w|<=1/kappa) V_(Lw) nu(dw)
        =[|S^(d-1)|/(d(2-sigma))] kappa^(sigma-2) V_L,

    int_(|w|<=1/kappa) b_(Lw) nu(dw)
        <=[|S^(d-1)|/(2-sigma)] kappa^sigma.          (DFG11)

For every larger mark retain the complete incoming gain and use
RBD28 v1, blob `71dc4b885976bbe939525fba351400f25eae260d`:

    J_h>=-p c_rate E,
    c_rate=Lambda log(Lambda/lambda)-Lambda+lambda.   (DFG12)

The full original stable current thus satisfies

    J_full >= c_* kappa^(sigma-2)V_L
                                     -p C_* kappa^sigma E, (DFG13)

where explicit valid constants are

    c_*=lambda exp(-1/2)|S^(d-1)|/[16d(2-sigma)],
    C_*=|S^(d-1)|(C_small+5lambda/4)/(2-sigma)
                              +|S^(d-1)|c_rate/sigma.

No original tail was omitted. The estimate holds first on paired
finite annuli. The Gaussian defect majorant is integrable at zero
and the full receiving rate bound is integrable at infinity. This
justifies the extended observation-integrated limit described in GFC.
With the fixed positive regularization in section 5 below the full
current is instead an ordinary absolutely convergent pairing.

## 4. The actual kinetic covariance derivative is absorbed

Consider an unchanged full kinetic law with immutable original bit.
In free coordinates `Z_s=(X_s-s V_s,V_s)`, a velocity mark is
`L_s w`, where `L_s=(-s I_d,I_d)^T`. Assume the two colored laws solve
their common original forward equation, with no killing or additional
color source in the interval under consideration. The bounded even
row can depend on time, state, mark, and retained history. Fix a
horizon `T` and use the ACTUAL Gaussian covariance

    Gamma(s,T)=2 theta int_s^T (T-u)^a0 L_u L_u^T du,
    a0=(2-sigma)/sigma,       r=T-s.                  (DFG14)

This covariance is positive definite for `s<T`. An elementary inverse
of its two kinetic moment blocks gives the exact leverage

    kappa^2=||Gamma(s,T)^(-1/2)L_s||^2
               =(a0+2) theta^(-1) r^(-2/sigma).      (DFG15)

Its derivative is `-2 theta r^a0 L_s L_s^T`. Integration by parts for
the geometric product gives the EXACT Gaussian contribution

    (dE/ds)_copy=-theta r^a0 V_(L_s).                 (DFG16)

Indeed `int R sum_j alpha_j (L_s L_s^T):D^2P_j/P_j`
equals `V_(L_s)`. This is the heat Fisher term that cannot be dropped
from GFC's physical-current estimate.

Since

    kappa^(sigma-2)
       =(a0+2)^((sigma-2)/2)theta^((2-sigma)/2)r^a0,

choose `theta>0`, depending only on `d,sigma,lambda,Lambda`, so small
that

    c_*(a0+2)^((sigma-2)/2)theta^((2-sigma)/2)>=2theta. (DFG17)

For example it suffices to take the smaller of 1 and
`[(c_*/2)(a0+2)^((sigma-2)/2)]^(2/sigma)`.
Combining DFG13 and DFG16 yields

    dE/ds >= theta r^a0 V_(L_s)-p Gamma_* E/r,
    Gamma_*=C_*[(a0+2)/theta]^(sigma/2).              (DFG18)

In particular `dE/ds>=-p Gamma_* E/(T-s)`. The constant `Gamma_*`
is independent of the power `p`, of the colored priors, and of the
actual spatial regularity of the original row. Both the physical
stable current and the exact backward Gaussian derivative have now
been accounted for. For fixed `p`, their adverse clock can have
exponent less than one by choosing `p<1/Gamma_*`.

## 5. Legal regularization and the exact limit of the theorem

All statements also hold for

    R_epsilon=P[u(1-u)+epsilon]^p, epsilon>0,

with the SAME constants. Use the fixed symmetric linear mixtures in
GFC28 section 6, apply DFG to their common Gaussian convolutions, and
multiply by the specified scalar factor. Both the retained reserve
and `V_L` are then the corresponding mixture reserves. The covariance
derivative remains exactly their negative heat Fisher term.

For fixed `p,epsilon` the first variations are bounded. Their Gaussian
backprojections are admissible full-stable tests with an absolute
`min(kappa^2|w|^2,1)` mark majorant. Thus DFG18 holds in the ordinary
weak-in-time sense for the full forward law, not merely formally on
finite cutoffs. Passing `epsilon` down to zero preserves at least the
integrated inequality with its nonnegative Fisher term discarded;
monotone convergence of `E_epsilon` on any interval bounded away from
`T` suffices. A retained limiting Fisher term can be justified by
Fatou after localizing the positive Gaussian densities.

The regularized entropy has the actual pure-color baseline
`epsilon^p P`. DFG does not subtract it or claim it is free. Conversely,
the unregularized power has unbounded first variations near a pure
color, and DFG supplies no bound for its literal true-exit debit.

For a killed native law the true receiving sinks must be added to
DFG18. RBD explicitly shows that they need not carry a factor `p`.
For a live moving label its drift and jump-source terms must likewise
be included. The native fine face is a separate obligation, including
rare posterior contributions. No density of an unsmoothed phase law,
no Borel normal-trace assertion, and no common-flow/independent-copy
identification is used here.

This proves the missing finite-reserve/heat-Fisher interface stated in
GFC28. It does not yet close the original Holder target.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
