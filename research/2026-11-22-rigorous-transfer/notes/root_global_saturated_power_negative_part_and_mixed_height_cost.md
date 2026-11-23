# Global negative part of the constrained power current

Date: 22 November 2026. Author: `/root`.
Identifier: **GNP35**. Status: exact scalar and full Gaussian-source lower
bounds; independent audit requested. No positive Gaussian-copy reserve or
closure of the authoritative target is claimed.

## 1. Exact scalar source and a global minimum

Use the actual constrained scalar of FPC35/SCW35:

    psi_(k,M)(s)=min_(0<=r<=M)[s r^k-1-k(r-1)],
    F_(k,M)(z)=psi_(k,M)(e^z)+psi_(k,M)(e^(-z)),
    k>=4, M>=1, z>=0, h=(k-1)log M.

The exact SCW formulas give

    F=-2(k-1)[cosh(z/(k-1))-1],                    0<=z<=h,
    F=(k-1)[1-e^(-z/(k-1))]+M^k e^(-z)-1-k(M-1), z>=h.  (G1)

For M>1 the first branch is decreasing. The derivative of the second
branch is e^(-z/(k-1))-M^k e^(-z); its unique zero is

    z_* = k(k-1)/(k-2) log M >= h.

It changes from negative to positive there. Consequently

    min_(z>=0) F_(k,M)(z)
       =(k-2)[1-M^(-k/(k-2))]-k(M-1).             (G2)

For M=1 the same formula is zero, attained at z=0. This checks the
exactly saturated case without a limit argument.

Put Loss(M)=-min F. Its derivative is

    Loss'(M)=k[1-M^(-(2k-2)/(k-2))].

The exponent belongs to [2,3] for k>=4. The elementary inequality
1-x^a<=a(1-x), 0<=x<=1 and 1<=a<=3, gives

    0<=Loss(M)<=3k[M-1-log M]
               <=3k(M-1)^2/M.                    (G3)

The final inequality is log M>=1-1/M.

For z<=h, cosh t-1<=t^2 cosh(t)/2 and cosh t<=M yield
(-F)_+<=M z^2/(k-1). For z>=h, G3 and
(M-1)/M<=log M give

    (-F)_+<=3k M(log M)^2
                 <=3k M z^2/(k-1)^2<=6M z^2/k.

Combining both estimates with G3 proves the useful global bound

    F_(k,M)(z)
       >=-6 min{M z^2/k, k(M-1)^2/M}.              (G4)

This controls the negative part at EVERY headroom. It does not retain
the positive saturated reserve of SCW/JNR, which can be used separately.

## 2. One actual Gaussian source, all marks, all headrooms

Let phi=K_Gamma^*T>0 be the actual colored Euler backprojection at
source z. Use the literal posterior

    Q_z(dy)=K_Gamma(y-z)T(y)dy/phi(z),
    B=L^T Gamma^(-1)(Y-z), m=E_(Q_z)B,
    kappa^2=||L^T Gamma^(-1)L||.

For the actual mark w set b_w=w^T L^T Gamma^(-1)Lw. Gaussian completion
and Jensen give

    s_+ =phi(z+Lw)/phi(z)>=exp(-b_w/2+w.m),
    s_- =phi(z-Lw)/phi(z)>=exp(-b_w/2-w.m).

The scalar is increasing and its derivative in log s belongs to [0,M].
Thus, by G4,

    psi(s_+)+psi(s_-)
       >=-6 min{M(w.m)^2/k,k(M-1)^2/M}-M b_w.      (G5)

Also psi(s)>=-1-k(M-1), so the left side is at least
-2[1+k(M-1)]. If A>=0, B>=0, C>=0, then
min(A+B,C)<=A+min(B,C). This combines the two genuine bounds into

    psi(s_+)+psi(s_-)
       >=-6 min{M(w.m)^2/k,k(M-1)^2/M}
          -min{M kappa^2|w|^2,2[1+k(M-1)]}.        (G6)

In particular no small-mark Taylor bound is extrapolated to the stable
outer tail. The two terms on the right are integrable on the entire
mark space for 0<sigma<2.

For the actual even row 0<a<=q(z,w)<=b and stable measure
nu(dw)=|w|^(-d-sigma)dw, stable polar integration of G6 gives

    (1/2)int q u^k phi[psi(s_+)+psi(s_-)]nu(dw)
       >=-C_(d,sigma)b u^k phi {
          k^(1-sigma)M^(sigma-1)(M-1)^(2-sigma)|m|^sigma
          +M^(sigma/2)[1+k(M-1)]^(1-sigma/2)kappa^sigma},       (G7)

where u=1/M. This is a lower bound for the FULL constrained colored
current: the dropped paired-curvature reserve is nonnegative, and
inactive sources have nonnegative receiving births.

Equivalently its right side is

    -C b u^(k-1)phi {
          k^(1-sigma)(1-u)^(2-sigma)|m|^sigma
          +[u+k(1-u)]^(1-sigma/2)kappa^sigma}.      (G8)

At a fixed value of u>0 both displayed losses are sublinear in k.
This pointwise fact alone is NOT a uniform Euler-weighted estimate:
the sending posterior and u may depend on k, and the copy current
has not yet been controlled.

## 3. The exact mixed Euler-height form

At one HHD level L use the actual two color tests phi_i, u_i, and
measure dW_i=u_i^k phi_i dmu. Define

    A=sum_i int dW_i=2p E_L,
    B=sum_i int k(1/u_i-1)dW_i=partial_(log L)E_L,
    S=sum_i int (1/u_i)|m_i|^2 dW_i.              (G9)

All products extend by zero at u_i=0. Assume finite integrals first;
otherwise use common finite truncations and the resulting extended
lower bound. Set b_i=k(1/u_i-1). Then

    sum_i int (1/u_i)dW_i=A+B/k.

Holder, with exponents 2/sigma and 2/(2-sigma), gives

    sum_i int (1/u_i)^(sigma/2)(1+b_i)^(1-sigma/2)dW_i
       <=(A+B/k)^(sigma/2)(A+B)^(1-sigma/2).        (G10)

For the score term, the exact algebra is

    k^(1-sigma)M^(sigma-1)(M-1)^(2-sigma)|m|^sigma
       =k^(-1)(M|m|^2)^(sigma/2)
                      (b_i^2/M)^(1-sigma/2).

Since b_i^2/M<=k b_i, another Holder inequality gives

    sum_i int [score term]dW_i
       <=k^(-sigma/2) S^(sigma/2) B^(1-sigma/2).   (G11)

Therefore the whole colored current is bounded below by

    -C b {
       k^(-sigma/2) S^(sigma/2) B^(1-sigma/2)
       +kappa^sigma(A+B/k)^(sigma/2)(A+B)^(1-sigma/2)}.           (G12)

This is the proposed inner/outer mixed cost with the actual level
derivative retained. It is valid at every headroom, all fractional
orders, and uses the same original law and observation. There is no
unweighted-to-Euler substitution. The first term uses the actual
backprojection mean score. Jensen permits replacing S by its larger
full joint Gaussian second moment if desired, but not conversely.

## 4. The remaining closure is explicit

G12 supplies a lower bound for the colored current only. A complete
argument must still add the actual base current and covariance-copy
derivative, retain a useful positive reserve (for example JNR on its
valid source region), and control the score energy S and level
derivative B with constants and terminal parameter order sufficient
for the original zero-birth construction. Its pointwise sublinear
growth in k does not establish NCF's required relative entropy clock.

Complete sources read: SCW35 exact
`7088fe67d26e4d509651a761cc66de3a164ddeca`; JNR35 exact
`851bbb3827e9411722e79f041f657aa4c3be28f2`; FPC35 exact
`344dcc32223b4817dd9fc03417fe81426c4461f4`; HHD35 exact
`c78a6b5ad72edea5f4c4c2cd442a5ff231d13eab`.
