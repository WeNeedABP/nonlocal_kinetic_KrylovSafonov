# Integrated native time scores and a positive coarsening inequality

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **IPC27**, version 1.
Status: complete auxiliary same-prior estimate; independent audit requested.

This strengthens NPD27 in two ways. Integrating on the actual copied
output removes its pointwise conditional-moment loss. Convolving the
whole primitive kernel with the Student kernel before taking absolute
values saves a further scale factor. Two fixed velocity centers then
replace the low-pass face by one genuine coarsened Brier risk. All
coarsening costs remain explicit; the PFF logarithmic budget is still
compatible with the resulting inequality.

## 1. Same ordinary cohort and notation

Use one normalized conservative full-D natural cohort after all original
births, on a fixed physical interval J. Keep S=2I-1, the actual full row
Q=q g(v+w)/g(v), all canonical drift and receiving tails, and the original
birth weights. Let x=e.X and v_e=e.V for a fixed unit original direction.
No projected natural process or new source is used. Assume

    sup_(t in J) E<V_t>^p <= M_p,       p>1,
    theta=1-1/p.                                         (IPC1)

The ordinary NML/RGL product-born cohorts provide this moment in their
strict range p<D+2sigma. No condition beta+p<D+2sigma is needed for the
estimates below, and no inverse original-color mass enters them.

At fixed epsilon>0 use the scalar Student kernel

    k_epsilon(z)=c_beta epsilon^(beta-1)
                       (epsilon^2+z^2)^(-beta/2),
    beta>1,       nu=beta-1.

Write rho(t,y)=E k_epsilon(y-x),
r(t,y)=E[S|x+epsilon Z=y], and

    H_epsilon(t,x)=int k_epsilon(y-x) r(t,y)dy,
    B_epsilon(t)=E Var(I|x+epsilon Z).

Thus |H_epsilon|<=1 and

    E[1-S H_epsilon(t,x_t)]=4B_epsilon(t).                (IPC2)

## 2. Integrated native posterior derivative

The actual copied moment equations and the Student relative score give
the exact NPD identity

    r_t(y)=-E[(S-r(y))v_e partial_y log k_epsilon(y-x)|Y=y].

Consequently

    int rho(y)|r_t(y)|dy
       <= C epsilon^(-1) E[|S-r(Y)| |v_e|]
       <= C epsilon^(-1) M_p^(1/p) B_epsilon^theta.       (IPC3)

The last step uses Holder, |S-r|<=2, and the exact identity
E|S-r(Y)|=E(1-r(Y)^2)=4B_epsilon. It is a global actual-law moment
estimate, not a bound on E[|V||Y=y] or on either posterior color.

For example, Fubini immediately gives

    E|partial_t H_epsilon(t,x_t)|
       <= C epsilon^(-1) M_p^(1/p) B_epsilon^theta.       (IPC4)

At fixed width these identities may first be proved at the native smooth
stage. They also have a direct actual-law justification. Bounded kernel
derivatives and the first velocity moment give the copied equations
locally. Positive rho makes their quotient locally absolutely continuous
in time. Uniform tightness of X on a compact physical interval supplies
a compact spatial core of fixed positive mass, so k_epsilon(y-x)/rho(t,y)
is bounded locally in x, uniformly in y and t. Combining that ratio
with IPC3 justifies differentiating the outer convolution locally.
This admissibility argument uses no structural high spatial moment.
The constants in IPC3--4 themselves use only IPC1 and the kernel.

## 3. A positive coarse kernel and a sharper exact kernel comparison

Fix a nonnegative even p0 in C_c^infinity((-1,1)) with integral one.
Set

    p_delta(u)=delta^(-1)p0(u/delta),
    K0(u)=sign(u)/2-int_0^u p0(w)dw,
    K_delta(u)=K0(u/delta).

K_delta is odd, supported on [-delta,delta], bounded independently of
delta, and has integral zero. Its distributional derivative is
delta_0-p_delta. Define

    G_(epsilon,delta)=K_delta*H_epsilon,
    L_(epsilon,delta)=K_delta*k_epsilon.

Then

    G_x=H_epsilon-p_delta*H_epsilon,
    ||G||_infinity<=C delta.                            (IPC5)

Suppose delta>=epsilon and put L=delta/epsilon>=1. The key pointwise
kernel estimates are

    |L_(epsilon,delta)(z)|
                     <=C epsilon L^beta k_epsilon(z),
    |partial_z L_(epsilon,delta)(z)|
                     <=C L^nu k_epsilon(z).             (IPC6)

For the first bound, if |z|<=2delta then
|K_delta*k_epsilon|<=||K_delta||_infinity<=C, whereas
k_epsilon(z)>=c epsilon^nu delta^(-beta). Their ratio is at most
C epsilon L^beta. If |z|>2delta, use int K_delta=0 to subtract
k_epsilon(z). On |u|<=delta the relative derivative is at most C/|z|,
so the ratio is bounded by C delta^2/|z|<=C delta. Since beta>1,
delta<=epsilon L^beta.

For the second bound, L'=k_epsilon-p_delta*k_epsilon. In |z|<=2delta,
the convolution is at most ||p_delta||_infinity<=C/delta. Dividing
by the same Student lower bound costs L^(beta-1)=L^nu. Outside that
region the shifted Student kernels are comparable, so the ratio is
bounded by a constant. This proves IPC6 globally.

For reference, when 0<delta<=epsilon, the zero mean of K_delta and
the evenness of p0 instead give the sharper small-coarsening bounds

    |L_(epsilon,delta)|<=C(delta^2/epsilon)k_epsilon,
    |L'_(epsilon,delta)|<=C(delta/epsilon)^2 k_epsilon.  (IPC7)

The second estimate follows from a second-order Taylor expansion of
the positive even convolution. Both estimates retain full receiving
tails. We use the delta>=epsilon regime below.

## 4. The whole primitive is paid in expectation

Convolve before taking absolute values:
G_t=L_(epsilon,delta)*r_t. IPC3 and IPC6 give

    E|G_t(t,x_t)|
       <=C epsilon L^beta int rho(y)|r_t(y)|dy
       <=C L^beta M_p^(1/p) B_epsilon(t)^theta.          (IPC8)

This improves the direct absolute-kernel translation estimate
C L^(beta+1)M_p^(1/p)B_epsilon^theta by one factor L. The cancellation
used is exactly int K_delta=0, in a kernel already convolved with the
Student observation. No unsigned physical collision term is dropped.

Also int L'=0. For either s in {-1,1}, subtracting s from r in G_x
and using IPC6 gives

    |G_x(t,x)|<=C L^nu[1-sH_epsilon(t,x)].

At the actual bit,

    E|G_x(t,x_t)|<=C L^nu B_epsilon(t).                  (IPC9)

Thus the material primitive is controlled in the SAME ordinary law,
with no high-pass Fourier projection and no conditional-moment loss.

## 5. Two fixed centers control one actual coarsened Brier risk

For c in {+1,-1}, use the full-natural bounded tests

    f_c(v)=(v_e-c)/(1+(v_e-c)^2),
    h_c(v)=(v_e-c)f_c(v).

The PFM full-row calculation gives |L_q^g f_c|<=C_f. It is the only
PFM input needed here; positive-age unconditional spread is NOT needed.
Pointwise, 0<=h_c<=1 and

    h_+(v)+h_-(v)>=1/2.                                (IPC10)

Indeed at least one of |v_e-1| and |v_e+1| is at least one.

Let zeta>=0 belong to C_c^1(J), normalized by int zeta=1. Testing the
actual colored equation with zeta G f_c yields

    int zeta E[S(H_epsilon-p_delta*H_epsilon)h_c]
      =-int zeta' E[S G f_c]
       -int zeta E[S(G_t+cG_x)f_c]
       -int zeta E[S G L_q^g f_c].                      (IPC11)

The center is constant, so no c' term occurs. The full canonical
collision remains in the last term. As in DPC, localization is paid
using v_e f_c=h_c+c f_c, which is bounded.

Sum IPC11 for the two centers BEFORE optimizing or bounding the coarse
face. Define the same bounded coarse candidate

    H^coarse=p_delta*H_epsilon.

Since 1-SH^coarse is nonnegative, IPC10 gives

    (1/2) E[1-SH^coarse]
       <=sum_(c=+1,-1) E[S(H_epsilon-H^coarse)h_c]
                                      +8B_epsilon.     (IPC12)

It would be incorrect to replace the two coarse terms by separately
optimized h_c-weighted risks and then infer their sum dominates the
ordinary risk. Here the SAME candidate is retained until after summing.

Let G0 be an independent random variable of density p0, also independent
of the Student Z and of the physical cohort. The genuinely coarsened
observation is

    Y_(epsilon,delta)=x+epsilon Z+delta G0,
    B_(epsilon,delta)=E Var(I|Y_(epsilon,delta)).

Exactly,

    H^coarse(x)=E[r_epsilon(x+epsilon Z+delta G0)],
    B_(epsilon,delta)
       <=(1/4)E[(S-r_epsilon(Y_(epsilon,delta)))^2]
       <=(1/2)E[1-SH^coarse(x)].                       (IPC13)

This is a candidate estimate under the actual coarsened observation;
r_epsilon is not asserted to remain its optimal posterior.

Writing b_epsilon=int zeta B_epsilon and
b_(epsilon,delta)=int zeta B_(epsilon,delta), IPC5 and IPC8--13 give

    BOX:
    b_(epsilon,delta)
      <=C {delta [||zeta'||_1+C_f]
              +L^beta M_p^(1/p)b_epsilon^theta
              +L^nu b_epsilon},       L=delta/epsilon>=1. (IPC14)

Jensen on the normalized time weight pays int zeta B_epsilon^theta.
All priors, original colors, and physical times are unchanged. This is
an ordinary cohort estimate; an immigrating or killed cohort has extra
source or exit faces and cannot use IPC11 unchanged.

## 6. What scale enlargement follows, and what does not

If b_epsilon>0, set

    L=b_epsilon^(-theta/(2beta)),
    delta=epsilon L,

provided delta<=1. Then IPC14 implies

    b_(epsilon,delta)
       <=C {epsilon b_epsilon^(-theta/(2beta))
                         +M_p^(1/p)b_epsilon^(theta/2)}. (IPC15)

The spatial factor L^nu b_epsilon is absorbed because
1-nu theta/(2beta)>theta/2. Thus a small fine risk controls a
genuinely coarser observation, with delta/epsilon tending to infinity.
The coarsened noise is the displayed Student-plus-compact noise; it
must not be relabeled as a Student kernel of width delta.

For two positive colors with uniformly tight spatial laws, the elementary
compact-core lower bound gives b_epsilon>=c epsilon^nu. Indeed both
copied color densities dominate fixed positive multiples of
epsilon^nu<y>^(-beta), and their pointwise harmonic mean is increasing
in either density. Consequently the scale chosen in IPC15 still tends
to zero:

    delta<=C epsilon^(1-nu theta/(2beta)) ->0.           (IPC16)

This is an enlargement, not a jump to a fixed coarse observation.

The exact comparison with a Student width delta also has a cost. Since
|delta G0|<=delta and delta>=epsilon,

    k_epsilon*p_delta >= c L^(-nu) k_delta.

Passing this domination through the nonnegative Brier-loss infimum gives
B_(epsilon,delta)>=c L^(-nu)B_delta. This can convert IPC14 to an
inequality for B_delta only by retaining that extra L^nu loss.

There is no contradiction with PFF's finite integral over logarithmic
width. Even the HYPOTHETIC stronger recurrence

    b(epsilon L)<=C L^beta b(epsilon)^theta+C epsilon L

would be compatible, for every L>=1 with epsilon L<=1, with the scalar
profile b(epsilon)=A epsilon^nu, 0<A<=1. Indeed nu<beta, theta<=1, and
b<=1 make its left side at most L^beta b(epsilon)^theta. Such a profile
has finite int b(exp(-z))dz. The actual IPC14 and its paid Student
comparison are weaker, not stronger, than that hypothetical recurrence.

The remaining obligation is therefore a genuinely stronger same-field
transport/coarsening control, or another argument using native chronology.
Neither the integrated moment improvement nor the saved factor L makes
the general Borel code or exact Holder target resolved.

Inputs: NPD27 v1, bc0f8c53b73aa4bf24ce5bed02b9bdc8ee67abbe; BFM27 v1,
39a1ff4cade45301f1fdc73e7da96d0ac794f923; DPC27 v1,
af378f9bd27c6896fff430b0b6e63b94767a63d9; PFM27 v1,
9fcdd85a97f805e670c945fbc02c61395c7ac308; NML v2,
4e3c82f3e99140dcb5623cce6f500514d923e758; RGL27 v2,
b3b40494fff2b22ac458bd0d1bffb3608d5ab0ff. IPC3, the convolved-kernel
comparison, the two-center same-candidate sum, and the explicit scalar
compatibility test are reconstructed here.
