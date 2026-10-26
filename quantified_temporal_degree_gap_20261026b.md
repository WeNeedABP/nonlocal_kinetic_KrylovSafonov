# An explicit temporal-complexity cost for scalar focusing profiles

Date: 2026-10-26. Author: `/root/alternative_analysis`.
Status: written auxiliary proof, author reconstruction; independent review pending.
This quantifies the formerly unspecified dependence on temporal degree in
`finite_harmonic_gap.md` (base blob c87e9c45d3ef9e5573bce4729663128de0555998).
It also permits approximation of profile VALUES by trigonometric polynomials;
no equation for the approximating polynomial is assumed or manufactured.
The unrestricted target remains unresolved.

Write sigma=2s in (0,2), a=(1+sigma)/sigma, b=1/sigma, and

    B=(aX+V) partial_X+bV partial_V,
    q_sigma=2sigma/(2-sigma),
    Psi_sigma(N)=N log(N+1)+N^q_sigma.

All constants below may depend on sigma,lambda,Lambda and the fixed compact
set K, but not on N, omega, the profile's derivatives, or kernel oscillation.
Dimension is one in both X and V.

## QTG1. Quantified finite-degree theorem

Fix an integer N>=1. Suppose U is a real trigonometric polynomial of degree at most N in phase
theta=omega q, is bounded by one on all of R_q times R^2_(X,V), and has the
local C1(X)/C2(V) classical regularity in FHG1. Suppose

    M^- U-e <= U_q+BU <= M^+ U+e                         (QTG1.1)

globally, with e>=0 and the full increment-even stable extremals. There is
a constant C_K>=1 such that

    (osc_(q in R,z in K) U)^2
      <= exp(C_K Psi_sigma(N))
         e/min(omega^(4N),1).                           (QTG1.2)

In particular, for every fixed omega_0>0 the denominator can be absorbed
into exp(C_(K,omega_0) Psi_sigma(N)) uniformly for omega>=omega_0.

Only the new quantitative part of the proof follows below. The two contact
energy budgets are reconstructed explicitly in QTG2; their constants are
independent of N because our entire crossing schedule has bounded duration
and stays in one bounded rectangle.

## QTG2. Contacts and original-law energy on one bounded horizon

Select an admissible measurable even kernel k(q,z,w) which realizes the
projection of U_q+BU onto [M^-U,M^+U]. Then

    A=-partial_q-B+L_k,              |AU|<=e.

This is a phase-dependent real realization. No simultaneous realization of
Fourier coefficient equations is used. For p in (0,min(1,sigma)), put

    Phi(X,V)=(1+(X+V)^2+V^2)^(p/2).

The explicit stable integral and OU drift calculation gives

    A Phi <= C-c Phi.

For 0<e<=1, U-ePhi and -U-ePhi attain their maxima over the phase circle
and phase space. At either maximum, the classical nonlocal maximum principle
and |AU|<=e imply Phi<=C. Thus the two maximizing spatial/velocity states
belong to one fixed compact K_0. Their U values c_+,c_- satisfy

    c_+-c_- >= nu-C_K e,
    nu=osc_(q,z in K) U.                                 (QTG2.1)

All comparison paths below lie in one fixed rectangle D_R and run for time
at most T_*, both independent of N. Replace k by lambda below a microscopic
increment cutoff zeta, chosen after this individual U and N. Uniform local
velocity Hessian bounds make the resulting error at most e in D_R. The
actual law is a full additive lambda-stable OU process plus finite residual
proposals. Stop on exiting D_R, retaining the exit overshoot. If the plus
law starts at its contact and Y_t=c_+-U(q_+-t,Z_t), with stopped arguments,
global maximality gives Y_t>=-ePhi(Z_t). Dynkin, the Lyapunov bound and
|Y_t|<=2 give

    E sup_(t<=T_*) |Y_t|^2 <= C e,
    E int_0^(T_* wedge tau_R) Gamma_zeta(U)(q_+-t,Z_t)dt
      <= C e.                                          (QTG2.2)

Indeed first E|Y_t|^2<=2E|Y_t|<=C e follows from |EY_t|<=2et and the
lower bound on Y_t. The jump identity

    A_zeta(c_+-U)^2=Gamma_zeta(U)-2(c_+-U) A_zeta U

then bounds the integrated energy. Doob's L2 inequality bounds the supremum
of the martingale part; its drift is at most 2eT_*. The minus contact has
the identical bounds with c_-. The localization and exit terms use a
moment exponent strictly between p and min(1,sigma), as in FHG2. These
constants depend on T_*,D_R,K_0 only, hence are independent of N,omega.

## QTG3. A bounded-horizon schedule of 2N+1 distinct-speed crossings

Put n=2N+1. There exist structural c,C>0 and, for each N, an interval

    I_N=[-ell_N,ell_N],       ell_N=c/N,

and a controlled event E_+ on which the plus path makes n designated
left-to-right crossings of I_N before T_*, while remaining in D_R. The
inverse crossing times t_j(x) obey

    c <= X'_t <= C,
    c/N <= |t_j'(x)-t_l'(x)| <= C  (j!=l),                (QTG3.1)

with each difference having fixed sign. Moreover

    P(E_+) >= exp[-C Psi_sigma(N)].                      (QTG3.2)

An independent minus law admits a single designated crossing of I_N, with
the same speed bounds, and probability at least the right side of QTG3.2.

Here are quantitative details, so the estimate is not an inference from
unspecified FHG constants. Choose n distinct desired speeds u_j in [1,2]
whose reciprocals are separated by c_1/N. During a deterministic OU passage
beginning at X=-2ell_N,V=-u_j, the spatial speed -(aX+V) differs from u_j
by C_sigma ell_N until X=2ell_N. By decreasing the constant c in ell_N,
this variation is less than c_1/(100N). Flip V to a fixed positive value
after the passage, return to X=-2ell_N, and set V=-u_(j+1). Every passage
and return lasts between c_2/N and C_2/N. The number of jumps is at most
C_3 N, all their sizes are bounded above and away from zero, and the entire
schedule has duration at most a structural T_* in a structural rectangle.
The inverse speed intervals have gaps c_4/N.

Use a bounded preliminary control stage to take each state of K_0 to the
first starting point. Three prescribed jumps at fixed separated times suffice
with jump sizes uniformly bounded above and away from zero: the last two
impulse vectors span phase space, so after fixing a sufficiently large first
jump they can solve the two endpoint equations; their coefficients of this
first jump are nonzero because the three impulse vectors have distinct
directions. Compactness of K_0 gives uniform bounds. This stage stays in a
larger fixed rectangle and adds only fixed duration and three jumps.

Allow each prescribed jump time and size an interval of radius

    eta_N=c_5 N^-3.

The position perturbation is at most C N eta_N globally. The velocity
perturbation has that same bound OUTSIDE the union of prescribed jump-time
windows, where the perturbed and reference skeletons have completed the same
set of jumps. Inside a jump-time window a shifted O(1) jump can give an O(1)
velocity discrepancy; it is not claimed small. It remains uniformly bounded,
so enlarging the fixed rectangle retains confinement there. Choose each
designated passage across I_N inside the middle part of its passage from
-2ell_N to 2ell_N. These middle portions, and their endpoint margins, are
separated from the jump-time windows by c/N. Consequently the O(N eta_N)
velocity comparison holds on every portion where inverse speeds are used.

Since C N eta_N<=C c_5/N^2, decreasing c_5 preserves all crossing endpoint
margins and inverse-speed gaps, provided the remaining noise has path
supremum at most c_6/N. Time windows are disjoint since schedule spacings
are bounded below by c/N. The small-noise path is compared globally with
its OWN realized large-proposal skeleton, including that skeleton's actual
jump times. There is no iteration of coefficient-dependent deterministic
flows: their common drift is the fixed linear OU drift.

Split the upper proposal process at

    r_N=c_7 N^(-2/(2-sigma)).                            (QTG3.3)

Require exactly the prescribed large proposals, with their times and marks
in the specified windows and their acceptance marks in the guaranteed
lambda part. Exclude every other proposal of magnitude greater than r_N.
Their total rate is at most C r_N^-sigma=C N^q_sigma. The required marks
stay in a fixed annulus, where their Levy density has a fixed positive
lower bound. Each prescribed time-and-mark rectangle therefore contributes
at least c eta_N^2. With J_N<=C N prescribed proposals, the probability of
the specified large-proposal configuration is at least

    exp(-C N^q_sigma) (c N^-6)^(C N)
       >= exp(-C Psi_sigma(N)).                         (QTG3.4)

For a negative logarithm the upper bound on J_N is used; constants are
enlarged to cover N=1. The Poisson configuration formula uses ordered,
disjoint time windows, so no omitted factorial is needed.

Conditional on the COMPLETE independent large-proposal configuration, the
accepted small even jump sum is a martingale. Its conditional maximal
second moment is at most

    C T_* r_N^(2-sigma)=C c_7^(2-sigma) N^-2.

The linear OU convolution has the same bound up to a structural factor.
Choose c_7 so small that the conditional probability of its supremum being
at most c_6/N is at least one half. Combining this with QTG3.4 gives QTG3.2.
The argument conditions on proposed jumps, never on accepted future jumps.
The state dependence of small-jump acceptance is retained. Choose the
microscopic consistency cutoff zeta<r_N afterwards. Thus all probability
constants are uniform over that cutoff and the measurable coefficient.

## QTG4. Sampling and interpolation with explicit powers of N

For a successful plus path, put H_jl(x)=t_j(x)-t_l(x). Its derivative has
one sign, lower magnitude c/N and upper magnitude C. For 0<delta<pi,
the one-dimensional change of variables gives

    |{x in I_N: dist(omega H_jl(x),2pi Z)<delta}|
       <= C N [delta |I_N|+delta/omega]
       <= C delta(1+N/omega).                           (QTG4.1)

There are at most C N^2 pairs. Hence with

    delta_N=c_8 N^-4 min(1,omega)                        (QTG4.2)

the complement G of all bad sets has |G|>=|I_N|/2. This works for every
successful path, with no assumption of independence between G and other
random variables. The n nodes exp(i omega(q_+-t_j(x))) then have pairwise
chordal separation at least c delta_N.

Define g(q,x)=(1/2) int_(-1)^1 U(q,x,v')dv'. Multiplication of
g(q,x)-c_+ by exp(iN omega q) gives an ordinary polynomial in
exp(i omega q) of degree at most 2N. Lagrange interpolation therefore gives

    |g(q,x)-c_+|^2
       <= n (C/delta_N)^(4N)
          sum_j |g(q_+-t_j(x),x)-c_+|^2,     x in G.     (QTG4.3)

The coefficient on the right is at most

    exp(C N log(N+1))/min(omega^(4N),1).                 (QTG4.4)

On each crossing, lower ellipticity bounds Gamma_zeta(U) from below by
c|U(q,X,V)-g(q,X)|^2 because all source velocities stay in D_R and the
receiving velocities are in [-1,1]. Changing time to x and using QTG2.2
shows

    E[1_(E_+) sum_j int_(I_N)
          |g(q_+-t_j(x),x)-c_+|^2 dx] <= C e.            (QTG4.5)

The constant is still independent of N: crossing time intervals are
disjoint, their total duration is bounded, and n|I_N| is bounded. The
single minus passage has the analogous bound with c_- and its inverse
time s(x).

Use QTG4.3 at q=q_--s(x), together with

    |c_+-c_-|^2 <=2|g(q_--s(x),x)-c_+|^2
                     +2|g(q_--s(x),x)-c_-|^2.

Integrate this inequality over G and average over independent plus and
minus laws, restricted to their successful events. The left side is at least

    (|I_N|/2) P(E_+)P(E_-) |c_+-c_-|^2.

On the right enlarge G to I_N, discard one event indicator, and apply
QTG4.5 and its minus analogue. The factor |I_N|^-1 is O(N), and both
event probabilities have the lower bound QTG3.2. Combining these estimates
with QTG2.1 proves QTG1.2. The cases e>=1 and e=0 follow respectively by
boundedness and by applying the positive-error assertion with every e'>0.

## QTG5. Explicit necessary temporal complexity

Let U_j have degrees N_j, frequencies omega_j>=omega_0>0, defects e_j->0,
and oscillations nu_j on one fixed compact K. If nu_j does not decay as
any fixed positive power of e_j (in particular if nu_j>=nu_0>0), then
along the corresponding subsequence

    Psi_sigma(N_j) >= c log(1/e_j).                      (QTG5.1)

More precisely replace the right side by c log(nu_j^2/e_j) whenever
that quantity is positive. For fixed positive oscillation, writing
L_j=log(1/e_j), this implies, for sufficiently large j,

    N_j >= c L_j/log(2+L_j),          0<sigma<=2/3;
    N_j >= c L_j^((2-sigma)/(2sigma)), 2/3<sigma<2.       (QTG5.2)

The same lower growth holds when log(nu_j)/log(e_j)->0. A mere statement
that nu_j e_j^-theta is unbounded for every theta must be applied along
a subsequence for the chosen theta; it does not assert that every index
has subpower oscillation. These are necessary conditions, not constructions.

## QTG6. Approximation in values suffices; no Fourier-kernel realization

The proof also yields a useful exact variant. Let U be any bounded classical
periodic profile satisfying QTG1.1. Suppose that, on the fixed receiving
rectangle used above, there is a real degree-N trigonometric polynomial
P_N(q,x,v) in the SAME phase omega q, with

    sup |U-P_N| <= eta.

No differential inequality for P_N is required. Average P_N in the receiving
velocity to approximate g within eta. Its interpolation formula gives

    |g(q,x)-c_+|^2 <= C n(C/delta_N)^(4N)
       [sum_j |g(q_+-t_j(x),x)-c_+|^2+n eta^2].          (QTG6.1)

All contact and path-energy estimates still apply to the ORIGINAL U and
ORIGINAL realizing kernel. Integrating QTG6.1 as above gives

    nu^2 <= exp(C_K Psi_sigma(N))
             (e+eta^2)/min(omega^(4N),1).                (QTG6.2)

For example, assume omega>=omega_0 and a family has uniform approximation
errors eta_N<=A exp(-a_0 N^r), where r>max(1,q_sigma), with fixed A,a_0,r.
Then for every theta<1/2 there is a uniform constant C_theta such that

    nu <= C_theta e^theta,              0<e<1/4.         (QTG6.3)

Choose N of size (log(1/e)/a_0)^(1/r). Then eta_N^2<=C e^2 while
Psi_sigma(N)=o(log(1/e)); absorbing the latter into any fixed smaller
power of e proves QTG6.3. Ordinary C-infinity temporal regularity does not
supply this approximation rate or any common constants. The hypothesis
is substantial and is not part of the target. This corollary is recorded
because it uses approximation of actual observed values and thus avoids
the invalid step of imposing a single realizing kernel on Fourier modes.

## Scope and review obligations

This note supplies a quantitative obstruction to one class of approximate
counterexamples. It gives neither a full-class Holder estimate nor an
admissible counterexample. Its fragile new step is the uniform-in-N bounded
crossing schedule and the conditional noise estimate QTG3. The contact
energy and interpolation architecture are inherited from FHG, with their
individual-profile cutoff order retained. No external theorem beyond
elementary Poisson configuration probabilities, martingale inequalities
and polynomial interpolation is used in the new quantitative argument.
