# A well-posed kinetic shell cascade with purely singular spatial endpoints

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new actual-law construction, author checked; independent
reconstruction requested. The exact classical Holder target remains
unresolved. This note proves endpoint singularity, not an occupation
classifier or a classical failure.

Dependencies, read and used at their precise interfaces:

* `trace_odd_shell_dense_focal_actual_law.md` (ODF),
  `26f0baa47e3f371b0808a1996816069b6e59013d`: the exact all-order sign and
  one-shell endpoint bias, and the actual common-kernel limit argument.
* `trace_cosine_shell_fourier_uniqueness.md` (CFU),
  `316e2ecae8f709b4aeb392beafb5d2961febe594`: characteristic-function
  contraction and actual path-law uniqueness.

The new mechanism is a literal microscopic Floquet chain. Its uniform
mixing makes a sufficiently fine new focal digit independent of every
fixed old spatial test at its assigned endpoint. This is not an assumption
that actual densities have a Riesz-product form.

## FPD1. The theorem and its fixed parameters

Fix d=1, 0<sigma<2, and 0<lambda<Lambda. Fix T>0 and any countable set
D={t_m:m>=1} of distinct positive times less than T. There is one Borel
increment-even kernel with the SAME fixed stable bounds lambda,Lambda,
whose kinetic martingale problem is well posed, such that its actual law
from

    X_0 uniform on [0,2pi], V_0 standard Gaussian, independently,

has a PURELY SINGULAR spatial marginal at every t_m. If D is dense, the
set of purely singular spatial endpoint times is a dense G_delta.

No assertion is made that this residual time set has positive Lebesgue
measure. In particular this theorem does not construct a nontrivial
immutable tag I=chi(t,X_t) in physical-time occupation. The same initial
law and one common coefficient are used throughout; no entrance-law
selection is restarted at a focus.

Set a_0=(lambda+Lambda)/2 and epsilon=(Lambda-lambda)/4, as in ODF.
All amplitudes below keep these parameters fixed.

## FPD2. The one-band microscopic cycle is a genuine two-torus chain

Consider the actual kinetic process on one microscopic time cycle 0<=u<1,

    d xi_u=eta_u du,
    jump multiplier a_0+epsilon cos(xi+(1-u)eta)
                                      1_(1<|z|<2)(z).       (FPD2.1)

Outside the displayed annulus its multiplier is a_0. Repeat this cycle
at every integer, resetting 1-u to one. Finite proposal interlacing
constructs it uniquely.

Its ONE-CYCLE transition descends to a Markov kernel P on the two-torus.
Indeed, replacing a starting representative by

    (xi_0+2pi k,eta_0+2pi l)

and using the same actual jumps changes its path during that cycle by

    (2pi k+2pi l u,2pi l).

The focal argument xi+(1-u)eta changes by the constant 2pi(k+l), so
the coefficient and accepted jumps are unchanged. At the endpoint the
phase difference is (2pi(k+l),2pi l), an integer torus shift. Thus P
is well defined on equivalence classes. This quotient assertion is made
only at integer cycle endpoints; the raw fractional-time pair need not
be separately periodic in eta.

There is a structural delta_*>0 such that

    P(z,.)>=delta_* H_2(.) for every torus state z,           (FPD2.2)

where H_2 is normalized Haar probability. To see this, use the
translation-invariant reference multiplier a_0-epsilon on the unit
annulus and a_0 outside it. The remaining positive intensity is
epsilon(1+cos(focal argument))nu on that annulus, dominated by finite
proposal rate 2epsilon nu{1<|z|<2}. No such proposal occurs during a
unit cycle with a fixed positive probability. On that event the process
is the additive reference kinetic process.

The reference contains an independent (a_0-epsilon)-stable velocity
component. Its integrated phase increment at time one has a continuous
strictly positive density, and hence its periodization has a positive
minimum on the two-torus. For completeness, smoothness follows from
the Fourier lower bound

    integral_0^1 |eta+r xi|^sigma dr>=c(|xi|^2+|eta|^2)^(sigma/2).

Full support follows by prescribing two nonzero jumps in separated time
windows, suppressing other jumps above a small cutoff, and controlling
the small-jump martingale. The linear map from the two marks to final
position and velocity has nonzero determinant. A continuous density with
full support has an open dense positivity set; splitting the interval
into two equal independent parts and convolving their transported densities
makes it strictly positive at every point. Additional independent
reference noise preserves the positive torus minimum. The no-proposal
event proves FPD2.2.

Doeblin contraction now supplies a unique invariant probability pi_* and

    sup_z TV(P^L(z,.),pi_*)<=(1-delta_*)^L.                  (FPD2.3)

This uses only one fixed microscopic cycle and has no dependence on the
number or locations of physical shells in the later construction.

## FPD3. The invariant microscopic cosine mean is strictly negative

Let

    m_*=integral cos(xi) pi_*(d xi,d eta).

Start the microscopic process with xi uniform on [0,2pi] and an
independent Gaussian eta. At every positive integer L, the one-shell
version of ODF3--5 applies with n=M=T_cycle=1. The initial velocity
characteristic is nonnegative. Every term contributing to the odd
spatial frequency one has negative sign, and the source times in the
last complete cycle give

    E cos(xi_L)<=-b_*,
    b_*=(epsilon/2) integral_0^1 ell(r)
          exp[-a_0 c_sigma r^(1+sigma)/(1+sigma)]dr>0,
    ell(r)=integral_(1<|z|<2)(1-cos(r z))|z|^(-1-sigma)dz.   (FPD3.1)

This is an exact actual-law bound, not a small-epsilon approximation.
The projected initial pair is a legitimate probability on the two-torus,
so FPD2.3 sends its integer-time laws to pi_*. Therefore

    -1<=m_*<=-b_*<0.                                      (FPD3.2)

The same single pi_* and m_* will be used at every physical scale.

## FPD4. Add one very fine shell and mix its digit at a chosen focus

Fix a finite old head with shell indices 1,...,j-1. Choose a new positive
ODD integer n, put

    M=n^(1/(1+sigma)),  tau=M^(-sigma),  n tau=M,

and take M>4 max_(i<j) M_i. Assign a target time t_*>0. Its new clock
has period tau and resets at t_*, and its coefficient on the disjoint
shell {1/M<|w|<2/M} is

    a_0+epsilon cos(n x+n c(t)v).                          (FPD4.1)

Let P_new be the actual finite-head-plus-new-shell law, with the original
fixed initial probability. Denote Y_new=cos(n X_(t_*)).

For a fixed positive integer L with L tau<t_*, condition on the original
past at a=t_*-L tau. Couple the future with the process retaining only
the new shell perturbation and the a_0 baseline, from the SAME actual
state at a. The old perturbation lives on finitely many finite-intensity
annuli. A common finite upper proposal construction gives coupling failure
probability at most

    C_old L tau,  C_old=2epsilon sum_(i<j)nu(E_i).            (FPD4.2)

For example take multiplier a_0-epsilon on the union of old shells as
the common reference there, and use common proposals of density
2epsilon nu with the respective acceptances. Until the first such
proposal both coupled paths agree. The new-shell proposals and all
other original noise are retained, so no future survival conditioning
is used.

The new-only process, rescaled by

    xi=n X, eta=M V, u=(t-a)/tau,

is EXACTLY FPD2 for L complete cycles: n tau=M and tau M^sigma=1.
At the right endpoint its integer-cycle phase law is within
(1-delta_*)^L of pi_*, uniformly over the conditioned initial state.
Consequently

    |E[Y_new | F_a]-m_*|
           <=C[(1-delta_*)^L+C_old L tau]                 (FPD4.3)

under the original new law, with a universal numerical C.

Let G be a fixed bounded Lipschitz function of REAL position, for example
G(x)=cos(n_i x) for an old frequency. The stable upper bound and the fixed
initial law supply a uniform finite beta moment of sup|V| for any
0<beta<min(1,sigma). Thus

    E|G(X_(t_*))-G(X_a)|
              <=C_G (L tau)^beta ->0.                    (FPD4.4)

Using G(X_a) in FPD4.3 and then FPD4.4 at both occurrences gives

    |E[G(X_(t_*))Y_new]-m_* E[G(X_(t_*))]|
       <=C_G (L tau)^beta
           +C||G||_infinity[(1-delta_*)^L+C_old L tau].    (FPD4.5)

It holds with G=1 as well. First choose L large, and then choose the
new odd n arbitrarily large. The right side becomes as small as desired
for any fixed finite collection of old tests. The incoming microscopic
law need not have a density or be independent of the old state; the
conditional uniform mixing estimate paid that issue explicitly.

## FPD5. Arbitrarily fine additions preserve any fixed finite old tests

As the new odd n tends to infinity with the old head fixed, P_new converges
weakly on real kinetic path space to the old finite-head law. Indeed the
smooth-test generator difference is bounded by

    C epsilon ||D_v^2 phi||_infinity M^(sigma-2)->0.

Stable upper bounds give uniform actual-path tightness. The fixed old
test generator is continuous in phase and in time away from its finitely
many reset times on each fixed horizon. The vanishing generator difference
therefore passes martingale identities to the OLD problem in any weak
limit. The old finite-proposal problem is well posed. Thus every limit
is the old law. This argument is uniform over the new clock offset;
the offset can also simply be fixed at its assigned target t_*.

In particular, for every fixed finite list of deterministic times and
bounded continuous functions of the real positions at those times,
their expectations can be preserved to any prescribed accuracy by
choosing n large. Continuous position evaluation passes at every time;
one does not evaluate a discontinuous old coefficient along a weak
limit without the preceding generator argument.

## FPD6. Recursive choice of one infinite common kernel

Choose an assignment j->m(j) in which every positive integer m occurs
infinitely often. Let delta_j=2^(-j). Build the odd n_j successively,
always taking M_j=n_j^(1/(1+sigma))>4 M_(j-1), and give shell j its
clock of period tau_j=M_j^(-sigma) with reset at t_(m(j)). Write P_j
for the actual j-shell law from the same initial product.

At stage j impose the following FINITELY many requirements.

1. At the new assigned time t=t_(m(j)),

       |E_(P_j) cos(n_j X_t)-m_*|<=delta_j.

2. For each i<j with m(i)=m(j), at that same time,

       |E_(P_j)[cos(n_i X_t)cos(n_j X_t)]
                   -m_* E_(P_j)cos(n_i X_t)|<=delta_j.

3. Preserve, to accuracy delta_j relative to P_(j-1), every old mean
   E cos(n_i X_(t_(m(i)))) and every old pair moment
   E[cos(n_i X_(t_m))cos(n_l X_(t_m))] with i<l<j and m(i)=m(l)=m.

FPD4 supplies the first two after first fixing a sufficiently large L
and then enlarging n_j. FPD5 supplies the third, simultaneously. Hence
an odd n_j satisfying all requirements exists, however large it is
already required to be by the disjoint-shell condition. This defines
one recursive list of frequencies, without changing lambda,Lambda or
epsilon as j increases.

Set the infinite kernel by the same disjoint-shell formula ODF2.4 with
these chosen data. ODF6's uniform generator-tail argument is unchanged:
the omitted shells lie below 2/M_(N+1). Every individual phase is
continuous except at its countable deterministic reset times. CFU's
contraction uses only disjointness, positivity of the shell symbols,
and epsilon<a_0. It therefore applies verbatim to this more separated
frequency list and makes the infinite actual law unique. Denote it P.
The whole sequence P_j converges to P, and all the fixed finite moments
above pass to it.

## FPD7. Summable covariance errors force pure endpoint singularity

Fix m, and enumerate its assigned indices j_1<j_2<... . Put

    Y_l=cos(n_(j_l) X_(t_m)).

The accumulated later preservation error after stage j is at most
sum_(k>j)delta_k=delta_j. Thus

    |E_P cos(n_j X_(t_(m(j))))-m_*|<=2delta_j.               (FPD7.1)

For i<j assigned to the same m, the stage-j pair estimate and subsequent
preservation of both the pair and the old mean imply

    |E_P[cos(n_i X_(t_m))cos(n_j X_(t_m))]
                       -m_* E_P cos(n_i X_(t_m))|
                  <=3delta_j.

Combining with FPD7.1 gives

    |Cov_P(cos(n_i X_(t_m)),cos(n_j X_(t_m)))|<=5delta_j.    (FPD7.2)

All diagonal variances are at most one. Since
sum_r r 2^(-j_r)<=sum_j j 2^(-j)<infinity, it follows that

    E_P |(1/K)sum_(l=1)^K Y_l-m_*|^2<=C/K.                 (FPD7.3)

On the dyadic subsequence K=2^q, Chebyshev and Borel--Cantelli prove

    (1/2^q)sum_(l=1)^(2^q) cos(n_(j_l)X_(t_m))->m_*<0
                                                   P-almost surely. (FPD7.4)

Under uniform Lebesgue measure on [0,2pi], the distinct positive integer
cosines are orthogonal, with squared norm one half. Their average at K
has squared L2 norm 1/(2K). The same dyadic Borel--Cantelli argument gives
limit zero for Lebesgue-almost every x. By periodicity this is true for
Lebesgue-almost every real x.

Therefore the Borel set

    A_m={x: lim_(q->infinity) (1/2^q)sum_(l=1)^(2^q)
                                  cos(n_(j_l)x)=m_*}

has Lebesgue measure zero and satisfies P(X_(t_m) in A_m)=1. This is
PURE singularity of the actual real spatial marginal. Independence of
the digits was not assumed; the proved summable covariance errors are
exactly what the argument uses.

## FPD8. The purely singular endpoint times form a residual set

Suppose D is dense. The actual curve t->Law(X_t) is weakly continuous.
For k>=2 let U_k be the following open set of probability measures on R:

    U_k=union {mu: mu(U)>1-1/k},

where the union is over finite unions U of rational-endpoint open
intervals with Lebesgue measure less than 1/k. Each set in the union
is weakly open by the open-set Portmanteau inequality.

A probability is purely singular with respect to Lebesgue measure if
and only if it belongs to intersection_(k>=2) U_k. In one direction,
take a compact part of its null carrier with mass greater than 1-1/k
and cover it by such a finite rational open union. In the other, a
nonzero absolutely continuous part has uniformly small mass on sets
whose Lebesgue measure tends to zero; it prevents mu(U)>1-1/k for all
large k.

The preimage of every U_k under the continuous marginal curve is open
and contains D, hence is dense. Their intersection is precisely the
set of purely singular spatial endpoint times. It is a dense G_delta.

This last residual set need NOT equal ODF's explicit non-Rajchman set.
The latter is null by GFD4, but a purely singular measure can be Rajchman.
No Lebesgue-measure conclusion about the entire pure-singularity-time
set follows from that Fourier estimate. Its measure remains uncomputed
in this construction.

## FPD9. What the construction resolves and what it leaves open

This realizes incompatible microscopic focal cycles under one explicit
form of full-mark kernel and one well-posed actual law. The phases of
different shells are never required to close jointly. A uniform one-band
Floquet argument is used only while adding a much finer shell, on a
short physical interval where the old finite proposal rate is negligible.
Later additions preserve the finite endpoint tests by actual weak-law
convergence. All common-kernel and incoming-law interfaces are paid.

The result is still an endpoint countertest. Purely singular endpoints at
a countable dense, or even residual, set of times do not produce singular
spacetime occupation or an immutable spatial classifier. The measures of
the relevant time sets, and any original classical sharp-field/vanishing-
jump-energy realization, remain unproved. In particular no sequence of
classical solutions with fixed d,sigma,lambda,Lambda violating every
positive Holder exponent has been obtained.
