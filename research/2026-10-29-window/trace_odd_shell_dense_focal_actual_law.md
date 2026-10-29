# One explicit full kernel has non-Rajchman spatial laws at a dense set of times

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new actual-law theorem, author checked; independent reconstruction
requested. This is an endpoint regularity countertest, NOT a counterexample
to the exact classical Holder problem. No immutable spatial tag, positive-
time occupation singularity, or original nearbinary field is constructed.

The mechanism is the asynchronous radial/focal cascade proposed in
`trace_asynchronous_focal_riesz_reset.md` (AFR,
`2136d1e3f6be762e386b13ac6f3694229e5b332b`). AFR excludes one proposed
regular-envelope product realization. Here no product-density ansatz is
made: an exact signed Fourier-Duhamel expansion of the ACTUAL finite-shell
laws supplies endpoint information that survives one common-kernel limit.

## ODF1. Fixed parameters and theorem

Fix d=1, 0<sigma<2 and 0<lambda<Lambda. Let T>0 and let D={t_m:m>=1}
be any prescribed countable subset of (0,T). There is ONE deterministic
Borel multiplier k(t,x,v,w), even in w, with

    lambda<=k<=Lambda,

and an actual conservative kinetic law on [0,T] with X'=V, no continuous
velocity martingale part, zero symmetric-truncation velocity drift, and
jump compensator

    k(t,X_t,V_(t-),w)|w|^(-1-sigma)dw dt,                    (ODF1.1)

with the following properties. Its initial law is the fixed product of
uniform position on [0,2pi] and a standard centered Gaussian velocity.
For every t_m in D, the spatial marginal has a singular component of mass
at least c_*>0, where c_* depends only on sigma,lambda,Lambda. In fact its
characteristic function fails to tend to zero along a subsequence of one
fixed sequence of odd integer frequencies.

If D is dense in (0,T), the non-Rajchman times contain a dense G_delta
subset. This subset may, and in this construction does, have Lebesgue
measure zero; ODF8 gives a quantified upper bound on its Hausdorff dimension
using the inherited actual spacetime Fourier estimate.

The construction works at EVERY strict contrast lambda<Lambda, with these
parameters held fixed as the number of radial shells tends to infinity.
It does not say that the classical backward equation fails Holder
regularity. Singular forward endpoint measures are compatible with
backward Holder estimates, including known proper classes in this repo.

## ODF2. One common geometric-shell coefficient

Use the raw symmetric measure nu(dw)=|w|^(-1-sigma)dw and put

    c_sigma=integral_R (1-cos w)|w|^(-1-sigma)dw,
    a_0=(lambda+Lambda)/2,
    epsilon=(Lambda-lambda)/4>0.

The constant-coefficient generator a_0 L_0 has symbol
-a_0 c_sigma |eta|^sigma. Choose M_j=M_0 Q^j, with M_0>=2 and Q>=4.
Let n_j be the smallest ODD integer not less than M_j^(1+sigma). Then

    M_j^(1+sigma)<=n_j<=2 M_j^(1+sigma),
    T_j=M_j/n_j is between (1/2)M_j^(-sigma) and M_j^(-sigma). (ODF2.1)

The n_j are distinct and grow geometrically. Partition the positive
integers into pairwise disjoint infinite sets J_m. For example use their
2-adic valuations. For j in J_m, make t_m a reset time of a sawtooth clock

    c_j(t)=T_j-((t-t_m) mod T_j),
    m_j(t)=n_j c_j(t).                                      (ODF2.2)

Between resets m_j has slope -n_j and ranges from M_j down to zero. At a
reset choose the right-continuous value M_j. In the complete cycle just
before t_m,

    m_j(s)=n_j(t_m-s),  t_m-T_j<s<t_m.                       (ODF2.3)

Set E_j={M_j^(-1)<|w|<2M_j^(-1)} and define

    k_N(t,x,v,w)=a_0+
        epsilon sum_(j=1)^N cos(n_j x+m_j(t)v) 1_(E_j)(w),
    k(t,x,v,w)=a_0+
        epsilon sum_(j>=1) cos(n_j x+m_j(t)v) 1_(E_j)(w).     (ODF2.4)

The shells are disjoint, so the infinite formula has at most one nonzero
summand at each w!=0. Both finite and infinite multipliers lie strictly
inside [lambda,Lambda], are even in w, and are 2pi-periodic in x. They
retain literal physical position and velocity; a position torus is only
a convenient optional way to interpret their integer Fourier modes.

For finite N, take a translation-invariant Levy density equal to a_0 nu
outside the finite shell union and lambda nu inside it. The difference
between k_N nu and this reference is a bounded, positive, finite-rate
kernel. Finite proposal interlacing therefore constructs an actual
well-posed law from the prescribed initial product probability. No
kernel is allowed to depend on an external tag.

## ODF3. Exact finite-shell Fourier-Duhamel expansion

Let rho_N(t) be this actual phase probability. For integer n and real eta
write

    rhohat_N(t,n,eta)=E exp[-i(n X_t+eta V_t)].

The initial transform at integer n is

    rhohat_0(n,eta)=1_(n=0) psi(eta),  psi(eta)=exp(-eta^2/2)>=0. (ODF3.1)

The FREE kinetic forward semigroup satisfies

    (P_r mu)hat(n,eta)
       =exp[-a_0 c_sigma integral_0^r |eta+u n|^sigma du]
                                               muhat(n,eta+r n). (ODF3.2)

For the symmetric shell generator I_j put

    ell_j(eta)=integral_(E_j)(1-cos(eta w))nu(dw)>=0.

The j-th adjoint perturbation is exactly

    B_j(t)rho=epsilon I_j[cos(n_j x+m_j(t)v)rho],

so its Fourier action is

    (B_j(t)rho)hat(n,eta)
       =-(epsilon/2) ell_j(eta)
          sum_(zeta=+1,-1) rhohat(n-zeta n_j,eta-zeta m_j(t)). (ODF3.3)

In particular the shell symbol is evaluated at the PREINTERACTION backward
velocity frequency eta, before the cosine shifts it. It is not evaluated
at eta-zeta m_j(t).

For finite N, every B_j is a bounded operator on finite signed measures,
with norm at most 2epsilon nu(E_j). The ordinary bounded-perturbation
Duhamel series therefore converges absolutely in total variation on every
finite time interval. Iterating ODF3.2--3.3 is legitimate for the ACTUAL law,
not merely a formal first variation. Its absolute-series bound may depend
very badly on N; no uniform bound on that absolute series is used below.

Here is the complete backward frequency recursion for a word of length r.
Choose chronological source times 0<s_1<...<s_r<t, shell indices j_l<=N,
and signs zeta_l in {-1,1}. Put s_(r+1)=t, xi_(r+1)=n, eta_(r+1)=0.
For l=r,r-1,...,1 define

    eta_tilde_l=eta_(l+1)+(s_(l+1)-s_l)xi_(l+1),
    xi_l=xi_(l+1)-zeta_l n_(j_l),
    eta_l=eta_tilde_l-zeta_l m_(j_l)(s_l).                    (ODF3.4)

The word contributes

    (-epsilon/2)^r [product_l ell_(j_l)(eta_tilde_l)]
       exp(-A_word) 1_(xi_1=0) psi(eta_1+s_1 xi_1),          (ODF3.5)

integrated over its ordered time simplex, where

    A_word=a_0 c_sigma [
      sum_(l=1)^r integral_0^(s_(l+1)-s_l)
                    |eta_(l+1)+u xi_(l+1)|^sigma du
        +integral_0^(s_1)|eta_1+u xi_1|^sigma du]>=0.         (ODF3.6)

Every factor in ODF3.5 except the displayed sign (-1)^r is nonnegative.
The zero-source term vanishes at every nonzero integer output n.

The recursion also gives an exact resonance identity. Write
F_j(s)=s+c_j(s), the next reset/focus time of shell j at source time s.
For a nonzero word, xi_1=0 and hence n=sum_l zeta_l n_(j_l), while

    eta_initial=sum_l zeta_l n_(j_l)[t-F_(j_l)(s_l)].         (ODF3.7)

Thus the initial Gaussian factor sees a signed combination of focal
times; it does not depend on the source ages within their assigned cycles.
This identity exposes the unresolved higher-order physical-time resonance
problem, but no summability of all those resonances is asserted here.

## ODF4. Odd spatial frequencies force all orders to have the same sign

All n_j are odd. If the word in ODF3.5 survives its initial-position
factor, then

    n=sum_l zeta_l n_(j_l) implies n=r modulo 2.

Consequently all nonzero terms contributing to a fixed nonzero integer
spatial output n have sign (-1)^n. In particular

    rhohat_N(t,n,0)<=0 for n odd,
    rhohat_N(t,n,0)>=0 for n even and n!=0.                  (ODF4.1)

These numbers are real. For odd n, the full coefficient is bounded above
by ANY selected negative subcollection of its one-source contribution.
There is no perturbative remainder to absorb and no smallness requirement
on epsilon beyond the fixed positive-kernel bounds in ODF2.

This sign argument depends essentially on the nonnegative initial velocity
characteristic psi and on zero extra phases in the cosines. It should not
be asserted for an arbitrary initial velocity density or arbitrary phase
shifts. The initial probability used here has both required properties.

## ODF5. A uniform actual endpoint bias at every assigned focus

Fix j in J_m with T_j<=t_m, and N>=j. At output n=n_j, select the one-
source term j,zeta=+1 and only source times s in (t_m-T_j,t_m). By ODF2.3,

    eta_tilde=n_j(t_m-s),
    eta_initial=n_j(t_m-s)-m_j(s)=0.

The initial factor is psi(0)=1 and there is no pre-source damping. ODF4
therefore gives the NONLINEAR actual-law inequality

    rhohat_N(t_m,n_j,0)
      <=-(epsilon/2) integral_0^(T_j)
          ell_j(n_j r)
          exp[-a_0 c_sigma n_j^sigma r^(1+sigma)/(1+sigma)]dr. (ODF5.1)

Let

    ell(u)=integral_(1<|w|<2)(1-cos(u w))|w|^(-1-sigma)dw,
    d_j=M_j^(1+sigma)/n_j in [1/2,1].

Scaling w and then r=T_j u turns the positive integral in ODF5.1 into

    d_j integral_0^1 ell(u)
              exp[-a_0 c_sigma d_j u^(1+sigma)/(1+sigma)]du.

This is bounded below uniformly in j by

    (1/2) exp[-a_0 c_sigma/(1+sigma)] integral_0^1 ell(u)du>0.

Choose, for instance,

    c_*=min{1/4, (epsilon/4)exp[-a_0 c_sigma/(1+sigma)]
                                      integral_0^1 ell(u)du}. (ODF5.2)

Then for EVERY N>=j,

    E cos(n_j X_(t_m))=rhohat_N(t_m,n_j,0)<=-c_*.             (ODF5.3)

At fixed t_m, infinitely many j in J_m have T_j<=t_m. Their frequencies
tend to infinity. This is the required information to retain in one limit.

## ODF6. The actual infinite law has the specified common kernel

Uniform stable upper bounds and the fixed Gaussian initial velocity give
tightness of the velocities in the cadlag topology, by the usual small-
jump bracket/large-jump split and stopping-time increment bound. For any
0<beta<min(1,sigma),

    sup_N E sup_(t<=T)|V_t|^beta<infinity.

The physical positions satisfy X_t=X_0+integral_0^t V_s ds. Their suprema
and Lipschitz constants are tight, so retain them jointly in continuous-
path topology. These are the same elementary actual-law compactness
payments used in MRP and in this window's NSR/TNR realizations.

For a smooth compactly supported phase test phi, the centered Taylor
formula gives

    sup_(t,x,v)|[A-A_N]phi(t,x,v)|
       <=C epsilon ||D_v^2 phi||_infinity
                         M_(N+1)^(sigma-2) ->0.             (ODF6.1)

Indeed the omitted shells lie inside |w|<2/M_(N+1), and their multiplier
is bounded by epsilon. Here A includes the SAME physical transport and
the explicit infinite coefficient k in ODF2.4. No control barycenter or
tag-dependent limiting coefficient is substituted.

For each finite head the coefficient is continuous in (x,v) and in time
away from its finitely many reset times on [0,T]. The union of all reset
times of all shells is countable. ODF6.1 shows that A phi is a uniform
limit of the finite-head test generators. It is therefore jointly
continuous at every (t,x,v) whose time is outside that countable union.
It is bounded on the whole time-phase domain for this compact test.

Along a joint weak path limit, the integral of A phi passes by bounded
convergence after a Skorokhod realization: phase paths converge at their
continuity times, and the additional deterministic coefficient-discontinuity
times have Lebesgue measure zero. Uniform convergence ODF6.1 pays the
replacement of A_N by A. Use bounded past cylinder factors and a countable
smooth test core to pass the martingale identities. Standard localization
and the annular jump tests identify the resulting characteristics as
exactly ODF1.1. The small-jump bracket below delta is uniformly
O(delta^(2-sigma)), so no continuous velocity covariance is created.
The centered evenness gives zero symmetric-truncation drift.

The literal identity X'=V passes with the time integrals under cadlag
convergence. Thus any subsequential limit is an ACTUAL conservative law
for the one specified k. No uniqueness of that infinite martingale problem
is claimed or needed.

For every deterministic t, evaluation of the CONTINUOUS position path
passes to the limit. Therefore ODF5.3 survives for every j in J_m with
T_j<=t_m, simultaneously for the countably many m,j. If the spatial
marginal at t_m were absolutely continuous, the Riemann--Lebesgue lemma
would make these Fourier coefficients tend to zero. More quantitatively,
write its Lebesgue decomposition as rho dx+mu_s. The absolutely continuous
part has vanishing Fourier transform at infinity and
|Fourier(mu_s)|<=mu_s(R). ODF5.3 hence implies mu_s(R)>=c_*.
This proves ODF1 on actual real position, without discarding lift cells.

## ODF7. Dense G_delta singular endpoint times

Assume D is dense. For the obtained law the functions

    a_j(t)=E cos(n_j X_t)

are continuous, by continuity of X and bounded convergence. Define

    O_K=union_(j>=K){t in (0,T):a_j(t)<-c_*/2},
    G=intersection_(K>=1) O_K.                              (ODF7.1)

Every O_K is open and contains every t_m in D: that focus has arbitrarily
large assigned indices obeying the stronger bound -c_*. Thus each O_K is
dense. The Baire theorem makes G a dense G_delta set. At each t in G,
infinitely many spatial coefficients have magnitude at least c_*/2, so
the marginal is non-Rajchman and has a singular component of mass at least
c_*/2.

This is a category statement, not a positive-measure statement. Continuity
of the spatial path and of each individual Fourier coefficient gives no
uniform modulus in its frequency, so dense exceptional endpoint behavior
does not propagate to all physical times.

## ODF8. The displayed residual set is null, with a dimension bound

Here use the inherited independently audited actual-law estimate GFD4 in
`research/2026-10-28-continuation/general_closure_spacetime_fourier_decay.md`
(`efcc403996c11ec64ed7254e4ba93ea088fe686f`). For every smooth nonnegative
time cutoff g compactly supported after time zero, it gives a structural
epsilon_F>0 such that

    integral g(t)|E exp(i n X_t)|^2dt<=C_g |n|^(-epsilon_F).  (ODF8.1)

Since n_j grows geometrically, the sum of these bounds is finite. Tonelli
then implies a_j(t)->0 for almost every t on each positive interior time
interval. A countable exhaustion shows that G in ODF7.1 has measure zero.

There is also an elementary Hausdorff-dimension refinement. The moment
bound in ODF6 gives, for any fixed 0<beta<min(1,sigma),

    |a_j(t)-a_j(s)|
       <=C E min(1,n_j|t-s|sup_(r<=T)|V_r|)
       <=C(n_j|t-s|)^beta.                                 (ODF8.2)

Thus a point where a_j<-c_*/2 has a neighborhood of radius c_0/n_j on
which |a_j|>=c_*/4, with c_0 independent of j. On a compact interval
J inside (0,T), choose g=1 on a slightly larger compact interval. A maximal
c_0/n_j-separated subset of {t in J:a_j(t)<-c_*/2} has at most
C_J n_j^(1-epsilon_F) points: its disjoint smaller neighborhoods lie in
the set |a_j|>=c_*/4, whose measure is bounded by ODF8.1. Enlarging the
neighborhoods covers the entire threshold set.

For every s>1-epsilon_F the sum of the s-th powers of their diameters is
finite, because n_j grows geometrically. The elementary limsup covering
criterion therefore gives

    dim_H(G)<=max(0,1-epsilon_F)<1.                          (ODF8.3)

One may decrease epsilon_F if needed to keep it below one. A countable
exhaustion of (0,T) removes the compact J restriction. This bounds the
particular residual set G constructed above; it makes NO assertion that
all non-AC endpoint times of the law lie in G.

## ODF9. Exact remaining counterexample obligations

The old endpoint-focusing construction needed a new incoming-law argument
at every hierarchical restart. ODF avoids that interface for this specific
cosine-shell architecture: all clocks and one kernel are fixed at the
outset, actual finite laws are used, all interaction orders preserve the
relevant sign, and smooth-test generator convergence identifies the same
infinite coefficient. Dense endpoint singularity is therefore an actual
result here, not an inference from a finite focus list.

What remains is substantial. The spatial Fourier bias is concentrated
near resonant times; ODF8 proves that the nonvanishing bias along the
chosen frequency sequence cannot persist on a positive-measure time set.
A putative target counterexample would need a different collective
statistic or a genuinely controlled higher-order resonance mechanism that
retains a spatial tag in physical-time occupation, together with the
original classical sharp-family/vanishing-energy interface. Neither is
supplied by a non-Rajchman endpoint measure, even at a dense G_delta set
of times. The exact Holder target remains unresolved.
