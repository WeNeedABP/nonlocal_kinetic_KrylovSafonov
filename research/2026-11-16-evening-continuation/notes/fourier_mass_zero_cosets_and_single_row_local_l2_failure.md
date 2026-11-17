# Mass-zero Fourier cosets: one actual row with non-L2 differences from smooth product sources

Date: 2026-11-17 UTC. Author: `/root/fourier_contrast`.
Identifier: **MZD26**, version 1.
Status: complete auxiliary obstruction candidate; independent audit required.

SBO proves that individual adjoint columns can fail local L2. A mass-zero
difference might cancel the zero-frequency concentration responsible for
that example. The shifted frequency coset below shows that mass zero
alone does NOT restore such an L2 estimate. The low state is a small
nonzero frequency whose physical frequency remains fixed after scaling.

The result concerns actual signed differences of TWO genuine probability
laws for ONE fixed coefficient row. It does not refute total-variation
overlap, a Holder estimate for transition laws, or the authoritative
bounded-classical-solution target.

## 1. Precise assertion and fixed parameters

Fix d=2, sigma=1/4 and p=1/8. There exist fixed 0<lambda<Lambda, one
Borel increment-even stable-comparable kinetic row q in FMP's general
timewise Fourier-measure class, two fixed smooth compact spatial
probability densities f_+,f_-, and ONE fixed full smooth Student velocity
probability density eta such that the following holds.

Let mu_t^+,mu_t^- be the actual conservative laws with the SAME row q
and initial laws f_+ tensor eta and f_- tensor eta. Put

    Sigma_t=(pi_x)#(mu_t^+-mu_t^-).

Then for every r>0 and every open time interval J containing T_*=3/4,

    dt Sigma_t(dx) is not an L2 signed density on J times B_r(0).
                                                               (MZD1)

The interval may be intersected with (0,1). If a local signed density
exists, its squared L2 norm is infinite. Otherwise MZD1 has that literal
measure meaning. In particular Sigma_t has total mass zero for all t.
The source laws, their signed difference and q are fixed once and for all.

Use LPF/SBO's fixed Mellin powers

    beta_-=1/320,    beta_*=1/160,    beta_+=1/128.

Choose the SAME sufficiently small c>0 from LPF's MCL sign calculation,
so R_(beta_*)(c)>1, and fix

    epsilon=1/R_(beta_*)(c),
    lambda=1-epsilon,    Lambda=1+epsilon.

Thus epsilon is a fixed strict ratio below one. Put

    j(w)=round(c w/|w|^2),    w!=0,

using componentwise nearest-integer rounding with a Borel odd convention.
No physical tail or marks with j(w)=0 are deleted.

## 2. Two genuine smooth sources with a nonnegative signed transform

Choose a nonnegative smooth compact probability density phi supported
in a sufficiently small ball about zero, so phihat(e_1)!=0. For example,
support in |x|<pi/4 ensures the real part of phihat(e_1) is positive.
Set

    a_X=phi*phi_tilde,    g=-Delta a_X.

Then g is real, smooth, compact, not zero, and

    int g=0,
    ghat(k)=|k|^2|phihat(k)|^2>=0,
    ghat(e_1)>0.                                        (MZD2)

Choose a smooth compact probability density b strictly positive on a
neighborhood of supp(g), with its support in a larger fixed ball.
Compactness gives b_*>0 on supp(g). Fix a number a>0 so small that
a||g||_infinity<=b_*/2 and put

    f_+=b+a g,    f_-=b-a g.                            (MZD3)

Both are nonnegative smooth compact probability densities and are
strictly positive on their common interior wherever b>0. They have
the common positive base b, and their difference is exactly 2a g.
No derivative is being declared a positive probability density.

Take eta(v)=C(1+|v|^2)^(-A), with A>d/2 and 2A-d>p, fixed. The native
Student receiver eta proportional to <v>^(-2(d+sigma)) is allowed.
Its Fourier transform is strictly positive at every finite frequency,
as follows from its positive Gaussian gamma mixture. The initial
SIGNED phase characteristic function is therefore

    F_0(k,l)=2a |k|^2|phihat(k)|^2 etahat(l)>=0          (MZD4)

for every real k,l. It vanishes at k=0, including at the total-mass
frequency (0,0), but is positive at (e_1,t e_1) for every finite t.
The two individual characteristic functions need not be nonnegative.

## 3. The periodic frequency chain on a shifted coset

Consider the full nonkinetic row

    q_per(y,w)=1-epsilon cos(j(w) dot y)

on REAL R^d, with its periodic coefficients. Its bounded actual
characteristic equation, valid at every real frequency r, is

    partial_t F_t(r)=-|r|^sigma F_t(r)
       +(epsilon/2)int(1-cos(r dot w))
                    [F_t(r+j(w))+F_t(r-j(w))]nu(dw).   (MZD5)

The normalization is the RPF one: int(1-cos(r dot w))nu(dw)=|r|^sigma.
For a fixed kappa in K={theta e_1:0<=theta<=1/4}, the set
kappa+Z^d is invariant under these frequency jumps.

The positive auxiliary frequency chain waits at r with rate |r|^sigma,
chooses its mark with density (1-cos(r dot w))nu(dw)/|r|^sigma and a
fair sign, moves to r+/-j(w) with probability epsilon, and otherwise
is killed. The number of accepted events before killing has a
geometric tail. This provides the same conservative-before-killing
bounded semigroup and Neumann representation as RPF, without an
assumption of bounded holding rates.

We STOP this chain upon its first hit H_kappa of the state kappa.
Let D be its killing time, and define, for n in Z^d,

    F_kappa(n)=P_(n+kappa)(H_kappa<D),
    G_kappa(n)=E_(n+kappa)[exp(-H_kappa)1_(H_kappa<D)].

Their value at n=0 is one by definition of the stopping time. For
n!=0 they obey the same boundary-value equations as RPF, with

    (T_s^kappa f)(n)
      =epsilon/[2(|n+kappa|^sigma+s)]
         int(1-cos((n+kappa) dot w))
                    [f(n+j(w))+f(n-j(w))]nu(dw),

    F_kappa=T_0^kappa F_kappa,
    G_kappa=T_1^kappa G_kappa.                          (MZD6)

Each row mass is at most epsilon. At kappa!=0 the original chain may
leave or be killed after reaching kappa. The STOPPED quantities in
MZD6 do not assert that kappa is an absorbing state of MZD5.

## 4. Mellin barriers uniformly over the small frequency offset

For f_b(n)=(1+|n|)^(-b), 0<b<d, the rounded-label asymptotic is

    T_s^kappa f_b(n)/f_b(n) -> epsilon R_b(c),

uniformly in kappa in K and in the direction of n as |n| tends to
infinity, for s=0,1.                                  (MZD7)

Here is the additional uniformity beyond RPF7. Use N=|n+kappa| and
e=(n+kappa)/N, change w=z/N, and write

    j(z/N)/N=c z/|z|^2+O(1/N).

Replacing n+kappa by the integer argument n in f_b adds only the
bounded shift -kappa, hence another O(1/N) in these rescaled arguments.
The bound is uniform over K. Away from zero, infinity and the two
cancellation points +/-c e, convergence is uniform. Near zero the
majorant is C|z|^b times the quadratic cosine factor. Near a cancellation
point the same inversion coordinate gives bounds C|u|^(-b) for
|u|>C/N and C N^b for |u|<=C/N. The integrated mass over |u|<delta
is at most C delta^(d-b), uniformly in n,kappa,e. At infinity the
stable tail is integrable. Thus the full RPF uniform-integrability
proof survives the bounded coset shift, proving MZD7.

The finite-ball lower boundary constants can also be uniform in
kappa. For any fixed n!=0, a set of positive mark measure with
j(w)=-n allows a direct accepted hit of kappa. This mark cell is
bounded away from zero and infinity. The integral of
1-cos((n+kappa) dot w) over its interior is continuous and strictly
positive in kappa in K: n+kappa never vanishes, and a nonzero linear
frequency cannot have cosine one on an open mark set. Its minimum
on K is positive. The exponential holding denominator in MZD6 is
also uniformly bounded on every such finite set.

LPF's strict Mellin inequalities and the bounded maximum principle
therefore give fixed c0,C0>0, UNIFORMLY kappa in K,

    F_kappa(n)<=C0(1+|n|)^(-beta_-),
    G_kappa(n)>=c0(1+|n|)^(-beta_+).                   (MZD8)

The maximum-principle proof is exactly the RPF contraction argument,
using row mass <=epsilon<1 off the finite boundary ball and the
prescribed value one at the target. Constants cover that entire
finite ball uniformly by the preceding direct-hit bound.

Let

    T_N=max(1, log(2C0/c0)
                  +(beta_+-beta_-)log(1+N)).

Since the probability of hitting by time T is nondecreasing,

    G_kappa(n)<=P(H_kappa<=T,H_kappa<D)+exp(-T)F_kappa(n).

It follows that, for t>=T_N and |n|<=N,

    P_(n+kappa)(H_kappa<=t,H_kappa<D)
                 >=(c0/2)(1+|n|)^(-beta_+).           (MZD9)

After a hit, retaining NO further event up to time t has probability
exp[-|kappa|^sigma(t-H_kappa)]. Therefore the ORIGINAL, unstopped
frequency semigroup has the lower bound

    P_(n+kappa)(Z_t=kappa, alive)
       >=exp[-|kappa|^sigma t]
                   P(H_kappa<=t,H_kappa<D).            (MZD10)

This explicit survival factor is the key difference from RPF's
absorbing zero-frequency argument.

## 5. Positivity for the actual signed kinetic laws

For any Borel timewise row consisting of the baseline one and negative
cosines of amplitude epsilon, FMP gives the actual characteristic
equation

    F=G+epsilon K F,

with K positive and norm at most one. This applies by subtraction to
the two actual probability laws in MZD3: the signed characteristic is
bounded by two, and its Neumann remainder is at most 2 epsilon^K.
The nonnegative initial transform MZD4 therefore implies

    F_t(k,l)>=0 for ALL real k,l,t.                    (MZD11)

Moreover the exact free term is a lower bound:

    F_t(k,l)>=exp[-int_0^t|l+(t-r)k|^sigma dr]
                                      F_0(k,l+t k).   (MZD12)

This is an order of Fourier coefficients under a positive linear
operator. Neither the signed physical measure nor the difference
of its initial densities is claimed to be nonnegative.

## 6. One fixed Borel row, and a positive low mode at every entrance

Use the SBO disjoint intervals

    S_j=T_*-2^(-j-1),    T_j=T_*-2^(-j-2),
    H_j=2^(-j-2),    N_j=ceil(exp(j^2)),    j>=1,

and now define

    M_j=max(4, ceil([(1+sigma)T_(N_j)/H_j^(1+sigma)]^(1/sigma))).

For t in [S_j,T_j), put a_t=T_j-t and set

    q(t,x,v,w)=1-epsilon cos(
          j(M_j a_t w) dot M_j[x+a_t v]).              (MZD13)

Set q=1 off these intervals, including t>=T_*.

This is ONE Borel original-even row in [lambda,Lambda]. Its Fourier
representation uses the symmetric two-atom measure at
+/-(M_j j(M_j a_t w),a_t M_j j(M_j a_t w)), with multiplier -1.
The zero-label physical marks retain coefficient 1-epsilon. FMP's
general timewise full-activity construction and uniqueness apply on
the whole interval, including the accumulation time. Thus the two
laws used in MZD1 are genuine laws with this SAME fixed q.

Set kappa_j=e_1/M_j, which lies in K. At the start of burst j, the
projected signed characteristic at that small frequency is

    F_(S_j)(M_j kappa_j,M_j H_j kappa_j)
                    =F_(S_j)(e_1,H_j e_1).

By MZD12, H_j+S_j=T_j and T_j<=1,

    F_(S_j)(e_1,H_j e_1)
       >=exp[-1/(1+sigma)]
          2a|phihat(e_1)|^2 min_(0<=t<=1)etahat(t e_1)
       =:c_*>0.                                       (MZD14)

All other incoming real phase coefficients are nonnegative by MZD11.
No Haar law and no new product birth at S_j are imposed. In particular
the positive low state here is a FIXED physical frequency e_1, so the
fixed Student receiver is not evaluated at a growing microfrequency.

## 7. Shifted-coset amplification at each actual focal endpoint

During burst j, the real projected process

    Y_t=M_j[X_t+(T_j-t)V_t]

has the nonkinetic row q_per and deterministic operational clock

    A_j(t)=M_j^sigma int_(S_j)^t(T_j-r)^sigma dr.

This identity follows either from its actual compensator or directly
from the bounded real-frequency characteristic equation. It does not
rely on interpreting a noninteger character as a function on a torus.
The coefficient q_per is periodic, but Y itself is kept in REAL space
for this step.

Its terminal clock is

    A_j(T_j)=M_j^sigma H_j^(1+sigma)/(1+sigma)>=T_(N_j).

On the invariant coset kappa_j+Z^d, the incoming signed coefficients
are nonnegative and their value at kappa_j is at least c_*. Positivity
of the exact semigroup, MZD9--10, and

    |kappa_j|^sigma A_j(T_j)=H_j^(1+sigma)/(1+sigma)<=1

give

    BOX:
    F_(T_j)(M_j n+e_1,0)>=c N_j^(-beta_+),
                  N_j/2<=|n|<=N_j.                    (MZD15)

The small nonzero target state survives for a uniform fraction of the
operational duration. This is why mass-zero cancellation at frequency
zero does not remove the lower bound.

## 8. Actual time windows and compact spatial localization

Each positive law mu^+,mu^- has the same uniform p-moment estimate
as in RPF/SBO, from the full original-even upper stable bound and its
fixed initial p moments. Consequently their signed difference obeys

    |F_t(k+u,0)-F_t(k,0)|<=C|u|^p,
    |F_t(k,0)-F_(T_j)(k,0)|<=C|k|^p(T_j-t)^p.         (MZD16)

The estimates follow by summing the two probability-law estimates;
no moment is assigned to a signed law without taking total variation.

Set delta_j=c_1 M_j^(-1)N_j^(-1-beta_+/p) with fixed c_1 small.
For large j this lies below H_j/2. Since |M_j n+e_1|<=2M_j N_j,
MZD15 retains half its lower bound on [T_j-delta_j,T_j].

Fix r>0. Choose a nonzero nonnegative psi_0 in C_c^infinity(B_(r/2)),
and put chi=psi_0*psi_0_tilde. It is nonnegative, supported in B_r,
and chihat=|psihat_0|^2 is nonnegative everywhere and strictly positive
near zero. Fourier inversion against the finite SIGNED measure gives

    (chi Sigma_t)hat(k)
       =(2pi)^(-d)int chihat(u)F_t(k-u,0)du.             (MZD17)

Every integrand is nonnegative by MZD11. MZD16 on the physical
frequency ball |u|<=c_2 N_j^(-beta_+/p) therefore gives

    (chi Sigma_t)hat(M_j n+e_1)
          >=c_r N_j^[-beta_+(1+d/p)]                   (MZD18)

on the stated common time window and annulus. The signed nature of
Sigma does not change this Fourier convolution identity or its sign.

If dt Sigma_t has a local L2 signed density on J times B_r, then for
almost every time its chi-cutoff density has fixed compact support.
Periodize it modulo 2pi and apply Cauchy--Schwarz to the finitely many
overlapping translates, then Parseval. The resulting upper bound is

    sum_(k in Z^d)|(chi Sigma_t)hat(k)|^2
                    <=C_r||density(Sigma_t)||_(L2(B_r))^2.

The M_j n+e_1 are distinct INTEGER vectors. There are cN_j^d selected
points. Squaring MZD18 and integrating over delta_j yields

    int_(T_j-delta_j)^(T_j) int_(B_r)|density(Sigma_t)|^2
       >=c_r M_j^(-1)
              N_j^[d-1-2beta_+-(2d+1)beta_+/p]
       =c_r M_j^(-1)N_j^(43/64).                       (MZD19)

Here d=2, p=1/8 and beta_+=1/128 are fixed. Since
M_j<=C 2^(5j)(1+j)^8 while N_j>=exp(j^2), the right side diverges.
Every sufficiently late window lies in J, contradicting finite local
L2 norm. This proves MZD1 for one row and the two fixed source laws.

## 9. Scope and exact difference from positive-column obstructions

The initial signed density is genuinely mass zero and the two initial
laws are smooth positive probabilities after a common base. Every
physical receiving tail remains. The coefficient row is fixed and is
used for both laws; it is baseline after the interior accumulation time.

Thus a proposed universal spatial L2 estimate for DIFFERENCES cannot
be justified solely by cancellation of the total mass or the common
zero-frequency cusp. The offset coset transfers a fixed NONZERO
incoming physical mode to arbitrarily many high output frequencies.
No Diophantine infinite-convolution source construction is needed.

This does not contradict the common-focus TV estimate FDC, and does
not rule out other useful mass-zero norms, total-variation continuity,
or common-measure overlap. There is no native near-bit/future-harmonic
package and no bounded classical target solution in this construction.
The unrestricted Holder target remains unresolved.

## 10. Frozen dependencies and requested independent checks

- RPF26 v1, `fourier_rounded_mellin_modes_and_smooth_product_column_obstruction.md`,
  `dcc6037fe0d6a71ba4f88943ce7ebf8d87286e87`, root audit
  `54f58a03b546fed152e222804ae126569c18d1b0`: rounded Mellin barriers,
  positive killed frequency chain, and the paid hitting-time tail.
- LPF26 v1, `root_local_positive_fourier_product_column_obstruction.md`,
  `89f1761beb8b6e91c92177338718cc3c76fe5108`, independent audit
  `6de77f18b4fe7849311ce9079b08784f4b6244fd`: fixed small powers and
  the full-real positive-Fourier localization/exponent calculation.
- SBO26 v1, `root_single_row_smooth_product_local_l2_obstruction.md`,
  `45db9856cc1277a358495c30d721c5fd5d5fc668`, independent audit
  `cb0cc4dd6ffb0b4b74b788a03f2ca6c488c0f520`: one Borel burst row,
  actual full-tail moments and the interior local-L2 divergence scheme.
- FMP v1, `f61c863c3375a4b1fafcf8c65dceda872340ddc6`, matching audit
  `0b02deaf61f031ad5797c7af79dff6864a9435e5`: actual general timewise
  law, uniqueness and bounded-characteristic Neumann identification.

New checks requested: uniform shifted-coset barriers; stopping versus
actual survival at the nonzero low state; positivity for a signed
initial law; the fixed physical low-mode entrance bound; real projected
law rather than a noninteger torus character; and signed local Parseval.
