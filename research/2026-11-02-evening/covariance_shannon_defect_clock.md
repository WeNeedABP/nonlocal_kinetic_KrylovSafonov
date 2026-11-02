# An actual Shannon-information source clock for the selected binary law

Date: 2 November 2026. Author: `/root/covariance_tests`.
Status: complete auxiliary candidate; independent audit requested.
This is a nonlinear extension of BQC, not a communication theorem.

Dependencies: BQC, `covariance_binary_defect_clock_representation.md`, frozen
`524284a912dfcebb358b3c0db9a0af5ae3272e8f`; and its actual EPM/BEM law.
All conditional laws, actual deterministic endpoints and the physical-postphase
source convention are those of BQC. No new source-state extension is made.

## SHC1. Convex remainders on the actual reverse martingale

Use BQC's physical-right cadlag posterior Bbar, raw future sigma-fields G_t,
and extended bounded reverse martingale Y on [-1,T]. The extension at reverse
zero retains the ACTUAL terminal posterior B_T. Write B_t=Bbar_t, remembering
that these equal the actual state posteriors at every deterministic time.

For a convex C2 function phi on [0,1], put

    D_phi(u||v)=phi(u)-phi(v)-phi'(v)(u-v),
    rho_phi(b)=(1-b)phi(0)+b phi(1)-phi(b).

The increasing reverse Ito remainder is

    K_phi(r)=(1/2) int_(-1,r] phi''(Y_s) d[Y]^c_s
                 +sum_(-1<s<=r) D_phi(Y_s||Y_(s-)).

Reflect it with precisely the same endpoint convention as BQC:

    Q_phi(t)=K_phi(T)-K_phi((T-t)-),       0<=t<=T.       (SHC1.1)

It has no initial physical atom. Its physical jump is

    Delta Q_phi(t)=D_phi(B_(t-)||B_t),     0<t<=T.       (SHC1.2)

The order of the two arguments matters. The physical later posterior is
the REVERSE prejump value and therefore the base point of the remainder.
In particular a nonlinear jump remainder is not phi''(B_t)(Delta B_t)^2/2.

The clock Q_phi is forward adapted. For a deterministic prefix ending at
a continuity point of H(t)=E B_t^2, use BQC's good partitions and the sums

    sum_j D_phi(B_(t_j)||B_(t_(j+1))).                 (SHC1.3)

They converge in probability to (SHC1.1): after reflection these are the
standard realized Ito remainders for the cadlag reverse martingale. One may
prove this directly by separating finitely many jumps larger than epsilon,
Taylor-expanding the remaining increments, and then sending epsilon to zero;
uniform continuity of phi'' and the realized quadratic-variation convergence
control the error. Every prefix sum is measurable in the actual forward
filtration at the prefix end. Right continuity then proves adaptation at all
times, and the actual terminal jump is added explicitly. Q_phi is increasing
and cadlag, not asserted forward predictable or a physical-jump compensator.

The remainder bound D_phi(u||v)<=||phi''||infinity (u-v)^2/2 and BEM4's
quadratic-sum L2 bound also give uniform integrability of these sums. Thus
their physical-postphase weighted limits are justified in L1, just as in
BQC4. The actual source is

    D_phi(dt,dz)=E[delta_(t,Z_t)(dz) dQ_phi(t)].        (SHC1.4)

Here the symbol D_phi denotes the scalar two-point remainder in (SHC1.2)
and, when supplied measure arguments, its associated full-phase source.

## SHC2. Exact conditional entropy risk and a legal born-path formula

Conditional Ito between reverse time (T-t)- and T gives

    E[phi(B_0)|G_t]-phi(B_t)=E[Q_phi(t)|G_t].

The affine part of rho_phi is a reverse martingale. Consequently

    rho_phi(B_t)
       =E[rho_phi(B_0)+Q_phi(t)|G_t].                 (SHC2.1)

This includes both ACTUAL deterministic endpoint values. If I is determined
by Z_0, then B_0=I and the first term is zero. In general it is nonnegative.
For every bounded Borel phase test f,

    int f rho_phi(b_t)dmu_t
       =E[(rho_phi(B_0)+Q_phi(t))f(Z_t)].             (SHC2.2)

Apply BQC6's independent exponential inverse-level sampling to Q_phi. Its
terminal mean is finite because phi is bounded on [0,1]. EPM therefore gives
one actual source continuation kernel, defined on this source's own sampled
birth measure, with

    rho_phi(b_t)mu_t
       =[rho_phi(b_0)mu_0] P_(0,t)
        +int_((0,t] x phase) K_(s,z)[Z_t in .] D_phi(ds,dz). (SHC2.3)

All continuations are the original selected dynamics; for a source born at
t the value at time t is its actual postphase. This source formula does not
evaluate an arbitrary ordinary-time version of b at the birth point.

It also implies the full weak risk-source equation with the original row.
Indeed multiply each actual future smooth martingale identity at a sampled
birth by its integrable birth weight, then use Fubini. The generator of a
compact smooth phase test is bounded; E Q_phi(T)<infinity pays the passage.
No uniqueness theorem for an inhomogeneous Borel forward equation is needed.

## SHC3. Bounded-curvature approximation to Shannon entropy

Let

    phi(b)=b log b+(1-b)log(1-b),
    h2(b)=-phi(b),

with 0 log 0=0. For integers n>=4 set

    c_n(b)=min(n,1/[b(1-b)]),    c_n(0)=c_n(1)=n,
    phi_n''=c_n,    phi_n(0)=phi_n(1)=0.

These are convex C2 functions. They decrease uniformly to phi. For example
the Green-function representation

    phi_n(b)=-int_0^1 min(b,u)(1-max(b,u)) c_n(u)du

shows pointwise monotone convergence to the function with the displayed
Shannon second derivative and zero endpoint values; continuity on the compact
interval then gives uniform convergence.

Construct Q_n by SHC1. If m>=n, then phi_m-phi_n is convex, so Q_m-Q_n is
itself an increasing nonnegative clock. Moreover conditional Jensen gives

    E Q_n(T)=E phi_n(B_0)-E phi_n(B_T)<=log 2.

Thus Q_n(T) increases to a finite integrable limit. For m>=n,

    sup_(0<=t<=T) |Q_m(t)-Q_n(t)|<=Q_m(T)-Q_n(T).

Consequently Q_n converges uniformly on physical paths, almost surely and
in mean supremum norm, to a finite increasing cadlag forward-adapted clock
Q_Sh. There is no initial atom; the terminal atom remains. No uniform higher
moment or bounded-curvature claim is inferred for this limiting clock.

Its jump is the full Bernoulli relative entropy

    Delta Q_Sh(t)
      =B_(t-) log[B_(t-)/B_t]
        +(1-B_(t-))log[(1-B_(t-))/(1-B_t)]
      =KL(Bern(B_(t-)) || Bern(B_t)).                  (SHC3.1)

The extended-value convention is understood. A reverse martingale in [0,1]
cannot leave a boundary value once it has reached it, so the impossible
infinite boundary jumps have probability zero. Equivalently finiteness of
Q_Sh(T) already excludes such jumps. Its continuous part is the monotone
limit of the continuous curvature integrals, not a separate formal trace.

The measure D_Sh=E[delta_(t,Z_t)dQ_Sh(t)] is the monotone limit of the
positive sources D_phi_n. Passing SHC2.1--3 by monotone or bounded convergence
gives

    h2(B_t)=E[h2(B_0)+Q_Sh(t)|G_t],                    (SHC3.2)
    E Q_Sh(T)=E h2(B_T)-E h2(B_0).                     (SHC3.3)

It has the SAME legal born-path construction and full original-row source
equation for h2(b_t)mu_t. In particular

    E[Q_Sh(t)|Z_t]<=h2(b_t(Z_t))<=log 2.               (SHC3.4)

Thus this source's ordinary postbirth occupation has density at most log 2
with respect to the actual ordinary phase law, even if its birth measure
is singular. This is a new actual clock, not merely an entropy number.

Since phi''>=4 on (0,1), convex-remainder comparison gives, pathwise,

    dQ_Sh >= 2 dQ,         D_Sh >= 2 D,                (SHC3.5)

where Q and D are BQC's quadratic clock and BEM defect. The reverse upper
comparison does not hold uniformly near binary values.

## SHC4. Source-mass bounds from the quadratic information loss

Write L=E|B_0-B_T|^2<=1/4. If B_0=I is binary, then

    E Q_Sh(T)=E h2(B_T)<=2 L log(e/L),                 (SHC4.1)

with the value zero at L=0. To check the bound, put m=min(b,1-b) and
r=b(1-b). Then m<=2r, h2(b)<=m log(e/m)<=2r log(e/r).
Concavity of r log(e/r) and E r(B_T)=L prove (SHC4.1).

Without pure initial labels one still has the quantitative bound

    0<=E Q_Sh(T)<=h2(sqrt(L)).                        (SHC4.2)

Indeed the elementary binary entropy continuity inequality
|h2(u)-h2(v)|<=h2(|u-v|), followed by concavity and Cauchy--Schwarz, gives
E|h2(B_T)-h2(B_0)|<=h2(E|B_T-B_0|)<=h2(sqrt(L)).
The last use of monotonicity is valid because sqrt(L)<=1/2.

The source now carries the correct rare-error Shannon scale as a genuine
actual birth clock with original-law continuations. It does not make the
fixed-observation variance face small, and it does not pay the continuation
remainder in FPR. In particular the full-floor short-time calibration FFC
has source mass O(T^(1+sigma) log(e/T)) while its frozen current is of order
T^2 for 1<sigma<2. The remaining fixed-normalized two-anchor communication
obligation therefore still needs its geometry and the original profile.
