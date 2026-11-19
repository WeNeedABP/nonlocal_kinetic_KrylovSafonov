# PEB32: a polynomial causal observer has an unbounded endpoint ratio

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Status: self-contained auxiliary-kernel countercalibration; independent
audit requested. This is NOT a native PDE counterexample and does not
decide an integrated live conditional-label current.

Root and alternative identified the geometric concern: a continuous
range of kinetic slopes has no vertical atom. Along (x,v)=(0,R), a
single large velocity jump must have slope-age O(1/R) to keep x bounded.
The endpoint vertical generator has no such factor. The following
elementary density argument makes that concern rigorous for polynomial
tempering, including the untempered causal stable observer.

## 1. The exact probability law and endpoint operator

Use one velocity dimension, hence phase z=(x,v) in R^2. Fix
0<sigma<2, a>=0, m>=0, and c>0. At observer age h=1 define the
symmetric Levy measure

    M = c int_0^1 (1-u)^m (D_u)_* j(w)dw du,
    D_u w=(u w,w),
    j(w)=(1+w^2)^(-a/2)|w|^(-1-sigma).               (PEB1)

Let K be the probability law with Levy exponent

    Khat(xi,eta)=exp[-int (1-cos(xi x+eta v))M(dx,dv)].

There is no Brownian part. The endpoint vertical Levy row is

    b(w)=c j(w),
    L_b f(x,v)=(1/2)int b(w)
                   [f(x,v+w)+f(x,v-w)-2f(x,v)]dw.    (PEB2)

The claim is that K has a smooth strictly positive probability density,
still denoted K, and for some c_1>0,C_1<infinity,

              (L_b K)(0,R)/K(0,R)>=c_1 R-C_1
                                     for all sufficiently large R.
                                                               (PEB3)

Thus no global upper bound L_b K<=C K, or C K/h after scaling, can
hold for this observer. The sign and the upper-bound direction matter:
the one-sided LOWER second-difference bounds in HLC/HCE are unaffected.

## 2. The bounded-mark density is Schwartz and positive at zero

Split M into |w|<=1 and |w|>1. Let P_s be the infinitely divisible
probability law of the small-mark part and Psi_s its real exponent.
On any fixed interior slope interval I subset (0,1), the weight
(1-u)^m is bounded below positively. The one-dimensional integral

    int_(|w|<=1) [1-cos(t w)]j(w)dw >= c_2 |t|^sigma-C_2

follows by rescaling |w| by |t| when |t|>=1; for bounded t increase
C_2. Consequently

    Psi_s(xi,eta)>=c_3 int_I |u xi+eta|^sigma du-C_3
                     >=c_4 |(xi,eta)|^sigma-C_3.     (PEB4)

The last inequality follows by homogeneity and compactness on the unit
circle: the integral can vanish only if the affine function u xi+eta
vanishes on an interval, forcing xi=eta=0.

Every derivative of Psi_s of order at least two is globally bounded:
each differentiated integrand has a bounded directional coefficient
times |w|^n, and int_(|w|<=1)|w|^n j(w)dw<infinity for n>=2.
Its first derivative is bounded by C|(xi,eta)| using |sin t|<=|t|.
The exponent itself has at most quadratic growth. It follows that
exp(-Psi_s) and ALL its derivatives decay faster than every polynomial,
by (PEB4). Fourier inversion therefore gives a Schwartz probability
density p_s, with every derivative also Schwartz.

Moreover

    p_s(0)=(2pi)^(-2)int exp(-Psi_s(xi,eta))d xi d eta>0,

because the integrand is positive and integrable. Continuity makes p_s
strictly positive on some neighborhood of the origin. Global positivity
of p_s is not needed below.

## 3. The full density and its second derivative have polynomial tails

For the large-mark part the map (u,w)->(u w,w) has Jacobian |w|.
Its finite Levy measure therefore has the genuine phase density

    f(x,v)=c 1_(|v|>1, 0<x/v<1)
            (1-x/v)^m (1+v^2)^(-a/2)|v|^(-2-sigma).
                                                               (PEB5)

Put n=2+sigma+a>2 and F_n(z)=(1+|z|)^(-n). On the support of f,
|v|<=|z|<=sqrt(2)|v|, so 0<=f<=C F_n. In dimension two,

                         F_n*F_n<=C_n F_n.           (PEB6)

To verify this, split the convolution into |y|>=|z|/2 and
|z-y|>=|z|/2. One factor is bounded by C F_n(z), and the other is
integrable since n>2. The same argument gives
|D^ell p_s|*F_n<=C_ell F_n for every fixed derivative, using its
Schwartz decay.

Let lambda_big=int f. The compound Poisson law of the large marks is

    e^(-lambda_big) delta_0
       +e^(-lambda_big)sum_(r>=1) f^(*r)/r!.

The convolution estimate (PEB6) bounds its density part by C F_n;
the exponential series converges despite the exponential-in-r
convolution constants. Convolving with p_s proves

    K(z)+|partial_v^2 K(z)|<=C F_n(z).               (PEB7)

The same reasoning gives all smooth derivatives of K. In particular
K is a genuine nonnegative smooth probability density and
K>=e^(-lambda_big)p_s is strictly positive near zero.

In fact K(z)>0 at EVERY z. To check this without a support theorem,
choose y far inside the positive cone 0<y_x/y_v<1. For any prescribed
z, when y is sufficiently large, z-y is far inside the negative cone
with the same strict slope inequalities. Both f(y) and f(z-y) are
strictly positive on a neighborhood of such a y, so f*f(z)>0. The
two-large-jump term convolved with the probability density p_s is
therefore strictly positive at every z.

## 4. The endpoint jump sees one fewer power

Take z_R=(0,R), R large. Choose delta>0,c_5>0 so
K(0,v)>=c_5 for |v|<=delta. The part of the endpoint generator with
w in [-R-delta,-R+delta] is a positive incoming contribution of size
at least

    int_(-R-delta)^(-R+delta) b(w)K(0,R+w)dw
                         >=c_6 R^(-1-sigma-a)
                          =c_6 R^(-(n-1)).          (PEB8)

For clarity split (PEB2) at |w|=1. Symmetry makes its large-mark part
exactly int_(|w|>1)b(w)[K(z_R+(0,w))-K(z_R)]dw. All other incoming
terms there are nonnegative, while its total outgoing part is at most
C K(z_R)<=C R^(-n), since the large endpoint rate is finite.

For |w|<=1, Taylor's integral remainder and (PEB7) give

    delta_(0,w)^2 K(z_R)>=-C R^(-n)w^2,

because all intermediate velocities are within one of R. The stable
second moment on |w|<=1 is finite. Hence the small-mark contribution
is bounded below by -C R^(-n). Combining this with (PEB8) gives

    L_b K(0,R)>=c_6 R^(-(n-1))-C R^(-n).             (PEB9)

For all large R the numerator is positive. Divide by the strictly
positive K(0,R)<=C R^(-n) from (PEB7) to obtain (PEB3).

No asymptotic density equivalence, one-big-jump theorem, or unproved
lower tail estimate was used. An upper density/derivative bound and
one explicit positive endpoint receiving interval suffice.

## 5. Scope for current observer experiments

This applies for every a>=0, including a=0, and every fixed m>=0.
Polynomial tempering does not remove the endpoint slope codimension.
Replacing j by a finite positive mixture of such polynomial tails
leaves the proof unchanged, with the slowest decay exponent. In
particular adding a positive but arbitrarily small untempered stable
component along this SAME continuous causal slope family does not
restore a global upper endpoint ratio. Constants may depend on its
weight, but the ratio is still unbounded as R grows.

The conclusion does NOT cover adding an independent full-phase law
of a different geometry, a vertical atom in the observer Levy measure,
or a different signed flow identity. Those alterations have their own
transport/source obligations and must be checked separately.

Finally, an unbounded pointwise L_bK/K does not prove that the full
integrated live native current is negative or unpayable. Native field
differences, power convexity, receiving work, and posterior decision
regret may compensate after integration. This note rules out only the
proposed GLOBAL pointwise endpoint-generator upper bound as the device
for suppressing that still-explicit live term.
