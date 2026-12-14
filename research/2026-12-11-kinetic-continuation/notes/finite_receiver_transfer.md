# A gap-relative bound for full finite stable receiving currents

11 December 2026, entropy worker. Claim **FRT39**. Written auxiliary lemma.
This gives a finite coefficient at the Gaussian observation scale. It
does not provide the vanishing coefficient at the natural scale needed
for the stopped-history argument.

## Statement and objects

Use WCM38 (907571e07a7901c9c772233e6f7481659d82c686), GEM38
(89dda5e0947580561628fca950defa862ca0d020), and NCB38
(5b490cc8c894ce5d35d7b989d4a28ae83e041cd2), in
research/2026-11-24-two-slot-reserve/notes. The backprojections and
insertion functions in this note always use the same frozen output of
the actual optimum. In the notation below U is the total tagged mass
(called M in GEM), and R uses the normalized source b, as in GEM.

Let nu_i be two finite nonnegative measures of positive mass on R^n,
U=sum nu_i(1), K the centered Gaussian density of covariance Gamma>0,
P=K*sum nu_i, 0<p<=1/4, m=2/p, k>=1, t0=k/(k+1), c=1/t0.
Use the WCM one-hot optimizer s_i=t0 b_i. Thus

    0<b_i<=1, R_i=K*(b_i^m nu_i)/P, B_i=K*(R_i^(p-1))>=1,
    a_i=b_i^m B_i=b_i+k b_i(1-b_i),
    W=sum_i R_i^p-1,   D_i=R_i^(p-1)-1>=0.

Here a_i is GEM's analytic source tilt, never a physical carrier weight.
Let h_i=Phi_i-1 be the canonical nonnegative insertion gap on every
phase, as in NCB, and Z=sum int h_i dnu_i. In particular 0<Z<=U and
0<=h_i<=6k. WCM's joint objective has positive other-slot Gaussian
power whenever both colors have positive mass, giving strict positivity
of the gap. A single globally present color has identically zero
insertion gap for that color.

Write L:R^d -> R^n for the physical mark map, kappa=||Gamma^(-1/2)L||,
0<sigma<2, dm=|w|^(-d-sigma)dw and

    ell=log[e(k+2)U/Z].

For arbitrary measurable even rows 0<=q_i(z,w)<=Lambda the full
symmetrically paired current satisfies

    sum_i int dnu_i int q_i(z,w)[h_i(z+Lw)-h_i(z)] dm
       >= -C Lambda kappa^sigma Z ell^(sigma/2).                 (1)

Here and below C depends only on n,d,sigma. All statements hold on
every symmetric annulus, and the negative part after pairing is
integrable on the full domain. If the positive part diverges, (1)
is an extended one-sided inequality.

The algebraic carrier version takes nu_i=v_i^2 mu with v_i>=0 and
v_0 v_1=0. Use one physical row q and literal receiving amplitudes
v_i'=v_i(z+Lw), h_i'=h_i(z+Lw). For WCM's completed physical
mark after baseline and material subtraction, one has

    int dmu int q sum_i
      [v_i'^2 h_i' -2v_i v_i' h_i+v_i^2 h_i+k(v_i'-v_i)^2] dm
       >= -C Lambda kappa^sigma Z ell^(sigma/2).                 (2)

The cost in (2) is one declared k-fold native energy, and is additional
to the physical mark. No covariance copy or birth/death term is included
in (1) or (2). Whenever the established WCM selector is used these hold
on that same actual marginal. No new law is needed to apply this lemma.

## Proof of a one-sided Taylor estimate at the sending measure

Let dB denote sum_i nu_i(dz)K(y-z)dy with tag i retained, and put
xi=Gamma^(-1/2)(y-z), a standard Gaussian conditionally at each sender.
Let u=Gamma^(-1/2)Lw, r=|u| and X=u.xi-r^2/2. A Gaussian shift
multiplies the conditional law by exp X.

The following old-measure estimates will be useful:

    int |W| dB<=4Z,   int p b_i^m D_i dB<=(p+2/k) Z,             (3)
    int |W| exp(|xi|^2/4)dB<=2^(n/2)U,
    int p b_i^m D_i exp(p|xi|^2/4)dB<=2^(1+n/2) p U.           (4)

For the first inequality in (3), use GEM G3 and G4 with
H=(R_0+R_1)^p and |W|<=(1-H)+(sum R_i^p-H). For the second,
integrating out the Gaussian gives p(a_i-b_i^m), bounded by
p(k+m)(1-b_i). Use GEM G2, sum int (1-b_i)dnu_i=Z/k.
The ordinary exponential bound uses |W|<=1. For the tilted bound
let chi_i=b_i^m R_i^(p-1). The full integral of chi_i^(1/(1-p))
against dB is at most 2U, since b_i^(m/(1-p))<=b_i^m and
int K(y-z)b_i^m dnu_i=P(y)R_i(y) for each of the two tags i.
Indeed Holder with exponents 1/(1-p),1/p and b_i^m D_i<=chi_i
gives that bound.

For clarity a uniform elementary moment consequence of (3)-(4) is

    int (1+T^2) exp(T/sqrt(ell)) dlambda <= C_n Z ell,        (5)

for either (dlambda,T)=(|W|dB,|xi|) or
(p b_i^m D_i dB,sqrt(p)|xi|). On T<=4 sqrt(ell) use the mass
bound. On the complement use
(1+T^2)exp(T/sqrt(ell))<=C exp(T^2/8), followed by
exp(T^2/8)<=exp(-2ell) exp(T^2/4). The first inequality here holds
with an absolute constant since ell>=1. Now use (4).

Set epsilon=1/(m-1)=p/(2-p), and consider the scalar function

    J(l)=min_{t>=0} [p t0^(2-m) exp(l)t^m+k(1-t)^2].

The minimizer t satisfies t+t0^(2-m)exp(l)t^(m-1)/k=1.
Consequently J'>0, J'(log B_i)=p t0^2 a_i, and

    J''/J'=1+m t'/t >=1-m/(m-1)=-epsilon.

In fact -t'/t=(1-t)/[t+(m-1)(1-t)]. Integrating the monotonicity
of exp(epsilon l)J'(l) in either direction gives

    J(l+x)-J(l)>=J'(l)[1-exp(-epsilon x)]/epsilon.             (6)

The normalization of B is important. In the conditional Gaussian
at z,

    B_i'/B_i = 1/B_i + int K(y-z) D_i(y) exp(X)dy/B_i.

This is a probability mixture of 1 and exp(X) with masses 1/B_i
and K D_i/B_i. Convexity of t^(-epsilon) and (6) imply

    J(log B_i')-J(log B_i)
      >=p t0^2 int K(y-z)b_i^m D_i(y)
                              [1-exp(-epsilon X)]/epsilon dy.   (7)

The power and Gaussian tails on the right are legitimate by (4)
on the original integrated measure. There is no translation of the
source measure, and (7) retains the receiving minimization.

At every phase h_i=c(1-p)t0^2 K*(1+W)+cJ(log B_i)-1. Use (7)
for J and the exact Gaussian shift for W. For r<=1/sqrt(ell),

    |exp(X)-1-u.xi|<=C r^2(1+|xi|^2) exp(r|xi|),
    |[1-exp(-epsilon X)]/epsilon-u.xi|
              <=C r^2(1+p|xi|^2) exp(r sqrt(p)|xi|).

These follow by the second-order Taylor formula, using epsilon<=p.
The resulting linear coefficient is precisely
g_i=Gamma^(1/2)grad h_i, since J'(log B_i)/B_i=p t0^2 b_i^m
and integral K xi=0. Thus, with nonnegative errors e_i(z,u)
given by the absolute Taylor remainders,

    h_i(z+Lw)>=h_i(z)+g_i(z).u-e_i(z,u),
    sum_i int e_i(z,u)dnu_i(z)<=C_n r^2 Z ell.                (8)

This proves the needed small-mark transfer by (5) without any
estimate for a refitted output or a shifted prior. The full receiving
value, not just a fixed-decision Gaussian convolution, is on the left.

## Pairing and amplitude accounting

For (1), add the two orientations in (8). For (2) use monotonicity
in h_i' to replace it by G=max(0,h_i+g_i.u-e_i). Minimizing the
resulting expression over all real v_i' gives

    v_i^2[(G-h_i)-(G-h_i)^2/(G+k)].

Writing A=g_i.u gives G-h_i>=A-e_i. If G>=h_i then
(G-h_i)^2<=A^2. If G<h_i then
h_i-G<=min(h_i,|A|+e_i)<=|A|+min(h_i,e_i).
Thus in all cases (G-h_i)^2<=2A^2+2h_i e_i. Since h_i<=6k,
the whole expression is at least

    v_i^2[A-13 e_i-2 A^2/k].

GEM G17 and G19 give
sum int |g_i|^2/k dnu_i<=6 sum int |g_i|^2/h_i dnu_i
<=C_n Z ell, with zero convention at h_i=0. The amplitudes have now
been dealt with on the actual sending carrier without changing the
receiving marks. Add both orientations and use (8).

For all large marks the bound in (1) is immediate from h_i'>=0.
In (2) take G=0 in the scalar minimum to get at least -7v_i^2 h_i.
The integrated negative part after pairing is therefore bounded by

    C_n Lambda Z min(1,ell kappa^2 |w|^2).

Integration in polar coordinates proves (1) and (2). The case
kappa=0 follows directly from h_i'=h_i.

## Scope and next question

For a natural observer Gamma=p Sigma this bound alone loses the
factor p^(-sigma/2) compared with ||Sigma^(-1/2)L||^sigma. Even
removal of that factor would not furnish SKM38's small relative
coefficient or a comparison with its one covariance copy. SCI38 and
WSC38 preclude broad small-coefficient claims from one-time feasibility.
A next test is whether the negative part of W and the response in (7)
cancel on histories, permitting the scale loss to be removed there.
