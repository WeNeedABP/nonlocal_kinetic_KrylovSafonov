# A small-power two-point estimate, and the mark-index telescope obstruction

Date: 2026-11-02. Author: /root/signed_current.
Status: proved algebraic and finite-band identities; a scoped obstruction to
one proposed transfer of HPR. This does not prove or disprove the exact target.

The local Hao--Zhang reconstruction in
`../2026-10-30-second-window/age_hao_zhang_primary_rectangle_reconstruction.md`
has a useful factor gamma-1 in its physical power estimate. This note checks
whether a genuinely nonlocal version of that factor survives arbitrary
increment-even rows. It does. The finite-dimensional coefficient potential
used to close the local rectangle does not follow from that fact alone.

## NPC1. An exact two-point inequality

Let 1<p<=2, x,y>0, and k<=a,b. Then

    -(y^(p-1)-x^(p-1))(b y-a x)
       <= (p-1)/(4k) min(x,y)^p (a-b)^2.          (NPC1)

There is no dependence on an upper bound for a or b in this inequality.
For y>=x put r=y/x and d=a-b. The left side is

    x^p (r^(p-1)-1)[d-b(r-1)].

If the square bracket is nonpositive the assertion is immediate. If it
is positive, concavity of r^(p-1) gives r^(p-1)-1<=(p-1)(r-1), and

    (r-1)[d-b(r-1)]<=d^2/(4b)<=d^2/(4k).

Interchanging (x,a) and (y,b) proves the other case. The same argument
with k/2 removed from both a and b retains a coercive term:

 -(y^(p-1)-x^(p-1))(b y-a x)
   <= -(k/2)(y^(p-1)-x^(p-1))(y-x)
       +(p-1)/(2k) min(x,y)^p(a-b)^2.             (NPC2)

Thus large neighboring density ratios do not cost a missing factor p-1.
Positive growth can occur only when coefficient variation overcomes the
elliptic part of the density increment.

## NPC2. Application to an observed nonlocal row

Work first with a finite symmetric mark measure nu, with all integrals
justified, and an odd linear displacement w -> Lw. At a fixed physical
time let mu be a finite positive measure, let a_w=a_-w be an increment-
even measurable coefficient with lambda<=a_w<=Lambda, and observe all
measures with the SAME positive convolution kernel kappa:

    f=mu*kappa, q_w=(a_w mu)*kappa, B_w=q_w/f.

Conditional averaging gives lambda<=B_w<=Lambda. Suppose a backward
observation derivative has subtracted the constant row theta, where
0<=theta<lambda, so that the observed physical equation is

    partial_s f=int [((B_w-theta)f)(z+Lw)
                            -((B_w-theta)f)(z)] nu(dw).

The statement also applies with theta=0. Evenness in w, translation of
z, and symmetrization give the exact identity

 partial_s int f^p
   =-(p/2) int int [f(z+Lw)^(p-1)-f(z)^(p-1)]
       [((B_w-theta)f)(z+Lw)-((B_w-theta)f)(z)] dz nu(dw).

With k=lambda-theta, NPC1 consequently gives

 partial_s int f^p
   <=p(p-1)/(8k) int int min(f(z),f(z+Lw))^p
                         |B_w(z+Lw)-B_w(z)|^2 dz nu(dw). (NPC3)

No regularity of a_w in z or w was used. For an infinite Levy measure
NPC3 is initially a finite-band identity. A passage to the infinite
measure needs the usual convergence of the equation and of its displayed
nonnegative energies; this note does not silently assume those passages.
In kinetic free coordinates one simply uses L=L_s.

## NPC3. The coefficient potential has a genuine two-point payment

For 1<p<2 define Phi_p(f,q)=q^2 f^(p-2), and

    V_w(f,q_w)=int Phi_p(f,q_w),
    T_w u(z)=[u(z)+u(z+Lw)]/2.

Then

 int min(f(z),f(z+Lw))^p |B_w(z+Lw)-B_w(z)|^2 dz
   <= [27p/(2-p)] [V_w(f,q_w)-V_w(T_w f,T_w q_w)]. (NPC4)

Here is a quantitative proof, including the dependence on p. Along the
straight segment between (x,xa) and (y,yb), write f_t=(1-t)x+ty,
q_t=(1-t)xa+tyb, and B_t=q_t/f_t. Direct differentiation, followed by
completion of the square, yields

    d_t^2 Phi_p(f_t,q_t)
       >=[2(2-p)/p] f_t^p |d_t B_t|^2,
    d_t B_t=xy(b-a)/f_t^2.

The midpoint Jensen gap equals the integral of this second derivative
against G(t)=min(t,1-t)/2. If y=rx with r>=1, restrict the integral to
0<=t<=1/(2r). On that interval f_t<=3x/2, p-4>=-3, and

 x^2 y^2 int G(t) f_t^(p-4) dt
    >=x^p r^2 (2/3)^3 int_0^(1/(2r)) t/2 dt
    =x^p/54.

The Jensen gap is therefore at least
(2-p)min(x,y)^p(a-b)^2/(27p). Interchange the two endpoints if needed,
then integrate in z. This also proves the nonnegativity of the right
side. Combining NPC3 and NPC4 gives the finite-band estimate

 partial_s int f^p
   <=[27p^2(p-1)/(8k(2-p))]
       int [V_w(f,q_w)-V_w(T_w f,T_w q_w)] nu(dw). (NPC5)

The factor p-1 is thus available before any Taylor approximation.
The unresolved issue is the integrated auxiliary potential, not the
elementary nonlocal coercivity calculation.

## NPC4. Why changing the coefficient index breaks the elementary telescope

The local HPR potential sums only d^2 fixed coefficient entries. In NPC5
there is a separate coefficient B_w for every mark, and nu has infinite
mass near zero in the target class. The individual differences can be
finite while the putative sum int V_w nu is infinite. A scale-dependent
normalization makes each potential finite, but changes the coefficient
index with scale. Monotonicity of each separate potential does not
justify telescoping those different functions.

Here is an explicit static diagnostic. Use the unit torus, let mu be
uniform measure, and let

    a_j(v)=a_bar+delta sin(2 pi 2^j v), j=1,2,...,

where 0<delta<a_bar. Let the observation be the periodized centered
Gaussian of variance r^2. Then f_r=1, and direct Fourier convolution
gives

    V_j(r)=a_bar^2+(delta^2/2) exp[-(2 pi 2^j r)^2].

For r_j=(2 pi 2^j)^(-1),

    V_j(r_j)-V_j(2r_j)
       =(delta^2/2)(exp(-1)-exp(-4))>0.           (NPC6)

Hence the sum of the first n displayed differences grows linearly in n,
although int f_r^p=1 and every V_j(r) is bounded by (a_bar+delta)^2.
Likewise, taking Lw_j=2^(-j-1) makes T_(w_j) kill the sinusoid, and its
NPC4 potential drop at r_j is the fixed number delta^2 exp(-1)/2.
One may assign a_j to disjoint symmetric small-mark bands; these are
bounded, increment-even rows. Narrowing the bands preserves a positive
fraction of the last drop by the explicit sine shift formula.

This diagnostic is NOT a counterexample to the kinetic target or to a
physical power estimate: its density is static and the initial power
derivative at f=1 is zero. It refutes only an attempted deduction that
a sum of scale-matched, differently indexed potential drops is bounded
by one fine power value solely from individual monotonicity and bounded
coefficients. A valid nonlocal rectangle needs an additional relation
between the mark-indexed potentials, or a different mechanism.

## NPC5. Continuation obligation

A useful next test is a common-noise information inequality that bounds
the diagonal mark energy in NPC3 by a finite potential whose identity is
unchanged across lag scales. Such a statement must be checked on NPC6.
Replacing every potential drop by its magnitude produces a multiple of
(p-1)F/lag and loses the HPR telescope. The existence of the p-1 factor
alone is not a strict absorption argument.
