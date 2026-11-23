# NLC36 — Near-linear receiving completion and actual late-count prices

21 November 2026 UTC. Author: `/root/height_particles`.
The fixed-earlier-time late-count idea in Section 5 was proposed by
`/root/contact_current`. **Independent audit requested.**

PCE's post-count estimate admits a general concave version. It gives
all-eta unthinned completions whose source is almost linear in the TRUE
receiving height, while their entrance distortion is still o(H).
Separately, actual late receiving powers have a quantitative small price
from a fixed earlier cohort. This permits one potential with a growing
time gain, but that gain can itself create a very small diagonal weight
even for a constant original height. The calibration is retained.

## 1. The exact PCE operator and a concave growth function

Use PCE's original actual height H with source A, its fixed terminal T,
and its unthinned actual base counting operator Kop. Its future-count
norm is K, and

    Z_t=1+H_t+A(T-t)>=1

is a nonnegative supermartingale in the same conditional sense as PCE.
The count retains true post-values and the original/marked adaptation
convention. All physical receiver legality remains as stated there.

Let phi:[0,infinity)->[0,infinity) be increasing, concave and absolutely
continuous, with phi(0)=0, and assume

    int_1^infinity phi'(r)/r dr<infinity.             (L1)

Put, for x>=1,

    Psi(x)=phi(x)+x int_x^infinity phi'(r)/r dr.       (L2)

Then Psi is finite, increasing and concave on [1,infinity), and
Psi(x)/x tends to zero. Indeed Psi'=int_x^infinity phi'(r)/r dr and
Psi''=-phi'(x)/x almost everywhere; phi(x)/x tends to zero since an
eventually positive limit of the nonincreasing derivative would violate
L1. The tail integral in L2 also tends to zero.

PCE's honest first-crossing argument and layer cake give exactly

    Kop phi(Z)<= (1+K)Psi(Z).                        (L3)

This is an actual post-value bound, including the possible counted
crossing atom. It is not an assertion that Kop maps the first power of
Z to a finite process.

## 2. A nonlinear near-linear completion for every eta

For every fixed eta>=0 consider

    P=Kop phi(1+H+eta P).                            (L4)

It has a nonnegative original-adapted cadlag solution with

    P_t<=C Psi(Z_t)+D_eta,
    C=2(1+K),                                       (L5)

where D_eta is finite. Assume E Psi(Z_(s0))<infinity when a globally
integrable terminal potential is desired. A finite original first
height moment suffices for this assumption.

To prove the deterministic supersolution, choose R>=1 so large that
eta C Psi(x)<=x for x>=R. For all x>=1,

    phi(x+eta C Psi(x))<=2phi(x)+L_eta,
    L_eta=phi(R+eta C Psi(R)).                       (L6)

On x>=R use concavity phi(2x)<=2phi(x); on the compact interval use the
additional constant. A concave increasing phi with phi(0)=0 is
subadditive. Therefore if P<=C Psi(Z)+D, then

    Kop phi(1+H+eta P)
       <=C Psi(Z)+K[L_eta+phi(eta D)].                (L7)

Because phi(x)/x tends to zero, one can choose D=D_eta with
D>=K[L_eta+phi(eta D)]. Thus the right side preserves the proposed
supersolution. Iterate L4 increasingly from zero.

The same conditional monotone-convergence and optional-section argument
as PCE identifies the limit with the cadlag potential of its integrable
total true counted reward. Its integrability follows from L7 at the
initial time; it does NOT require E Psi(sup Z)<infinity. The latter can
fail for near-linear Psi. Consequently P is class D, P_T=0, and all
its true counted post-values occur in L4.

## 3. Uniqueness and the completed source

Uniqueness holds among deterministic linear-growth solutions, and hence
in L5's smaller growth class. To see this, if P,Q<=L(1+H) after enlarging
L, then with P0=Kop phi(1+H), monotonicity and concavity give

    P,Q>=P0,
    P,Q<= (1+eta L)P0.                              (L8)

Thus P<=c Q for some deterministic finite c>=1. Writing a=1+H, the
same growth bound for Q yields

    a+eta P<=a+c eta Q
       <=[1+theta(c-1)](a+eta Q),
    theta=eta L/(1+eta L)<1.                        (L9)

Since phi(c'x)<=c'phi(x) for c'>=1, applying Kop proves
P<=[1+theta(c-1)]Q. Iteration sends c to one. The reverse comparison
gives equality. No smallness of a linear resolvent is assumed.

Set U=H+eta P and let B be the actual base-channel compensator of
phi(1+U_post). Then

    P_t=E_t int_t^T B_s ds,
    dU<=(A-eta B)dt+dM,
    U>=H,   U_T=H_T,
    U<=H+eta C Psi(1+H+A(T-t))+eta D_eta.             (L10)

In particular U<= (1+delta)H+C_(eta,delta) for every fixed delta>0.
All constants belong to the one original fixed terminal interval.
Every true physical/vertical receiving remainder still uses U_post;
the full original row is unchanged.

For PMR's pair height H=S, replace A by 2A. Under the same legal common-u
native receiving trace, subadditivity of phi gives

    B>=j E_rho[phi(1+Y_0+H_1)+phi(1+H_0+Y_1)]
       >=j phi(2+S+L_native(D))
       >=j phi(1+S).                               (L11)

Thus there is no sender thinning or native spatial gate. A pre-existing
legal-region restriction remains an actual restriction in L11.

## 4. Explicit almost-linear examples

For any fixed q>1, choose

    phi_q(x)=int_0^x [log(e+r)]^(-q)dr.              (L12)

Its derivative is positive and decreasing. For large x,

    phi_q(x) asymp x/[log x]^q,
    Psi_q(x) asymp x/[log x]^(q-1).                 (L13)

The first comparison follows by integrating on [x/2,x] for the lower
bound and splitting into geometric intervals for the upper bound.
For the second, substitute u=log r in the tail integral in L2; its
dominant term is [log x]^(1-q)/(q-1). These are deterministic scalar
comparisons, with fixed q-dependent constants.

Consequently L10/L11 produce a true receiving source of order
j S/[log(e+S)]^q at a distortion of order S/[log(e+S)]^(q-1).
For every fixed q>1 the source grows faster than S^b for every b<1,
and the distortion is still o(S).

One may approach the weak-L1 endpoint more slowly. For example take a
smooth positive decreasing derivative comparable at infinity to

    1/[log r (log log r)^(1+epsilon)],   epsilon>0.

Then phi(x) is comparable to
x/[log x (log log x)^(1+epsilon)] and Psi(x) to
x/(log log x)^epsilon. Only these stated large-x comparisons are used;
choose any bounded concave regularization near the origin. Neither
example reaches the full receiving first moment.

## 5. A quantitative late price from a FIXED earlier source time

Return to an original power 0<b<1. Fix an honest earlier source s with
T-s>=Delta>0, and let 0<h<=Delta/2. For PMR's relative velocity row,
TPD's actual conditional terminal-ball estimate has exponent
beta in (0,min(1,sigma)). Its soft consequence for exponent sigma>beta
gives, uniformly in the earlier velocity,

    E_s j_u <=C c Delta^(-beta/sigma)
                           (T-u)^(-1+beta/sigma),
                         T-h<u<T.                  (L14)

Indeed j_u=c(T-u)^(-1)(1+|W_u|/(T-u)^(1/sigma))^(-sigma), and the
elapsed time from s to u is at least Delta/2. Dyadic ball summation of
TPD pays the displayed soft tail. The combined two-channel count hence
has

    m_h:=E_s N((T-h,T])<=C_Delta h^(beta/sigma).     (L15)

Restrict PCE's post-height tail to this SAME late count. It is bounded
both by m_h and by (1+K)Z_s/r. Layer cake proves the sharper small-mass
estimate

    E_s sum_(T-h<u<=T, counted) Z_u^b
       <=[(1+K)Z_s]^b m_h^(1-b)/(1-b)
       <=C_(Delta,b) Z_s^b h^kappa_b,
    kappa_b=beta(1-b)/sigma>0.                      (L16)

This includes actual receiving overshoots. It does not assume that the
post-height is independent of the late count. The elapsed-time lower
bound Delta is essential; L16 is not uniform over starts approaching T.

## 6. One potential with a growing terminal-time gain

Let n>=0 and 0<=gamma<kappa_b. On a late interval 0<T-u<h0<e^(-1),
put

    G_u=(T-u)^(-gamma)[log(1/(T-u))]^n.              (L17)

Dyadically summing L16 over the log-age strips proves

    E_s sum_(T-h0<u<=T, counted)
                     G_u(1+H_u)^b
       <=C Z_s^b h0^(kappa_b-gamma)
                            [1+log(1/h0)]^n.        (L18)

For a noninteger n the same bound follows by monotonicity on each strip.
The constants depend on the fixed earlier separation Delta, n, gamma,
and b. An earlier bounded part of G may be added with its actual cost.

Hence from a fixed cohort with E Z_s^b<infinity the single potential

    P^G_t=E_t sum_(t<u<=T, counted)G_u(1+H_u)^b      (L19)

has finite entrance value, is cadlag class D, and has the exact source
-G_t times the original receiving-power compensator. It is one global
terminal potential. This paragraph makes NO nonlinear completion claim
for the time-dependent G, and gives NO uniform current-start version
of L5. The product current for U=H+eta P^G must keep its true U_post.

## 7. A growing gain can itself suppress the diagonal

This limitation is visible on an actual constant-row stable pair, with
original total height H=S=1 and A=0. There is no native colour separation
in this calibration. Keep the unthinned PMR count, choose G_u=[log
1/(T-u)]^n near T, and use L19. Its entrance is finite by L18 for every
fixed n. The original receiving reward is the constant 2^b.

At any current t and relative velocity W_t, the short stable event used
in NFL gives, for a fixed fraction of h=T-t,

    j_u>=c h^(-1)/(1+|W_t|/h^(1/sigma))^sigma

with conditional probability at least one half. On this fraction G_u
is at least tau^n. Thus

    P^G_t>=c tau^n/(1+|W_t|/h^(1/sigma))^sigma.     (L20)

In particular the completed observable U=1+eta P^G is of order at least
eta tau^n on the natural velocity diagonal, despite the constant
original height. Combining L20 with the hard-cap density tail and the
weight exp(-tau^p U) gives, for q_*=(p+n)/(1+sigma)>0,

    exp(-tau^p U)p(Z_h)/C_*
       <=C exp[-tau^p
                   -c_eta tau^q_* (log tau)^(sigma/(1+sigma))]
                                                               (L21)

for sufficiently large tau. The scalar minimization is the same
R-versus-R^(-sigma) split as NFL, without a native height term or the
positive tau^p log R. Norm equivalence permits R=|Z_h| in the lower
potential since |Z_v|<=R. The rate and kernel are actual; no changing
physical law is used in this example.

Choosing n large makes q_* arbitrarily large. Therefore a new fine
decay caused by a growing potential cannot by itself be attributed to
native colour separation. Its exact current, copy tail, coarse value,
and terminal potential must all be compared on that same carrier.
This is an auxiliary-law calibration, not a counterexample to the
mathematical target.

## Exact sources and provenance

* PCE36, `particle_post_count_embedding_and_nonlinear_receiver_completion.md`,
  `845df07a93d80f66e8ab847cc3ed48d95fee1a1a`; independent direct audit
  `75c1b6d72366bede5a9452108b9f68fa1cb3db3b`.
* PMR36, `particle_pair_height_midpoint_receiver_source.md`,
  `696e3cf6b250f9253415e7c236845b269fcbb450`.
* TPD26, `../../2026-11-16-evening-continuation/notes/root_explicit_actual_terminal_power_and_near_constant_dimension.md`,
  `6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630`, and audit
  `721f8252bd7cdc40aab6b7a7a0fb32ac1fce6b46`; its exact actual
  conditional terminal-ball statement was read in full for DCP.
* DCP36, `particle_fixed_centre_diagonal_receiving_clock_and_potential.md`,
  `0aaec6250a661941ad25659646083c50f81902da`, supplies the soft ball
  summation and stopping-clock input.
* NFL36, `particle_native_future_potential_lower_bound.md`,
  `4675c2eaa2226f979b21ffa0deab90dc7c6553e7`, contains the elementary
  stable maximal-event calculation used in Section 7.

Contact proposed L15--L18. The general concave completion, its uniqueness,
and the explicit constant-height gain calibration are derived here.
No target or normalized-tail closure is claimed.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
