# A growing-headroom joint reserve and an exponential native tail debit

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **FHR35**.
Status: proved full-mark source estimates; independent audit requested.
No quadratic-copy closure or integrability of a terminal 1/age error
is inferred from the absolute tail estimate below.

## 1. Exact current and dependencies

Keep the actual FPC power color u^k, k>=4, its actual Gaussian Euler
backprojection phi=K_Gamma^*T, and its even row a<=q<=b. Write

    M=1/u,  h=(k-1)log M,
    Q_z(dy)=K_Gamma(y-z)T(y)dy/phi(z),
    B=L^T Gamma^(-1)(Y-z),   m=E_(Q_z)B,
    kappa^2=||L^T Gamma^(-1)L||.                    (F1)

The full paired colored current is bounded below by

    C_z=(u^k phi/2)int q(z,w)
                  [psi_(k,M)(s_+)+psi_(k,M)(s_-)]nu(dw),
    s_+=phi(z+Lw)/phi(z),   s_-=phi(z-Lw)/phi(z),                 (F2)

with the original nonnegative paired-height reserve retained if desired.
All inactive sources have nonnegative receiving births.

Complete dependencies read: FPC35 `344dcc32223b4817dd9fc03417fe81426c4461f4`;
SCW35 `7088fe67d26e4d509651a761cc66de3a164ddeca`; JNR35
`851bbb3827e9411722e79f041f657aa4c3be28f2`, audited at
`4d244b2733974f0ee01273d2754b9cca9dedac09`; and the root's GNP35
`root_global_saturated_power_negative_part_and_mixed_height_cost.md`,
exact `36e1b38c4c07c122aae7b820390862c1c18649ce`, audited at
`752f861a981900d018282aad810efc334a01c0fb`.
The root proposed retaining positive power-cap action at finite
headroom; the threshold and radial joint-noise extension are proved here.

## 2. A positive threshold at headroom proportional to k

For 1<=M<=21/20 and every k>=4,

    F_(k,M)(z):=psi_(k,M)(e^z)+psi_(k,M)(e^(-z))
                 >=1/2 whenever z>=8(1+h).         (F3)

Indeed this z is above h, so the exact second branch from SCW is

    F=(k-1)[1-e^(-z/(k-1))]+M^k e^(-z)-1-k(M-1).

Put n=k-1. Since k(M-1)<=kM log M<=7h/5, if z<=n then
F>=z/2-1-7h/5>=3+13h/5. If z>=n, then

    F>=n(1-e^(-1))-1-k/20
       >=4(1-e^(-1)-1/20)-(2-e^(-1))>1/2.

The lower bound in the last line increases with k. Thus F3 is uniform
in k and does not assume that h itself is a small constant.

The limit at fixed h is also exact: with M=exp(h/(k-1)),

    F_(k,M)(z) -> 0,                     z<=h,
    F_(k,M)(z) -> z-h-1+exp(h-z),         z>=h.       (F4)

The limit is nonnegative. F3 is a finite-k statement, not an inference
from this limit.

## 3. Threshold moments of the actual conditional Gaussian receiver

For a direction omega set

    Z_omega(r)=arcosh E_(Q_z)cosh(r omega.B),
    A_h=8(1+h),
    I(w)=1_(Z_(w/|w|)(|w|)>=A_h).

JNR's same-source identities give

    Z_omega(Ar)>=A Z_omega(r),       A>=1,           (F5)

and its fixed-sum concavity reduction gives the actual pair lower
bound F_(k,M)(Z_omega(r))-M b_w before any negative-part estimate,
where b_w<=kappa^2|w|^2.

Let r_h(omega) be the first radius at which Z_omega reaches A_h.
For a zero projected noise variable set r_h=infinity. Then

    int_0^infinity I(r omega)r^(-1-sigma)dr
                                      =r_h(omega)^(-sigma)/sigma.

On r<r_h, F5 gives Z_omega(r)<=A_h r/r_h. Therefore

    int_0^infinity min(Z_omega(r)^2,1)r^(-1-sigma)dr
       <=[1/(2-sigma)+1/sigma](A_h/r_h)^sigma.      (F6)

JNR11 gives the reverse lower bound by one half of the corresponding
integral of E min(r^2(omega.B)^2,1). Also Jensen gives
Z_omega(r)>=r|omega.m|. Integrating in omega proves, with positive
structural constants,

    int I(w)nu(dw)
       >=c_(d,sigma)(1+h)^(-sigma)
                          [E_(Q_z)|B|^sigma+|m|^sigma].          (F7)

The sum in F7 is obtained by dividing the positive threshold action
between its two separately proved bounds. It remains valid at
conditional mean zero and for every 0<sigma<2.

## 4. Combine the positive threshold with the genuine mean loss

The root's GNP estimate gives, at every mark,

    pair>=-A_w-M b_w,
    A_w=6 min{M(w.m)^2/k, k(M-1)^2/M},
    pair>=-C_0,       C_0=2[1+k(M-1)].             (F8)

On I(w)=1, F3 and the full-ratio reduction also give
pair>=1/2-M b_w. Combining these three bounds, without replacing
the negative part by a possibly much larger moment-generating-function
surrogate, gives

    pair>=I(w)/2-A_w-min{M b_w,C_0+1/2}.           (F9)

For example subtract I/2 first; the resulting quantity is at least
-A_w-Mb_w and at least -(C_0+1/2), and then use the elementary
minimum inequality from GNP.

Full stable polar integration, F7, and a<=q<=b now prove

    C_z>=u^k phi {
       c(1+h)^(-sigma)[E|B|^sigma+|m|^sigma]
       -C k^(1-sigma)M^(sigma-1)(M-1)^(2-sigma)|m|^sigma
       -C kappa^sigma M^(sigma/2)
                              [1+k(M-1)]^(1-sigma/2)}.          (F10)

Here c,C depend only on d,sigma,a,b. Every mark is present. The
optimized last term, rather than the nonintegrable quadratic
Gaussian leverage at all large marks, pays the true outer tail.
No source or receiving law has changed.

## 5. A genuine positive reserve up to square-root headroom

There are structural k_0>=4 and eta_0>0 such that, for

                  k>=k_0,       0<=h<=eta_0 sqrt(k),            (F11)

the actual current satisfies

    C_z>=u^k phi {
        c(1+h)^(-sigma) E_(Q_z)|B|^sigma
                         -C kappa^sigma(1+h)^(1-sigma/2)}.      (F12)

To prove it, choose k_0,eta_0 so F11 implies M<=21/20. In that
range the adverse mean coefficient in F10 is at most
C h^(2-sigma)/k. Its ratio to the retained mean threshold coefficient
is at most

                     C(1+h)^sigma h^(2-sigma)/k.

For h<=1 this is O(1/k); for h>=1 it is O(h^2/k). Thus the mean
loss absorbs after increasing k_0 and decreasing eta_0. This uses
F7's separate mean bound, not the false Jensen inequality
|E B|^sigma<=E|B|^sigma when sigma<1. The remaining curvature factor
is bounded by C(1+h)^(1-sigma/2), proving F12.

This extends JNR's fixed-small-headroom theorem to a growing range.
It is still a weighted fractional joint-noise reserve, not an
unqualified quadratic Gaussian Fisher estimate.

## 6. Native scaling and an exact bad-source Euler/noise bound

Use the actual capped native fields and take fixed beta>0, p>0 with

    k=beta H/p,       kp=beta H>=4.

If f_i<=L_k:=c_1 H/sqrt(k), with a sufficiently small structural
c_1, then f_i/H<=1/2 and
h_i=(k-1)[-log(1-f_i/H)]<=2k f_i/H<=eta_0 sqrt(k).
For fixed beta,p, L_k is a constant multiple of sqrt(pH/beta) and
tends to infinity. Thus F12 applies on an increasing unscaled-height
band of the ACTUAL native history.

There is also a full Gaussian moment estimate on the complement.
Let xi=Gamma^(-1/2)(y-z) in the source/output joint law. For any
threshold L>0, any color i, and any fixed 0<c<1/2, conditional Holder
gives

    int_(f_i>=L) u_i^(k-1) phi_i
                            E_(Q_z) exp(cp|xi|^2/2) dmu
       <=p C_c^(p/2) M exp[-(beta/2-1/H)L],
    C_c=(1-2c)^(-n/2),                             (F13)

where n is the full phase dimension. To check this, on the indicated
active set,

    u_i^(k-1)<=exp[-(kp/2-1)L/H]u_i^(k(1-p/2)).

Holder in the original Gaussian source integral bounds the latter
weight, with the exponential noise factor, by
a_i^(1-p/2)B_c^(p/2). Multiplication by the ACTUAL Euler test
pP^(1-2p)a_i^(p-1)a_j^p leaves nonnegative exponents
1-2p,p/2,p,p/2 summing to one. Integrating gives F13.
This is a same-prior full-phase estimate. It is not a receiving-row
comparison or a transfer from an original velocity-fiber observer.

Since beta H>=4, F13 is at most C_p M exp(-beta L/4).
It controls both the mass and the second Gaussian-noise moment of
u_i^(k-1)phi_i on that set. Jensen and Holder then give the corresponding
mean-score sigma moment for every 0<sigma<2. Applying GNP8 yields the
absolute full bad-current estimate

    sum_i int_(f_i>=L) C_(i,z) dmu
       >=-C_(d,sigma,a,b,p) M k^(1-sigma/2)
                             kappa^sigma exp(-beta L/4).        (F14)

Inactive source births are nonnegative, so including f_i>=H does not
alter it. In F14 the score term k^(1-sigma) is bounded by
k^(1-sigma/2), while the Gaussian moment constant is allowed to
depend on fixed p. All full tails are already paid by GNP.

At L=L_k and fixed beta,p, the coefficient in F14 tends to zero
exponentially in sqrt(H), despite its polynomial k factor. This is
an ABSOLUTE error coefficient, not a relative multiple of E.

## 7. Exact remaining use

F12 and F14 now cover every colored source: the native low-height band
has a positive weighted joint-noise reserve, and its complement has an
explicit exponentially small full-current debit. The ordinary base
current and the actual covariance-copy derivative remain to be added.

In particular, when kappa^sigma is proportional to 1/(T-t), F14 alone
is not integrable at the terminal face. Taking the small coefficient
outside that divergent integral is invalid. NCF's algebraic native
fine face, the actual power-root transformation, any revealed-clock
cancellation, and the true gray history must be combined with their
correct parameter order before a closure follows. No such closure is
claimed here.
