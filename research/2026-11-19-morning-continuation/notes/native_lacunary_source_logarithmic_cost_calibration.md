# LSC32: logarithmic selector cost survives zero birth and uniform source curvature

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Status: method calibration with complete construction; independent audit requested.

The logarithmic metric dependence in GDC32 cannot be removed using only the generic nonnegative UGL source hypotheses, zero entrance height, and uniform full original curvature. A smooth one-field family has all of those properties, while its selector's critical square-Dini norm is at least a constant times log A_Q at EVERY sending state. This is not the native complementary classical pair and is not a counterexample to the exact target.

## 1. A uniformly Hölder lacunary family

Work in one velocity dimension. Fix

    0<sigma<kappa<1,       epsilon in (0,1],

and fix the ellipticity constants throughout the construction. For N>=1 let

    r_n=2^(-n),
    V_N(v)=sum_(n=1)^N r_n^kappa cos(v/r_n),
    U_N(v)=V_N(v)-min_R V_N.                           (LSC1)

The minimum exists by periodicity. Uniformly in N,

    0<=U_N<=C_kappa,
    |U_N(v+h)-U_N(v)|<=C_kappa |h|^kappa.              (LSC2)

For the second estimate, sum r_n^kappa min(2,|h|/r_n), splitting at r_n comparable to |h|. The low-frequency portion is at most C|h|^kappa because kappa<1; the high-frequency geometric tail has the same bound. For |h|>=1 use the uniform oscillation bound. Subtracting the minimum changes neither increments nor derivatives.

In particular the FULL stable paired curvature is uniformly bounded:

    int_R |delta_w^2 U_N(v)| |w|^(-1-sigma)dw
        <=C_(sigma,kappa),                            (LSC3)

since kappa>sigma handles the inner integral and boundedness handles the tail. The Hessian bound, in contrast, can grow with N:

    ||U_N''||_infinity<=sum_(n=1)^N 2^((2-kappa)n).

## 2. Exact realization as a nonnegative smooth original field's envelope

Set

    b_N=1+sum_(n=1)^N 2^((2-kappa)n),
    h_N(c)=sup_y [U_N(y)-b_N(y-c)^2].                 (LSC4)

Then h_N is nonnegative, bounded by C_kappa, and has the SAME uniform kappa-Hölder bound as U_N. Nonnegativity follows by taking y=c. Boundedness follows from the nonpositive quadratic term. For the Hölder bound, translate the maximizing variable and compare U_N(y+h) with U_N(y); take the supremum and reverse the two centers.

It is also smooth. For each c the maximized function has second derivative U_N''(y)-2b_N<=-b_N<0. Its unique maximizer is the solution of

    c=y-U_N'(y)/(2b_N).

The right-hand map has derivative at least 1/2, tends to the corresponding infinity with y, and is a smooth global diffeomorphism. Thus the maximizer and h_N are smooth.

The reverse infimum identity is EXACT:

    U_N(v)=inf_c [h_N(c)+b_N(v-c)^2].                 (LSC5)

The definition of h_N makes the right side at least U_N(v). For the opposite inequality choose c_v=v-U_N'(v)/(2b_N). Strict concavity in (LSC4) then makes v its maximizer, so h_N(c_v)=U_N(v)-b_N(v-c_v)^2, giving equality.

At a minimum v_N of U_N, U_N'(v_N)=0 and (LSC4)--(LSC5) give

    h_N(v_N)=U_N(v_N)=0.                              (LSC6)

This is a genuine zero entrance value, with no positive additive floor.

Regard h_N as independent of time and position. For the full compatible kinetic metric

    Q_t(x,c;y,v)=|x-y-(t-T_*)(c-v)|^2/(2delta)+b_N|c-v|^2,

the infimum over y makes the first term zero. Hence its full phase envelope is precisely U_N(c), for any fixed delta>0 and focus T_*.

By the uniform Hölder and boundedness estimates for h_N,

    sup_c int |delta_w^2 h_N(c)| |w|^(-1-sigma)dw<=C.  (LSC7)

Choose any fixed constant original row k in [lambda,Lambda]. Then T h_N=0 and |L_k h_N|<=C, so the UGL source inequality holds globally with one fixed upper source A=C, independently of N. It even has a uniform POINTWISE bound on the full original curvature, stronger than the expected reserve alone. All input fields are bounded and smooth; every original receiver is retained.

## 3. Uniform lower bound for the critical second-difference square function

Let a_N(v,w)=delta_w^2 U_N(v). We prove

    int_(|w|<1) |a_N(v,w)|^2 |w|^(-1-2kappa)dw
                           >=c_kappa N-C_kappa       (LSC8)

for every v, with constants independent of N.

Choose a real even Schwartz function phi whose Fourier transform is supported where 3/4<|xi|<5/4, with value one at xi=1 and xi=-1. In particular int phi=0. Put phi_n(w)=r_n^(-1)phi(w/r_n). The separated frequencies in (LSC1) give

    int phi_n(w) a_N(v,w)dw
                  =2r_n^kappa cos(v/r_n).            (LSC9)

This follows directly by applying the Fourier multiplier to the finite trigonometric sum; the constant subtraction vanishes. Weighted Cauchy--Schwarz yields

    cos^2(v/r_n)
       <=C_phi int r_n^(-1-2kappa)|phi(w/r_n)|
                                      |a_N(v,w)|^2 dw.

The dyadic kernel sum obeys

    sum_(n=1)^N r_n^(-1-2kappa)|phi(w/r_n)|
                  <=C_(phi,kappa)|w|^(-1-2kappa).     (LSC10)

For r_n>=|w| use boundedness of phi and a geometric series. For r_n<|w| use Schwartz decay of order greater than 1+2kappa and another geometric series. Both constants are uniform in N and in w!=0. Summing therefore gives

    sum_(n=1)^N cos^2(2^n v)
       <=C int_R |a_N(v,w)|^2 |w|^(-1-2kappa)dw.      (LSC11)

There is an elementary uniform lower bound on the left. If x=cos^2 theta, then

    cos^2 theta+cos^2(2theta)=x+(2x-1)^2
                          =4x^2-3x+1>=7/16.

Use disjoint consecutive pairs to obtain sum cos^2(2^n v)>= (7/16)floor(N/2). Finally the |w|>=1 part of the integral in (LSC11) is bounded independently of v,N by (LSC2). Subtracting it proves (LSC8).

No averaging over the sending velocity, no stationary density, and no choice of a favorable original law enters this estimate.

## 4. The actual selector has logarithmically large cost everywhere

Use the FSR selector for this exact envelope:

    q_N(v,w)=m-(Lambda/2) a_N(v,w)
                   /sqrt(a_N(v,w)^2+epsilon^2 min(|w|^kappa,1)^2),
    m=(Lambda+lambda)/2.                              (LSC12)

It is increment-even and lies in [lambda/2,Lambda+lambda/2]. For |w|<1, the uniform Hölder estimate gives |a_N(v,w)|<=C_kappa|w|^kappa. Hence

    |q_N(v,w)-m|^2
       >=c_(Lambda,kappa,epsilon)
                         |a_N(v,w)|^2/|w|^(2kappa).

Combining with (LSC8) gives the critical square-Dini lower bound

    int_(|w|<1)|q_N(v,w)-m|^2 |w|^(-1)dw
                              >=c N-C               (LSC13)

at EVERY sending velocity. The full weighted EAD norm only adds a nonnegative outer term.

At each fixed N, h_N and U_N are globally smooth and bounded. A full conservative q_N law exists by the bounded continuous-generator construction used in UGL. One can also use a constant stable law and finite-action localization: near zero, q_N-m=O_N(|w|^(2-kappa)), so its unweighted small-mark square action is finite for that fixed N; all outer rates are finite. There is no uniform-in-N assertion in this alternative construction.

Start the actual source law at (x_0,v_N), with x_0 fixed and v_N chosen in a fixed period. The same source constant A and regularizer source C_epsilon,kappa yield

    E U_N(V_t)
      +(lambda/8)E int_0^t(A_hN(contact)+A_UN(V_s))ds
       <=C t,                                        (LSC14)

and the original complete gap sum has the same uniform O(t) payment. There is no source exit because the original source inequality holds globally. Upper stable moments justify exhausting growing center domains and keeping the full actual law.

But (LSC13), which is independent of the law and its current state, implies

    E int_0^T int |q_N(V_t,w)-m|^2
                    min(1,|w|^sigma)nu(dw)dt
       >=T(c N-C).                                   (LSC15)

The opposite upper bound is O(T(1+N)) by GDC32, since U_N is uniformly bounded and

    log b_N=(2-kappa)N log 2+O_kappa(1).

With fixed delta and bounded time strip, A_Q=b_N+S^2/(2delta) has the same logarithm. Thus GDC's logarithmic dependence is sharp in this generic source class, even with zero birth height and uniformly bounded original full curvature.

## 5. Exact excluded inference and surviving native question

This construction excludes a uniform estimate of the original selector's critical square-Dini cost based only on the following data: fixed ellipticity and order, fixed regularizer parameters, nonnegative smooth original fields, zero entrance height, bounded source, bounded full original curvature, and the resulting UGL gap reserve. Letting the quadratic metric sharpen can still cost log A_Q.

The construction has one field. It does not furnish the actual complementary pair (W+B)/alpha and (1-W+B)/alpha from an ancient sharp classical profile, their original homogeneous equation, the unit sharp contact with two prescribed colors, or an immutable near-bit history. It therefore does not refute a source-sensitive improvement that uses those additional native facts. It also does not refute entropy control relative to a more suitable coefficient reference, a signed two-color current, or the exact Hölder target.

The next source-specific test must use information beyond the generic UGL source/curvature ledger. A prospective uniform-metric entropy argument should identify precisely which complementary-field or true original material identity excludes (LSC1)--(LSC15).
