# Fixed geometric shells force common null endpoint carriers

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new strengthening and simplification of FPD, author checked;
independent reconstruction requested. No positive-time spatial tag or
classical counterexample is claimed.

Exact dependencies:

* FPD, `trace_floquet_digits_pure_dense_endpoints.md`,
  `8350879cc0c1e6c8a60f0c1bdb0469baff87df56`, FPD2--3: the literal
  microscopic Floquet quotient, its Doeblin minorization, and its
  strictly negative invariant cosine mean.
* CFU, `trace_cosine_shell_fourier_uniqueness.md`,
  `316e2ecae8f709b4aeb392beafb5d2961febe594`: existence/uniqueness for
  the explicit infinite cosine-shell law.

The new point is a bounded smooth-test comparison with the FULL infinite
kernel. It controls all larger marks by finite intensity and all smaller
marks by their second moment. A martingale strong law then replaces
FPD's adaptive finite-moment recursion.

## FGC1. Stronger actual-law statement

Fix d=1, 0<sigma<2, 0<lambda<Lambda and T>0. There exists a finite
structural geometric ratio Q>2 with the following property. For every
countable set D={t_m:m>=1} in (0,T), there is one explicit kernel

    k(t,x,v,w)=a_0+epsilon sum_(j>=1)
                      cos(n_j x+m_j(t)v)1_(E_j)(w),
    a_0=(lambda+Lambda)/2, epsilon=(Lambda-lambda)/4,
    E_j={M_j^(-1)<|w|<2M_j^(-1)},

with M_(j+1)/M_j=Q, n_j=M_j^(1+sigma) odd integers, and the same stable
bounds lambda,Lambda, such that its well-posed actual kinetic law obeys:

For each t_m there is one Borel null set A_m in REAL position satisfying

    P_(s,z)(X_(t_m) in A_m)=1
             for EVERY deterministic s<t_m and EVERY phase point z. (FGC1.1)

Thus the spatial transition from any earlier initial probability is purely
singular at t_m, with the SAME carrier A_m for every starting point. If D
is dense, the purely singular endpoint times of each fixed law form a
dense G_delta after its start, by FPD8.

Common carrier is essential wording: this construction does not put two
tags in disjoint carriers. Both initial populations enter the same A_m.
It supplies no immutable spatial classifier for an initial bit.

## FGC2. A bounded C2 backward test for the one-band Floquet model

Let P be the microscopic one-cycle chain in FPD2, pi_* its invariant law,
and m_*=-b with b>0 its cosine mean. Let delta_*>0 be its Doeblin constant.
Choose a fixed integer L large enough that

    2(1-delta_*)^L<=b/4.                                (FGC2.1)

For the one-band microscopic process on [0,L], put

    U(r,xi,eta)=E_(r,xi,eta) cos(xi_L).

It satisfies |U|<=1 and, at the initial integer-cycle boundary,

    U(0,xi,eta)<=m_*+2(1-delta_*)^L<=-3b/4               (FGC2.2)

for every real initial pair. There is a finite structural C_L such that

    sup_(0<=r<=L) ||D_(xi,eta)^2 U(r,.)||_infinity<=C_L. (FGC2.3)

Here is a direct derivative payment. Use the translation-invariant
reference multiplier a_0-epsilon on {1<|z|<2} and a_0 elsewhere. The
remaining backward operator is

    B_r f=epsilon[1+cos(xi+c(r)eta)] I_E f,

where 0<=c(r)<=1 is the unit sawtooth clock and I_E is the finite symmetric
annular generator. For each fixed integer k, I_E is bounded on C_b^k,
and multiplication by the displayed cosine has a C_b^k operator bound
uniform in r. The additive reference kinetic semigroup obeys

    ||P_h^ref f||_(C_b^k)<=C_k(1+h)^k||f||_(C_b^k),

by differentiating its ballistic initial-position/velocity dependence.
The bounded-perturbation Duhamel series and Gronwall therefore bound all
spatial derivatives of U of each fixed order on this fixed horizon.
In particular they give FGC2.3. The terminal cosine has bounded derivatives
of every order.

This argument needs no global strong continuity in the uniform norm of
the unbounded transport semigroup. The finite-proposal transition gives
the pointwise Duhamel identity, and its uniformly bounded derivative
integrands justify spatial differentiation. On each of the finitely many
open clock cycles the coefficients are smooth in time locally in phase;
the same identity gives the usual classical backward equation locally.
The function U is continuous across the deterministic resets. Dynkin's
formula can consequently be applied on the open cycles and patched.
Localizing in phase and using |U|<=1 plus the bounded generator difference
below pays its use along the full actual law.

## FGC3. Other geometric shells have uniformly small effect on this test

Choose Q>2 for now. In shell-j microscopic coordinates

    xi=n_j X, eta=M_j V, u=(t-a)/tau_j,
    tau_j=M_j^(-sigma), n_j=M_j^(1+sigma),

the j-th perturbation has exactly the unit-band form in FPD2. Every
coarser physical shell i<j becomes a microscopic annulus with |z|>=Q.
Every finer shell i>j lies within |z|<=2/Q. At each mark there is at most
one perturbation, and its magnitude is at most epsilon.

Let A_full and A_one denote respectively the actual rescaled generator
and the one-band model generator at the same phase and physical age.
Their transport parts are identical. Centered differences, FGC2.3 and
|U|<=1 give

    |(A_full-A_one)U|
       <=C_sigma epsilon[
              C_L Q^(-(2-sigma))+Q^(-sigma)].              (FGC3.1)

There is no sum over shell counts on the right: the fine part is bounded
by the full small-mark second-moment integral, and the coarse part by
the full large-mark intensity integral. No derivative of any other
coefficient row is used. Their phases and histories may be arbitrary.

Apply the one-band backward test to the ACTUAL rescaled process over its
last L complete cycles before a j-th focus. Conditional Dynkin and the
model equation yield

    |E[cos(n_j X_(t_*)) | F_(t_*-L tau_j)]
           -U(0,n_j X_(t_*-L tau_j),M_j V_(t_*-L tau_j))|
       <=C_sigma L epsilon[
              C_L Q^(-(2-sigma))+Q^(-sigma)].              (FGC3.2)

This compares the full infinite process, retaining all other shells.
It is not conditioning on the absence of their jumps. The argument first
holds with phase stops; the bounded difference FGC3.1 and conservative
actual paths remove those stops. The finite clock boundaries introduce
no jumps of U, so patching produces no extra term.

Choose Q sufficiently large that the right side of FGC3.2 is at most b/4.
Together with FGC2.2 this gives the uniform conditional inequality

    E[cos(n_j X_(t_*)) | F_(t_*-L tau_j)]<=-b/2.           (FGC3.3)

It is valid for every shell assigned to focus at t_*, whenever the last
L cycles lie after the starting time, and for every initial phase state.
The constants depend only on sigma,lambda,Lambda.

## FGC4. One explicit fixed-ratio kernel

Choose an ODD integer B sufficiently large that Q=B^(1/(1+sigma))
satisfies FGC3. Take

    n_j=B^j, M_j=B^(j/(1+sigma)), tau_j=M_j^(-sigma).

These give the exact required scaling, odd spatial frequencies, and one
fixed geometric radial ratio. Partition the indices into infinite J_m.
For j in J_m set

    c_j(t)=tau_j-((t-t_m) mod tau_j), m_j(t)=n_j c_j(t).

Thus every assigned t_m is a focus/reset of every clock in J_m. Use these
data in FGC1's coefficient. ODF's actual compactness/common-generator
argument applies, and CFU makes the resulting law unique from every
deterministic start. All constants and the geometric ratio are fixed
before any initial population is chosen.

## FGC5. Time-separated digit observations give a common null carrier

Fix m. Select a subsequence j_1<j_2<... from J_m so rapidly increasing
that, with h_l=L tau_(j_l),

    n_(j_l) h_(l+1)<=2^(-l^2).                             (FGC5.1)

This is possible because J_m is infinite and tau_j decreases to zero.
Put a_l=t_m-h_l. Discarding a finite prefix makes a_l positive, increasing,
and after any given starting time s<t_m. The subsequence and carrier
below do not depend on the starting state or law.

For an actual law started at a deterministic point, define

    Y_l=cos(n_(j_l) X_(t_m)),
    Z_l=cos(n_(j_l) X_(a_(l+1))),
    G_l=F_(a_l).

The stable upper bound gives a finite beta moment of sup|V| on the fixed
horizon for any 0<beta<min(1,sigma). From X'=V and FGC5.1,

    E|Z_l-Y_l|
       <=C[n_(j_l) h_(l+1)]^beta
       <=C 2^(-beta l^2).                                (FGC5.2)

The constant can depend on the deterministic initial point; summability
is all that is needed. Thus both sum_l |Z_l-Y_l| and

    sum_l e_l,  e_l=E[|Z_l-Y_l| | G_l],

are finite almost surely, by Tonelli. FGC3.3 gives

    E[Z_l | G_l]<=-b/2+e_l.                               (FGC5.3)

Now Z_l is G_(l+1)-measurable. The bounded martingale differences
Z_l-E[Z_l|G_l] have averages tending to zero almost surely: for example
their series after division by l is L2-bounded and converges, and the
Kronecker lemma gives the average statement. Averaging FGC5.3 and using
the two summable errors yields

    limsup_(K->infinity) (1/K)sum_(l=1)^K Y_l<=-b/2
                                                  almost surely. (FGC5.4)

Under Lebesgue measure on [0,2pi], the distinct integer cosines are
orthogonal. Along K=2^q their averages tend to zero almost everywhere,
by their squared L2 norm 1/(2K) and Borel--Cantelli. Periodicity extends
that statement to almost every real position. Therefore the Borel set

    A_m={x:limsup_(q->infinity) (1/2^q)
                    sum_(l=1)^(2^q) cos(n_(j_l)x)<=-b/2}

is Lebesgue-null and has probability one under X_(t_m) for EVERY
deterministic earlier start (s,z). Removing a finite prefix of the chosen
subsequence changes none of its limiting averages, so one and the same
A_m works for every s<t_m. Mixture over deterministic starting points
extends the assertion to arbitrary initial probabilities, including ones
without a finite moment. This proves FGC1.1.

## FGC6. Classical regularity and the remaining target distinction

If desired, choose the fixed B, hence Q, even larger to satisfy the
row-window separation in `trace_pure_endpoints_inside_row_holder_class.md`.
The budget 2epsilon^2 log2 is fixed first; RSH's sufficient window is
then fixed; Q can exceed its required gap. Thus the same common-carrier
phenomenon occurs inside that already proved classical Holder class.

The construction now gives a particularly explicit obstruction to any
proof requiring spatial endpoint Lebesgue densities: even all starting
points can enter a common null carrier at each of a dense collection of
times under one well-posed uniformly elliptic kinetic jump process.
It does NOT prevent communication between those starting points. It
does NOT produce opposite tag carriers, and it does NOT imply singular
physical-time occupation. Those distinctions, and the missing original
classical sharp-field/vanishing-energy realization, remain essential.
