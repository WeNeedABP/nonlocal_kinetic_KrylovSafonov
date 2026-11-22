# Full Gaussian ratios retain a joint-noise fractional reserve

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **JNR35**.
Status: proved pointwise-source full-mark estimate; independent audit
requested. The complementary source region and the whole observed
Fisher/copy comparison remain unpaid.

## 1. Exact source and provenance

Use FPC35, `communication_disjoint_power_field_colors_and_complete_current.md`,
exact `344dcc32223b4817dd9fc03417fe81426c4461f4`, and its audit
`90e0ff1e614c94ca4f88e0f084f8cdc50243571c`. The actual active field is
u in (0,1], its color is u^k, k>=4, and its positive Gaussian
backprojected Euler test is phi=K_Gamma^*T. At the source z the complete
paired FPC bracket, after dropping only its nonnegative curvature
reserve, is at least

    psi_(k,M)(s_+)+psi_(k,M)(s_-),
    M=1/u,   s_+=phi(z+Lw)/phi(z),
    s_-=phi(z-Lw)/phi(z),                           (J1)

with outside factor q(z,w)u^k phi(z)/2, where q is the ACTUAL even
sender row and 0<a<=q<=b. The stable measure is
nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2.

SCW35, `challenge_saturated_power_cap_paired_scalar_and_headroom_window.md`,
exact `7088fe67d26e4d509651a761cc66de3a164ddeca`, audited at
`0c213059d3c5a5b1ee955d67cad28db242a50716`, supplies the exact scalar

    psi_(k,M)(s)=min_(0<=r<=M)[s r^k-1-k(r-1)],
    F_(k,ell)(z)=psi_(k,M)(exp(z))+psi_(k,M)(exp(-z)),
    ell=log M,   h=(k-1)ell,
    S_k(z)=(k-1)[1-exp(-z/(k-1))]+exp(-z)-1.

For 0<=h<=1/96 it proves

    F_(k,ell)(z)>=S_k(z)/2-2z^2 1_(z<=48h),
    S_k(z)>=min(z^2,1)/12,                          (J2)

and the derivative of psi(exp(y)) lies in [0,M]. The challenge agent
also supplied the useful fixed-sum concavity reduction below. The
radial absorption and its joint Gaussian-noise consequence were
derived here after the root identified why a source-gradient-only
Fisher transfer fails on symmetric interlaced atom grids.

## 2. The exact joint receiver law and fixed-sum reduction

At the same sending point z define the probability law

    Q_z(dy)=K_Gamma(y-z)T(y)dy/phi(z),
    B_z(y)=L^T Gamma^(-1)(y-z),
    kappa^2=||L^T Gamma^(-1)L||.                    (J3)

This is the literal conditional Gaussian receiver law for the
backprojection, not an independently refitted posterior or process.
Gaussian completion of the square gives exactly

    s_+=exp(-b_w/2) E_(Q_z)exp(w.B_z),
    s_-=exp(-b_w/2) E_(Q_z)exp(-w.B_z),
    b_w=w^T L^T Gamma^(-1)Lw<=kappa^2|w|^2.         (J4)

The displayed moment generating functions are finite for the actual
fixed-stage Gaussian Euler test. The following scalar argument also
permits extended positive moments by monotone approximation.

Let S=E exp(xi), U=E exp(-xi), and

                 Z=arcosh E cosh(xi)>=0.

Then S+U=2cosh Z and SU>=1. Since psi_(k,M) is an infimum of affine
functions of its positive argument, it is concave. On the interval
S in [exp(-Z),exp(Z)], the symmetric concave function
psi(S)+psi(2cosh Z-S) is minimized at an endpoint. Therefore

    psi_(k,M)(S)+psi_(k,M)(U)>=F_(k,ell)(Z).        (J5)

Using the logarithmic Lipschitz constant M in J4 now yields

    psi_(k,M)(s_+)+psi_(k,M)(s_-)
       >=F_(k,ell)(Z_w)-M b_w,
    Z_w=arcosh E_(Q_z)cosh(w.B_z).                 (J6)

This retains conditional receiver variance even when
E_(Q_z)B_z=L^T grad log phi(z)=0.

## 3. A radial scaling fact absorbs the narrow bad window

For any real random variable xi define

                 Z(r)=arcosh E cosh(r xi), r>=0.

For every A>=1,

                         Z(Ar)>=A Z(r).            (J7)

Indeed t maps to cosh(A arcosh t) is convex for t>=1. Writing
t=cosh x, the sign of its second derivative is the sign of
A tanh x-tanh(Ax), which is nonnegative by concavity of tanh on
[0,infinity). Jensen gives J7. This proof does not replace the
moment generating function by its mean or variance.

Put V(r)=min(Z(r)^2,1). For 0<d_0<=1 and R>0, J7 gives the exact
window estimate

    int_0^R Z(r)^2 1_(Z(r)<=d_0) r^(-1-sigma)dr
       <=d_0^(2-sigma)
          [int_0^R V(r)r^(-1-sigma)dr+R^(-sigma)/sigma].          (J8)

To check it, on Z(r)<=d_0 one has
V(r/d_0)>=Z(r)^2/d_0^2. Substitute r=d_0 s and bound the additional
tail of V by 1. This is a radial comparison of the SAME conditional
receiver law at different marks. No averaging over a new source is
performed.

Choose a structural h_*>0 so that h_*<=1/96, 48h_*<=1, and

                   2b(48h_*)^(2-sigma)<=a/48.     (J9)

For every source with h=(k-1)log(1/u)<=h_*, apply J2, J6, and J8
on each direction omega, with R=1/kappa and xi=omega.B_z. The
positive part uses q>=a and the window/leverage use q<=b. The
positive V coefficient before absorption is a/24. Hence at least
a/48 remains after J9. The leverage integral is bounded by

    C_(d,sigma)b M kappa^2 R^(2-sigma)
                                     <=C_(d,sigma,a,b)kappa^sigma.

For the outer marks |w|>R, use the TRUE lower bound

    psi_(k,M)(s)>=-1-k(M-1)>=-1-2h.               (J10)

The last inequality follows from the same near-saturation range as
SCW. This pays the complete stable outer tail by C kappa^sigma,
with no factor growing with k. It does not extrapolate a small-mark
Taylor formula to the outer marks.

## 4. The retained action controls the full joint fractional moment

For every real xi and r>=0,

    min([arcosh E cosh(r xi)]^2,1)
                         >=(1/2) E min(r^2 xi^2,1).             (J11)

If Z<=1, use E(cosh(r xi)-1)>=r^2 E xi^2/2 and
cosh Z-1<Z^2 on [0,1]. If Z>=1, the right side is at most 1/2.
Thus no reverse comparison between a rare-event exponential moment
and its second moment is being assumed.

The stable polar identity is

    int_(R^d) min((w.B)^2,1)nu(dw)
       =[1/(2-sigma)+1/sigma]
         int_(S^(d-1))|omega_1|^sigma d omega |B|^sigma.         (J12)

Truncating at |w|<=1/kappa loses at most
|S^(d-1)|kappa^sigma/sigma, uniformly in B. Combining J8--12 gives
the pointwise-source theorem: for h<=h_*, the FULL paired current
in J1 satisfies

    (1/2)int q(z,w)u^k phi(z)
                   [psi_(k,M)(s_+)+psi_(k,M)(s_-)]nu(dw)
       >=u^k phi(z)
           [c_* E_(Q_z)|L^T Gamma^(-1)(Y-z)|^sigma
                                                    -C_*kappa^sigma]. (J13)

Here c_*,C_*>0 depend only on d,sigma,a,b. They are independent of
k>=4, the fixed classical stage, and the conditional receiver law.
The original FPC paired-curvature reserve only improves this bound.
The Gaussian noise in J13 is the FULL source-to-receiver variable,
not only its conditional mean. In particular J13 survives the
symmetry example in which every source backprojection gradient is zero.

For actual fixed-stage classical fields the original FPC products
have ordinary full-tail meaning. Alternatively all lower bounds can
first be formed on common annuli and with finite conditional moments;
J10 bounds the outer negative part, the quadratic small-mark expansion
is valid at the fixed source, and nonnegative reserves pass by Fatou.
No separate divergent gain and loss is subtracted.

## 5. Exact affine-log calibration at every fractional order

If the receiving logarithmic test is affine, s_+=exp(g.w) and
s_-=exp(-g.w), the saturated scalar has an explicit full stable
integral. Put n=k-1>=3. Then

    I_sigma(k):=int_0^infinity S_k(z)z^(-1-sigma)dz
      =Gamma(1-sigma)[n^(1-sigma)-1]/sigma,       sigma!=1,
      =log n,                                  sigma=1.        (J14)

There is no analytic-continuation assumption in this formula.
Integration by parts and the positive identity

    exp(-z/n)-exp(-z)=int_(1/n)^1 z exp(-az)da

give

    I_sigma(k)=Gamma(2-sigma)/sigma
                                 int_(1/n)^1 a^(sigma-2)da,

which is finite and positive for every 0<sigma<2. Consequently

    int_(R^d) S_k(|g.w|)nu(dw)
         =I_sigma(k) int_(S^(d-1))|omega_1|^sigma d omega |g|^sigma.

The constants have a uniform positive lower bound for k>=4. Their
large-k growth is k^(1-sigma) for sigma<1, log k for sigma=1,
and a finite positive limit for sigma>1. This exact calculation
calibrates the genuine fractional, rather than quadratic, nature
of the retained full-mark action.

## 6. What is not supplied

J13 applies only to actual sending points with
(k-1)log(1/u)<=h_*. The complementary source region is not discarded
when integrating the original FPC current. PGC's ordinary gray-mass
bound does not by itself pay its Euler-weighted contribution.

Even on the good source region, the right side is a joint-noise
sigma moment. A closing kinetic argument must compare this actual
joint moment, the remaining source current, and any variable-power
KL reserve to the actual quadratic Gaussian copy. Replacing the
joint noise by its mean loses variance and is invalid. Conversely,
promoting a sigma moment to a uniform quadratic moment without
retaining the source support, receiver tails, or actual posterior
structure is not done here. The unrestricted Holder target remains
unresolved.
