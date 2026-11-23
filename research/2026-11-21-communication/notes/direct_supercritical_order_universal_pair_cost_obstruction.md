# UPO36 — Unequal stable rows obstruct universal difference costs at every order above one

21 November 2026. Author: `/root/direct_proof`.

**STATUS:** analytic auxiliary method obstruction; independent audit
requested. This extends the archived Cauchy URO29 argument to every fixed
`1<sigma<2`. It does not refute the target, memory couplings, costs using
the original source locations separately, or other uses of a single
kernel. The new ingredient is the full stable kinetic potential and its
global angular second-derivative and axial-cusp estimates.

The parent suggested that the favorable constant-row sign of
`L_sigma log|v|` above order one might reopen homogeneous angular
two-point costs. That sign alone does not remove the large-contrast
obstruction below. The conclusion allows **every joint Levy coupling**,
not only common-floor, shift, reflection, or positive-part residual
couplings.

## 1. Exact statement

Fix `1<sigma<2`. There is a finite number `R_*(sigma)` such that whenever
`Lambda/lambda>R_*(sigma)`, no function Phi with all the following
properties exists:

1. Phi is continuous away from `(Y,W)=(0,0)`, is `C^1` in Y and `C^2`
   in W there, with the indicated derivatives locally continuous.
2. Its logarithmic kinetic homogeneity is

       Phi(r^(1+sigma)Y,rW)=log r+Phi(Y,W), r>0.       (UPO1)

3. At every nonzero phase difference there is a joint Levy measure Q
   whose nonzero coordinate marginals are exactly

       Lambda |h_1|^(-1-sigma) dh_1,
       lambda |h_2|^(-1-sigma) dh_2,                 (UPO2)

   and whose coordinate-compensated generator satisfies

       W Phi_Y+G_Q Phi<0.                           (UPO3)

The joint measure may depend arbitrarily on the phase difference and
need not be centrally symmetric. Coordinate axes are allowed. No
measurable selector or paired-process construction is assumed.

Consequently there is no positive smooth kinetic homogeneous power
cost, of positive degree below sigma, with strictly negative controlled
generator for all pairs of admissible rows at these tuples. Indeed,
the logarithm of such a positive cost divided by its degree satisfies
UPO1, and the concave logarithm chain inequality transfers its strict
negative generator to UPO3.

This extends, rather than reclaims, the exact Cauchy result in
`research/2026-10-29-window/coupling_universal_row_cauchy_obstruction.md`,
blob `c383fc3e4cc808379198b3e4709172b8da8f2571`. Its positive-potential
input is ACO29, blob `34e0af28bd36562ed5fc662799e431d71dc8cc28`.
Both files were read in full. Their assertions were at sigma=1.

## 2. A self-contained scalar stable-kernel estimate

Write

    I_sigma f(v)=(1/2) integral delta_w^2 f(v)
                                      |w|^(-1-sigma)dw,
    c_sigma=integral (1-cos w)|w|^(-1-sigma)dw>0,
    C_sigma=c_sigma^(-1) I_sigma.

The Fourier multiplier of C_sigma is `-|xi|^sigma`. Let P_s denote
the semigroup with multiplier `exp(-s|xi|^sigma)`. For `0<b<1`, put

    F_b(s,x)=P_s(|.|^(-b))(x).

It is positive and smooth for s>0. For j=0,1,2,

    |partial_x^j F_b(s,x)|
                     <=C (|x|+s^(1/sigma))^(-b-j),
    |partial_s F_b(s,x)|
                     <=C (|x|+s^(1/sigma))^(-b-sigma). (UPO4)

Here and below constants may depend on the fixed sigma and b.

For completeness, these estimates do not require a kinetic heat-kernel
regularity theorem. The distributional Fourier transform of `|x|^-b`
is a positive constant times `|xi|^(b-1)`, as follows from the usual
Gamma integral for the cosine transform. At s=1, the transforms in
UPO4 are the corresponding factors

    (i xi)^j |xi|^(b-1) exp(-|xi|^sigma),
    -|xi|^(b+sigma-1) exp(-|xi|^sigma).

On a dyadic frequency annulus `|xi|~2^k`, k<=0, N integrations by
parts bound its inverse transform by

    C_N 2^(k beta) (1+2^k|x|)^(-N),

where beta=b+j or beta=b+sigma, respectively. The cutoff derivatives
of the exponential have the same scaled bound on these low annuli.
Summing below and above `2^k~|x|^-1`, with N>beta, gives
`C(1+|x|)^-beta`. The high-frequency pieces are rapidly decreasing,
by the exponential and integrations by parts. The inverse transforms
are bounded at the origin because the Fourier functions are integrable.
Stable scaling proves UPO4 for general s. Positivity follows from
the Levy semigroup representation; its density is bounded by Fourier
inversion, which also makes the convolution with `|.|^-b` finite.

## 3. Positive kinetic potential and its homogeneity

Set

    p=1+sigma,
    b=(3sigma-1)/(2(1+sigma)),
    q=p b-sigma=(sigma-1)/2.

Then

    sigma/(1+sigma)<b<(2sigma-1)/(1+sigma),
    0<b<1,        0<q<1/2.                        (UPO5)

Define

    U(x,v)=integral_0^infinity
               F_b(t^(1+sigma)/(1+sigma),x+t v)dt,
                                  (x,v)!=(0,0).   (UPO6)

At large t, UPO4 bounds the integrand by
`C t^(-b(1+1/sigma))`, an integrable power by UPO5. At small t it
is bounded if x!=0. If x=0 and v!=0, it is at most `C_v t^-b`,
also integrable. Thus U is finite and strictly positive off the origin.

The substitution `t=r^sigma s` gives exactly

    U(r^p x,rv)=r^(-q)U(x,v),
    U(-x,-v)=U(x,v).                              (UPO7)

Put `u(z)=U(1,z)`. For x!=0,

    U(x,v)=|x|^(-q/p)
                   u(sign(x)v/|x|^(1/p)).          (UPO8)

On compact subsets of x!=0 the potential is `C^1` in x and `C^2`
in v. Differentiate under the integral: near zero the spatial argument
stays away from zero; at infinity the jth velocity derivative has the
integrable bound

    C t^j t^(-(1+1/sigma)(b+j)), j=0,1,2.

The same argument gives locally continuous indicated derivatives.

## 4. Global angular bounds

First U(x,+/-1) is bounded and continuous for |x|<=1/4. On 0<t<1,
UPO4 gives the majorant `C|x+/-t|^-b`. Its integral on an interval
of length delta is at most `C delta^(1-b)`, uniformly in x. On
t>=1 use the integrable large-time bound. Uniform integrability near
the moving ballistic zero and dominated convergence elsewhere give
the assertion. In particular

    U(0,1)=U(0,-1)=c_0>0,
    u(z)~c_0|z|^(-q) as z->+/-infinity.             (UPO9)

Together with compact positivity, this also gives two-sided comparison
of U with a negative power of any fixed kinetic homogeneous norm.

The angular second derivative is

    u''(z)=integral_0^infinity
                  t^2 partial_xx F_b(t^p/p,1+t z)dt. (UPO10)

Here is a global bound without differentiating an unspecified tail
remainder. Let Z=|z|>=2 and gamma=1+1/sigma. Split the t integral into

    (0,1/(2Z)), [1/(2Z),2/Z], [2/Z,Z^sigma],
    [Z^sigma,infinity).

The first part is at most `C Z^-3`. On the second, `t^gamma` is
comparable to `Z^-gamma` and `t^2<=C Z^-2`. Changing variable
`y=1+t z` and using UPO4 gives the upper bound

    C Z^-3 integral_R (|y|+Z^-gamma)^(-b-2)dy
      <=C Z^(-3+gamma(b+1))
       =C Z^(-(sigma-1)/(2sigma)).                 (UPO11)

This treats the actual incoming ballistic crossing, including its
thin stable smoothing layer. On the third interval
`|1+t z|>=Zt/2`, so the bound is

    C Z^(-b-2) integral_(2/Z)^(Z^sigma) t^-b dt
                                  <=C Z^(-q-2).

On the fourth, the stable scale alone yields

    C integral_(Z^sigma)^infinity
                    t^(2-gamma(b+2))dt
                                  <=C Z^(-q-2).

The exponents are integrable by UPO5. All these estimates are absolute
and hold for both signs of z. It follows that

    M_0=||u||_infinity<infinity,
    M_2=||u''||_infinity<infinity,
    M_1=||u'||_infinity<infinity.                  (UPO12)

The last bound follows, for example, by the elementary interpolation
inequality for a bounded twice differentiable function with bounded
second derivative. There is no hidden cancellation assumption in
UPO11. The strict interval sigma>1 is used precisely to make its
exponent negative with the stated choice of b.

## 5. The axial odd cusp

For epsilon=+/-1 and x!=0, differentiate the integrand of U in time:

    d/dt F_b(t^p/p,x+epsilon t)
       =t^sigma partial_s F_b+epsilon partial_x F_b.

After integration, its endpoints are `-|x|^-b` and zero. Therefore

    U_x(x,epsilon)=-epsilon |x|^-b
         -epsilon integral_0^infinity
                   t^sigma partial_s F_b(t^p/p,x+epsilon t)dt. (UPO13)

Put a=|x|<1/4. On t<=a/2, UPO4 bounds the last integral by
`C a^(1-b)`. On `[a/2,2a]`, its absolute value is at most

    C a^sigma integral_R (|y|+a^(1+1/sigma))^(-b-sigma)dy
      <=C a^(-b+(1-b)/sigma).                      (UPO14)

On `[2a,1]` the bound is `C integral t^-b dt<=C`; above one it is
integrable by stable scaling. Thus, with
`r_0=-b+(1-b)/sigma>-b>-1`,

    U_x(x,epsilon)=-epsilon |x|^-b+O(1+|x|^r_0).

Continuity from Section 4 permits integration from zero, giving

    U(x,epsilon)=c_0
       -epsilon sign(x)|x|^(1-b)/(1-b)
       +O(|x|+|x|^(1+r_0)).                        (UPO15)

The error is smaller than the leading cusp, since `1+r_0>1-b`.
In particular this cusp is odd across x=0 and has exponent below one.

## 6. Exact full stable potential equation

For each t>0, stable scaling gives

    (v partial_x+C_sigma,v)F_b(t^p/p,x+tv)
          =v partial_x F_b+t^sigma partial_s F_b
          =d/dt F_b(t^p/p,x+tv).

Integrate first over a finite interval bounded away from zero. On
compact subsets of x!=0, the truncated potentials converge in
`C^1_x C^2_v` by Section 3. Their large-mark values are dominated by
U(x,.) and hence, by UPO8 and UPO12, by a finite uniform bound in v.
This passes the complete large tail by dominated convergence; the
local C^2 convergence passes the paired small marks. We obtain

    (v partial_x+C_sigma,v)U(x,v)=-|x|^-b, x!=0.     (UPO16)

No equation is claimed or used on x=0. There the cusp is used to
exclude the projective contact.

## 7. Every joint coupling is a small perturbation of the larger marginal

Fix the two rows UPO2 and let Q be any joint Levy coupling. For a
test f depending on W, its coordinate-compensated jump generator,
with cutoff radius r, is

    G_Q f(W)=integral [f(W+h_1-h_2)-f(W)
          -f'(W)(h_1 1_(|h_1|<=r)-h_2 1_(|h_2|<=r))]dQ. (UPO17)

Each coordinate row is even. Changing its compensation radius adds
zero drift, so r can be chosen separately at the current source.

At Y!=0 put

    kappa=c_sigma Lambda,
    r=|kappa Y|^(1/p),
    f(W)=U(kappa Y,W).

Then `||f^(j)||<=M_j r^(-q-j)`. Subtracting the generator of the
first marginal yields the absolutely convergent difference

    G_Q f-Lambda I_sigma f
       =integral [f(W+h_1-h_2)-f(W+h_1)
                         +f'(W)h_2 1_(|h_2|<=r)]dQ. (UPO18)

The absolute convergence and the following bound are obtained from
three disjoint regions.

On `|h_1|<=r, |h_2|<=r`, Taylor's theorem bounds the integrand by

    M_2 r^(-q-2)(|h_1 h_2|+h_2^2/2).

The marginal second moments on these intervals are at most
`2 Lambda r^(2-sigma)/(2-sigma)` and
`2 lambda r^(2-sigma)/(2-sigma)`. Cauchy--Schwarz therefore pays this
region by

    [2M_2 sqrt(Lambda lambda)/(2-sigma)
        +M_2 lambda/(2-sigma)] r^(-q-sigma).

On `|h_2|>r`, the contribution is at most

    (4M_0 lambda/sigma) r^(-q-sigma).

On `|h_1|>r, |h_2|<=r`, Taylor's theorem gives
`2M_1 r^(-q-1)|h_2|+M_2 r^(-q-2)h_2^2/2`. The region has Q mass
at most `2 Lambda r^-sigma/sigma`. Cauchy--Schwarz and the same
second marginal moment pay it by

    [4M_1 sqrt(Lambda lambda)/sqrt(sigma(2-sigma))
        +M_2 lambda/(2-sigma)] r^(-q-sigma).

Consequently

    |G_Q f-Lambda I_sigma f|
      <=[C_1 sqrt(Lambda lambda)+C_2 lambda] r^(-q-sigma), (UPO19)

where the finite constants are

    C_1=2M_2/(2-sigma)+4M_1/sqrt(sigma(2-sigma)),
    C_2=2M_2/(2-sigma)+4M_0/sigma.

This estimate includes arbitrary nonsymmetric joint dependence and
all receiving marks; only the two exact marginals were used.

## 8. The strict potential and projective contradiction

By UPO16 and the definition of kappa,

    (W partial_Y+Lambda I_sigma)U(kappa Y,W)
                         =-c_sigma Lambda r^(-q-sigma).

Hence UPO19 gives, for every admitted Q,

    (W partial_Y+G_Q)U(kappa Y,W)
       <=-[c_sigma Lambda-C_1 sqrt(Lambda lambda)-C_2 lambda]
                                                   r^(-q-sigma). (UPO20)

The bracket is strictly positive when, writing R=Lambda/lambda,

    c_sigma R>C_1 sqrt(R)+C_2.                    (UPO21)

For example take R_*(sigma) to be the square of

    [C_1+sqrt(C_1^2+4c_sigma C_2)]/(2c_sigma).

Define `B(Y,W)=-(1/q)log U(kappa Y,W)`. Its logarithmic homogeneity
is UPO1. At every Y!=0 the convex chain inequality, with the original
coordinate compensators retained, gives

    (W partial_Y+G_Q)B
       >=-[1/(q U(kappa Y,W))]
                     (W partial_Y+G_Q)U(kappa Y,W)>0              (UPO22)

for **every** Q. The integrals are finite: near departure all tests
are C^2 in velocity, and B has only logarithmic velocity growth.

Suppose a Phi satisfying UPO1--3 existed. The degree-zero function
`B-Phi` is continuous on the compact kinetic projective circle, so
it has a global maximum. This maximum cannot lie on Y=0. In the
chart W=1, UPO15 gives

    B(Y,1)=B(0,1)+c sign(Y)|Y|^(1-b)+o(|Y|^(1-b)), c>0,

while the C^1 spatial regularity of Phi gives an `O(|Y|)` change.
The difference has values on both sides of its axial value arbitrarily
nearby. The W=-1 chart reverses the odd cusp and has the same conclusion.

At a maximizing point with Y!=0, choose Q promised by UPO3. The
transport derivative of B-Phi is zero, every receiving increment is
nonpositive, and its first velocity derivative is zero, so even a
nonsymmetric joint compensation contributes no leftover term. Therefore

    (W partial_Y+G_Q)B
                     <=(W partial_Y+G_Q)Phi<0,

contradicting UPO22. This proves the statement.

## 9. Research scope

At each fixed order above one, sufficiently large contrast defeats
the entire smooth homogeneous difference-only two-row generator
criterion. A choice of angular shape, a thinner endpoint layer, or a
more general joint Levy transport cannot by itself remove this
obstruction. The contrast threshold is finite but not optimized.

The two constant unequal rows are a test of a **universal two-row
criterion**. They are not a claim that one original kinetic kernel
has those rows at every pair state, including the diagonal. A memory
coupling, a cost retaining both individual source locations, an
integrated native source identity, or a different PDE method remains
outside this argument. No target counterexample or new proper-class
regularity theorem follows from UPO36.
