# One common kinetic kernel preserves a phase tag and exposes it at dense spatial foci

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new actual-law construction, author reconstructed;
independent audit requested. It does NOT supply a spatial tag in
physical-time occupation or a classical counterexample.

Exact dependencies:

* ODF, `trace_odd_shell_dense_focal_actual_law.md`,
  `26f0baa47e3f371b0808a1996816069b6e59013d`: exact finite Dyson
  signs, preinteraction shell symbols, and actual common-generator limit.
* CFU, `trace_cosine_shell_fourier_uniqueness.md`,
  `316e2ecae8f709b4aeb392beafb5d2961febe594`: the raw cosine law
  is well posed from every deterministic starting point.
* FPD, `trace_floquet_digits_pure_dense_endpoints.md`,
  `8350879cc0c1e6c8a60f0c1bdb0469baff87df56`, FPD2--3: the
  microscopic Floquet quotient and its Doeblin bound.
* FGC, `trace_fixed_gap_common_endpoint_carriers.md`,
  `7b035ac8d2e782fd063bed02d6cd797f69751171`: full-kernel smooth-test
  comparison and the endpoint common-carrier construction.

The new ingredient is a three-interaction word giving a uniform PHASE
bias through the focal resets. It allows two opposite raw laws to be
glued along actual phase-occupation carriers. This gluing changes the
kernel from the raw cosine kernel; it does not assert uniqueness of the
glued Borel martingale problem.

## PTD1. The actual construction and its precise scope

Fix d=1, 0<sigma<2, 0<lambda<Lambda, a finite horizon T, and a
countable prescribed set D={t_m} in (0,T). Set

    a0=(lambda+Lambda)/2, epsilon=(Lambda-lambda)/4.

Take a sufficiently large ODD integer B, put

    n_j=B^j, M_j=B^(j/(1+sigma)), tau_j=M_j^(-sigma),
    E_j={M_j^(-1)<|w|<2M_j^(-1)},

and use FGC's partition of j into infinite focus classes J_m with

    c_j(t)=tau_j-((t-t_m) mod tau_j),
    m_j(t)=n_j c_j(t)                         for j in J_m.

The two RAW coefficients are

    k_+(t,x,v,w)=a0+epsilon sum_j cos(n_j x+m_j(t)v)1_Ej(w),
    k_-(t,x,v,w)=a0-epsilon sum_j cos(n_j x+m_j(t)v)1_Ej(w).

They have well-posed actual laws Q_+ and Q_- from every earlier
deterministic phase point, with the original stable bounds. There are
disjoint Borel sets B_-,B_+ in time-phase space, each having zero
Lebesgue phase sections, such that every such raw law satisfies

    Q_+((t,X_t,V_t) in B_-)=1,
    Q_-((t,X_t,V_t) in B_+)=1                  for EVERY t>s. (PTD1.1)

Consequently the ONE Borel coefficient

    khat=1_(B_-) k_+ +1_(B_-^c) k_-                         (PTD1.2)

has both laws as actual conservative martingale solutions, even from
the same deterministic initial phase point. In their fair mixture the
branch bit is readable from (t,X_t,V_t) at every deterministic positive
age, hence in dt times law almost everywhere. At every prescribed t_m
after the start, the two spatial marginal laws also have disjoint null
carriers. They are therefore mutually singular there.

The last assertion is at the prescribed countable times; even when
D is dense, it does NOT assert spatial segregation in dt occupation.
Both the phase carriers and the glued coefficient are allowed to be
highly discontinuous. No common smooth classical sharp-field family,
vanishing original jump energy, or quantitative noisy-label rate is
constructed.

## PTD2. A three-interaction word preserves phase bias through a reset

Consider the one-band microscopic model with unit period,

    xi'=eta,
    k(u,xi,eta,z)=a0+epsilon cos(xi+c(u)eta)1_(1<|z|<2),
    c(u)=1-(u mod 1).

At integer times c is assigned its right value 1. Start xi Haar on
[0,2pi] and eta independently standard Gaussian. Write

    ell(a)=integral_(1<|z|<2)(1-cos(az)) |z|^(-1-sigma) dz,
    c_sigma=integral_R(1-cos z)|z|^(-1-sigma) dz.

For any N>=2 and 0<=r<1, inspect the endpoint PHASE mode

    cos(xi_(N+r)+(1-r)eta_(N+r)).

Its spatial frequency is 1. Every surviving Dyson word has odd length,
because its signed spatial shifts are all integers plus or minus 1
and must sum to 1. Initial spatial Haar kills every other word, and
the initial Gaussian characteristic is nonnegative. Thus every
surviving word has negative sign, exactly as in ODF.

Retain the word with chronological signs (-,+,+), and choose its
times in the fixed subwindows

    s1 in [N-7/4,N-3/2],
    s2 in [N-3/4,N-1/2],
    s3 in [N-1/4,N-1/8].

The corresponding focus integers are (N-1,N,N). The initial velocity
frequency is exactly

    (1-r)+(N+r)-[-(N-1)+N+N]=0.

Crucially, the three shell symbols are evaluated BEFORE their shifts.
Running the frequency recursion backward gives respectively

    ell(s1-N+1),  ell(1),  ell(N+1-s3).

Their arguments have magnitudes in [1/2,3/4], {1}, and [9/8,5/4].
Every factor is bounded below by a positive structural number. Before
s1 both frequencies are zero; during the remaining interval, of
length less than 3, the velocity frequency has magnitude at most 2.
The damping is therefore at least exp[-3 a0 c_sigma 2^sigma].

The integration box has volume 1/128. It follows that, with

    b3=(epsilon/2)^3 (1/128) exp[-3 a0 c_sigma 2^sigma]
          min_[1/2,3/4]ell *ell(1)*min_[9/8,5/4]ell >0,

one has the uniform bound

    E cos(xi_(N+r)+(1-r)eta_(N+r))<=-b3.                (PTD2.1)

This is a finite-band absolutely convergent Dyson argument. It uses
the preinteraction symbols and an actual zero initial frequency,
rather than supposing an invariant Fourier coefficient has a sign.

## PTD3. Uniform periodic bias and a smooth backward test

FPD's one-cycle chain on (xi,eta) modulo 2pi has invariant law pi_*
and Doeblin constant delta_*>0. For each r in [0,1), the observable

    g_r(xi,eta)=E_(0,xi,eta) cos(xi_r+(1-r)eta_r)

is well defined on that initial two-torus: an initial shift by
(2pi k,2pi l) changes its final phase by 2pi(k+l). It is bounded by
1. Convergence of the integer-cycle initial law in total variation,
applied to g_r, passes PTD2.1 to the periodic invariant law at phase r:

    pi_* g_r<=-b3                       uniformly in 0<=r<1. (PTD3.1)

Start instead at an arbitrary state at cycle phase r and run an
integer number L of cycles. The first partial interval reaches an
integer boundary, the next L-1 full cycles contract by Doeblin, and
the last partial interval has length r. Consequently its final phase
cosine mean differs from pi_* g_r by at most
2(1-delta_*)^(L-1), uniformly in the initial real state and r.

Choose a fixed L so this error is at most b3/4. The one-band backward
test U_r on this interval then has |U_r|<=1, initial value at most
-3b3/4, and uniformly bounded second phase derivatives C_L. The
derivative payment is exactly FGC2: finite-annulus interlacing over
a fixed time, a translation-invariant reference, uniformly bounded
derivatives of cos(xi+c eta) for c in [0,1], and bounded-perturbation
Duhamel. The number of clock resets on the interval is at most L+1;
the constants are uniform in r. At a reset the terminal observable
and its backward expectation remain fixed; only the coefficient
changes, so the backward test is continuous across it.

## PTD4. Transfer to the full infinite raw laws

In shell-j coordinates (n_j X,M_j V), time tau_j, every other coarse
shell has marks of magnitude at least Q=B^(1/(1+sigma)), and every
other fine shell has marks at most 2/Q. FGC3's centered-difference
argument gives, uniformly in r,

    |(A_full-A_one)U_r|
       <=C_sigma epsilon[C_L Q^(-(2-sigma))+Q^(-sigma)].

Increase the fixed odd B so its integral over L cycles is at most
b3/4. Conditional Dynkin, with phase localization removed by bounded
test/difference bounds, gives for EVERY deterministic t with
t-L tau_j>s,

    E_(Q_+)[cos(n_j X_t+m_j(t)V_t) | F_(t-L tau_j)]<=-b3/2. (PTD4.1)

The current clock phase may be arbitrary, including its right value
at a reset. The test in PTD3 was chosen for precisely that phase.
The same assertion with lower bound +b3/2 holds under Q_-, because
translation of xi by pi converts its one-band coefficient to the
positive-sign coefficient and reverses the terminal cosine. The
other-shell comparison is unchanged. Thus this is a genuine actual
conditional estimate, with all infinitely many other shells present.

## PTD5. One phase carrier works for all earlier starts

Choose a single subsequence j_l increasing sufficiently fast. Put
h_l=L tau_(j_l), and require

    n_(j_l) h_(l+1)<=2^(-l^2),
    M_(j_l) h_(l+1)^(1/sigma)<=2^(-l^2).                 (PTD5.1)

Fix t>s and discard the finite prefix with t-h_l<=s. Set

    Y_l=cos(n_(j_l) X_t+m_(j_l)(t)V_t),
    Z_l=cos(n_(j_l) X_(t-h_(l+1))
                          +m_(j_l)(t)V_(t-h_(l+1))),
    G_l=F_(t-h_l).

For any 0<beta<min(1,sigma), stable upper bounds imply

    E sup_(a<=u<=a+h)|V_u-V_a|^beta<=C h^(beta/sigma).

For completeness, truncate at velocity mark R: the probability of a
larger jump is at most C h R^(-sigma), while the small-jump martingale
has variance at most C h R^(2-sigma), giving the same maximal tail
bound by Chebyshev. Integrating min(1,C h R^(-sigma)) against the
beta-moment measure proves the estimate. It holds conditionally at a
deterministic initial time as well. A deterministic-point initial law
also has a finite beta moment of sup|V| on the whole fixed horizon.

Since |m_j(t)|<=M_j, PTD5.1 and X'=V give

    E|Z_l-Y_l|<=C[(n_(j_l) h_(l+1))^beta
                    +(M_(j_l) h_(l+1)^(1/sigma))^beta],

which is summable. The unconditional and G_l-conditional error sums
are therefore finite almost surely. Now Z_l is G_(l+1)-measurable,
and PTD4.1 applies to Y_l given G_l. The bounded martingale-difference
strong law, exactly as in FGC5, proves

    limsup_K K^(-1)sum_(l<=K)Y_l<=-b3/2       under Q_+,
    liminf_K K^(-1)sum_(l<=K)Y_l>= b3/2       under Q_- .   (PTD5.2)

Define B_- by the first limsup inequality along K=2^q and B_+ by
the second liminf inequality along K=2^q, using the SAME subsequence
for every t. These are disjoint Borel sets. For each fixed (t,v),
the functions x -> cos(n_(j_l)x+m_(j_l)(t)v) are distinct integer
spatial Fourier modes. Their averages have squared L2([0,2pi],H)
norm 1/(2K), independent of the phases. The dyadic averages tend to
zero for Lebesgue-almost every x. Fubini in v shows that each phase
section B_-(t),B_+(t) is Lebesgue-null.

This proves PTD1.1 for each deterministic starting point and every
deterministic later t. The carrier formula does not depend on the
initial point or starting time: removing a finite prefix changes no
average limit. Mixture extends the statement to every initial law,
without imposing its moment finiteness.

## PTD6. Actual common coefficient and dense spatial distinction

Under Q_+, membership in B_- has probability one for every t>s,
and under Q_- membership in the disjoint B_+ does. Fubini gives zero
expected time outside the respective carrier. The integrands in
the martingale problem for a compact smooth test therefore agree
almost everywhere along each law when its raw coefficient is
replaced by PTD1.2. Stable integrability of that test pays the
replacement. Both laws are thus actual solutions for ONE common
increment-even coefficient with the same fixed stable bounds.

FGC applied to Q_+ gives, at each assigned t_m, a spatial carrier
defined by a negative dyadic cosine-average limit bound. Applying
the same construction to Q_- gives the positive bound with the same
frequencies, since every n_j is odd. These carriers are disjoint and
Lebesgue-null. Thus the immutable phase tag is readable from position
at every prescribed t_m after the common starting time.

The fixed B may be increased to satisfy the independently audited
RSH row-window hypothesis, as in ERH. Gluing only selects the sign
of the same disjoint radial perturbations, so the row budget remains
2epsilon^2 log 2 before fixing the sufficient window length. Hence
the glued Borel coefficient can lie in that already proved CLASSICAL
Holder class too. Arbitrary martingale solutions and classical
solution-selected source laws are not interchangeable.

Nothing above controls a position-only decoder between the focal
times. Fresh velocity randomization changes its phase digit by
m_j(t) times the fresh velocity; the small focal visibility windows
remain the next interface. In particular this construction does not
satisfy LSP's all-time spatial-label conclusion, and it supplies no
failure of the exact classical estimate.
