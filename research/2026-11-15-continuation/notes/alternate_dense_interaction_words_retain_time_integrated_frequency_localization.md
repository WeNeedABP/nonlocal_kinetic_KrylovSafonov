# Every fixed dense interaction word retains a time-integrated frequency gain

Date: 2026-11-15 UTC. Author: `/root/independent_route`.
Abbreviation: **DWG**, version 1.
Status: exact all-order word geometry and row-mass bound; independent
audit requested. The required common prefix-weight estimate is still open.
This is not an all-order occupation theorem or a target resolution.

## 1. Same actual row and expansion as DBI

Retain DBI's exact setting: T_x^d, unwrapped V in R^d, global X'=V,
full isotropic stable symbol |eta|^sigma, and the ONE row

    q_epsilon(t,x,v,w)=a_0+epsilon sum_j 1_(B_j)(w)
                         cos[n_j.x+(zeta_j-t n_j).v],

where the finitely many even B_j are pairwise disjoint and their union
has finite stable intensity, n_j are integer vectors, zeta_j are real
vectors, and |epsilon|<a_0. Let the initial phase measure have TV at
most M. Define

    A_j(eta)=int_(B_j)[1-cos(eta.w)]nu_sigma(dw),
    sum_j A_j(eta)<=|eta|^sigma.                    (DWG1)

The source DBI note is
`alternate_dense_multifocal_first_interaction_spatial_occupation.md`,
blob `86a4a52b2e9c1593a8ba66c8ffcd3922d463cb38`, with audit
`8427c4bee9f1f0663cd2de285604a16d6e3b8fc3`.
The present calculation resolves its intermediate-frequency geometric
issue for each fixed word. It does not discard the mark prefactors.

Write the actual characteristic function expansion as

    R_epsilon(t;n,0)=sum_(K>=0) epsilon^K R_K(t;n,0).

Thus R_K is the Taylor COEFFICIENT, not the Kth derivative (the latter
has the additional K! factor). For each fixed finite family the usual
bounded-perturbation expansion is valid. The order-independent Fourier
bound in Section 4 also gives a geometric majorant for |epsilon|<a_0.

## 2. Exact backward-age word formula

Fix a word (j_1,e_1),...,(j_K,e_K), with e_l in {+1,-1}. Index jumps
from the observation time backwards, and let

    0=tau_0<tau_1<...<tau_K<t,
    tau_(K+1)=t.

The corresponding physical jump times are t-tau_l. Define prefixes

    S_j=sum_(l<=j)e_l n_(j_l),
    Z_j=sum_(l<=j)e_l zeta_(j_l),
    N_j=n+S_j,              S_0=Z_0=0.

On the free interval of backward ages b in [tau_j,tau_(j+1)], the
literal velocity Fourier argument is

    eta_j(b)=b N_j+Z_j-t S_j.                      (DWG2)

Indeed a jump at physical time t-tau adds e n_j to spatial frequency
and e[zeta_j-(t-tau)n_j] to velocity frequency. This updates DWG2
exactly. At age t the velocity argument is t n+Z_K, independent of the
jump ages. Consequently

    R_K(t;n,0)=(-1)^K sum_words
       int_(0<tau_1<...<tau_K<t)
          P_word(t,n,tau) exp[-a_0 J_word(t,n,tau)]
          muhat_0(N_K,t n+Z_K) d tau,             (DWG3)

    P_word=2^(-K) prod_(l=1)^K
                           A_(j_l)(eta_(l-1)(tau_l)),
    J_word=sum_(j=0)^K int_(tau_j)^(tau_(j+1))
                                      |eta_j(b)|^sigma db.

The mark symbol is evaluated BEFORE each backward frequency shift,
i.e. at the output of the actual-law adjoint interaction. This is the
same orientation as DBI3. No frozen law or independent residual path
has been inserted.

## 3. One fixed free interval works uniformly in observation time

Fix h>0, a word, and its ages tau_1,...,tau_K, with tau_K<2h. The
admissible observation-time interval is

    I_tau=[max(h,tau_K),2h],

with the immaterial equality t=tau_K understood by continuity. Put

    l=h/(K+1).

There is an index j and a FIXED subinterval [b_0,b_0+l] inside its free
interval for EVERY t in I_tau. To see this, first inspect the K fixed
gaps [tau_j,tau_(j+1)] for j<K. If one has length at least l, use its
first l units. Otherwise tau_K<Kl, so the last interval [tau_K,t]
has length greater than l for every t>=h. In that case use
[tau_K,tau_K+l]. The chosen j,b_0 depend on the ages but not on t or n.

The affine norm inequality on that subinterval gives

    J_word>=c_sigma[
       l^(1+sigma)|n+S_j|^sigma
       +l |Z_j+b_0(n+S_j)-t S_j|^sigma].          (DWG4)

For completeness, rescale b=b_0+l u. The integral on u in [0,1] is
a continuous norm-power on the finite-dimensional pair of constant
and slope coefficients; it vanishes only when both vanish. Equivalence
with their Euclidean norm yields DWG4, for every sigma>0, including
sigma<1 when no convexity assertion is available.

Now let N<=|n|<2N, N>=1. If |S_j|>=N/2, projection on the line of
S_j and integration over all real t give, for any kappa>0,

    int_(I_tau) exp[-kappa J_word]dt
       <=[C_(sigma,kappa) l^(-1/sigma)/N]
            exp[-c kappa l^(1+sigma)|n+S_j|^sigma]. (DWG5)

If |S_j|<N/2, then |n+S_j|>=N/2. Keep half of its exponential for
localization and use the other half to absorb N. This gives instead
the bound

    [C_(sigma,kappa) h l^(-(1+sigma)/sigma)/N]
            exp[-c kappa l^(1+sigma)|n+S_j|^sigma].

Thus BOTH cases imply

    int_(I_tau) exp[-kappa J_word]dt
       <=[C_(d,sigma,kappa,h)(K+1)^((1+sigma)/sigma)/N]
            exp[-c kappa l^(1+sigma)|n+S_j|^sigma]. (DWG6)

Because S_j is an integer vector, the remaining lattice sum is merely
a translated one. The usual radial comparison with a Euclidean integral
gives

    sum_(n in Z^d) exp[-c kappa l^(1+sigma)|n+S_j|^sigma]
       <=C_(d,sigma,kappa,h)(K+1)^[d(1+sigma)/sigma].

Combining these estimates proves the all-order geometric bound

    int_(I_tau) sum_(N<=|n|<2N)
                    exp[-kappa J_word(t,n,tau)]dt
       <=[C_(d,sigma,kappa,h)/N]
                    (K+1)^[(d+1)(1+sigma)/sigma]. (DWG7)

It is uniform in the entire word, all its frequencies/foci, and every
ordered list of ages. Only a polynomial in the word length is lost.
For K=0 the same proof uses the single free interval [0,t].

This is the useful correction to a naive intermediate-frequency
objection: if the intermediate spatial frequency is small, its prefix
shift must nearly cancel the observed n. That same large prefix shift
then supplies the physical-time oscillation in DWG2. One cannot make
both mechanisms disappear for a fixed word and fixed ages.

## 4. Exact row-mass control does not yet permit the word summation

There is also a uniform POINTWISE bound on the whole positive order-K
weight. For any c>0 and every fixed output t,n,

    sum_words int P_word exp[-c J_word]d tau<=c^(-K). (DWG8)

This follows by induction from the first backward jump. Assume the
remaining K-1 coefficient, with arbitrary shifted output frequencies,
is bounded by c^(-(K-1)). Summing the two signs and all j at the first
jump replaces its prefactor by sum_j A_j<=|eta|^sigma. The integral
along its preceding free characteristic is at most

    int_0^t |eta(r)|^sigma
       exp[-c int_r^t |eta(u)|^sigma du]dr<=1/c.

The K=0 bound is one. This proof needs no explosion or Markov-selection
claim about an auxiliary frequency process. In particular

    |R_K(t;n,0)|<=M a_0^(-K),

and the Fourier series in epsilon has a common geometric majorant
when |epsilon|<a_0.

However, DWG7 concerns exp[-kappa J] at a fixed word and fixed ages,
whereas DWG8 sums weights P_word that DEPEND on the same n and t.
These two bounds cannot simply be multiplied. A weight can concentrate
where its own word's damping is small. DBI's first-order argument
avoids that problem by its common dyadic mark budget beta_j(N), which
is independent of the observed n and t on the relevant block. At
higher order, the next mark argument contains the preceding S_j,Z_j;
its budget changes with the prefix and observation time.

The concrete remaining obligation is therefore a common weighted
prefix/Schur estimate that retains DWG1 while summing DWG3 against the
localized lattice and time factor in DWG6. A phase-TV substitution is
not available: DTV, `alternate_native_adjoint_variations_lose_uniform_phase_total_variation.md`,
blob `929bf1a3ca6000c6c98ac4f512287e6cc852eeba`, exhibits an actual
first native coefficient with phase-TV growing like sqrt(mark count).

No bound for the full sum of occupation densities is claimed here.
The positive result is exactly DWG7 plus DWG8 and their explicit,
still-unresolved common-weight interface.
