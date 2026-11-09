# Root reconstruction of the finite-shell invariant input

Date: 2026-11-09 UTC. Auditor: `/root`.

Primary repository input:
`research/2026-10-28/AUDIT.md`, blob
`f86094a120c644f80c6bcbe84bd4f91f9aacf408`, Sections 6.2--6.3.
This is the finite invariant-measure premise used by RLO and STO.

Verdict: **CHECKED after a separate reconstruction of the microscopic
limit and the singularity selection.** The explicit finite-shell input
is no longer merely an uninspected premise of this window's STO review.
This does not enlarge RLO/STO to a common native classical field, nor
replace their separate actual-path and reset-limit arguments.

## 1. Finite processes and their invariant densities

On the circle of length 2pi, fix 0<sigma<2 and lambda<Lambda.
Put a=(lambda+Lambda)/2 and e=(Lambda-lambda)/2. For a finite list
of disjoint shells, the row is

    k_N(v,w)=a+e sum_(j<=N) 1_(1/n_j<=|w|<2/n_j) cos(n_j v).

Its additive part may be taken as a minus e on the finite union of
shells and a elsewhere. It still dominates lambda times the stable
measure. The remaining positive part has finite rate and smooth
acceptance probabilities. The usual interlacing construction therefore
gives a Feller strong Markov process. A fixed large-mark channel
projects to an independent Haar reset of positive rate. Compactness
gives an invariant probability; coupling at that reset and then using
the same continuation gives uniqueness.

For an invariant probability write m_N(k)=int exp(ikv)dmu_N. Testing
the generator gives exactly

    a c_sigma |k|^sigma m_N(k)
      +(e/2) sum_(j<=N) Q_(n_j)(k)
                      [m_N(k+n_j)+m_N(k-n_j)]=0,

where Q_n(k)=n^sigma Q(k/n) and
Q(xi)=int_(1<=|w|<2) (1-cos(xi w)) |w|^(-1-sigma)dw.
For a fixed finite list, all Q_(n_j)(k) are bounded uniformly in k.
Starting with |m_N|<=1, the equation gives decay |k|^(-sigma);
iteration gives every polynomial decay, because at sufficiently large
k the finitely many shifted frequencies are comparable with k.
Thus the invariant probability has a smooth density.

Trigonometric polynomials are a core for the additive stable generator,
by Fourier/Fejer approximation in its graph norm. The finite-rate
perturbation is bounded on continuous functions, so they remain a core.
Consequently annihilating the trigonometric generator tests identifies
an invariant probability, including for the microscopic one-shell law.

## 2. The two-scale limit with a fixed old list

Keep the old list fixed, add one new shell at n, and let n tend to
infinity through integers. Any subsequence of

    (v,nv mod 2pi)_# mu_(old+n)

has a further weak limit Pi on the product of two circles. For a fixed
Fourier frequency k, the new multiplier is

    n^sigma Q(k/n)=O(k^2 n^(sigma-2)) ->0.

The old finite coefficients are continuous. The invariant equation
therefore identifies the first marginal of Pi with mu_old.

Now test at k+l n for fixed integers k,l, with l nonzero, and divide
the Fourier equation by n^sigma. The old shell multipliers are bounded
and disappear. The constant stable multiplier tends to
c_sigma |l|^sigma. The new multiplier tends to Q(l), and the adjacent
moments converge to the (k,l+1) and (k,l-1) Fourier coefficients of Pi.
These are exactly the weak equations for the microscopic one-shell
generator acting in the second coordinate. The l=0 equation is its
identity on constants.

Disintegrate Pi over mu_old. Trigonometric density in the first
coordinate and a countable collection of second-coordinate tests show
that almost every conditional measure annihilates the microscopic
generator. Its unique invariant probability is pi, so

    Pi=mu_old tensor pi.

Every subsequential limit is the same, proving convergence of the
full sequence. There is no exchange of a varying old list with the
microscopic limit in this step.

For psi(theta)=-cos(theta), the l=1 stationary equation gives

    m=int psi dpi
     =e Q(1)/(2a c_sigma) [1+int cos(2theta)dpi] >0.

The final factor can vanish only for a probability carried on the
finite zero set of 1+cos(2theta). The smooth invariant density excludes
that case.

## 3. Diagonal selection and a genuinely singular limit

The two-scale convergence lets each new frequency be chosen large
enough to do two jobs. First, preserve finitely many previously chosen
smooth moments with any specified error. Second, make the new
psi_j=-cos(n_j v) have mean close to m and its products with all earlier
psi_i close to their old means times m.

Choose summable stage errors, for example much smaller than 2^(-j^2),
and include the first j ordinary Fourier tests among the preserved
ones. All Fourier moments then converge, so the invariant probabilities
have one weak limit mu. The errors can be arranged so that

    |mu(psi_j)-m|<=delta_j,
    |Cov_mu(psi_i,psi_j)|<=C delta_j  (i<j),
    sum_j j delta_j<infinity.

This follows by adding the selected error at stage j and the summable
future errors of its now-fixed tests. It does not require independence
of all microscopic coordinates.

For S_N=N^(-1)sum_(j<=N)psi_j, the diagonal variance terms are at most
N and the off-diagonal error sum is bounded. Together with the mean
errors this gives mu[(S_N-m)^2]<=C/N. Distinct frequencies are
orthogonal under Haar measure H, so H[S_N^2]=1/(2N).
Chebyshev and Borel--Cantelli along N=2^k give S_(2^k)->m
mu-almost surely and S_(2^k)->0 H-almost surely. Since m>0,
mu is carried by a Haar-null Borel set.

The frequency choices can also enforce geometric lacunarity. Then,
for bounded C2 tests,

    ||(L_infinity-L_N)phi||_infinity
       <=C ||phi''||_infinity sum_(j>N) n_j^(sigma-2) ->0.

The limiting test generator is a uniform limit of continuous functions.
This is the required input for RLO's separately audited joint
path-and-reset passage. The construction uses no assertion that a
weak limit of concentrating densities is automatically singular;
the moment selection above is what proves singularity.

## 4. External scope check

Jiang--Xu, *A counterexample to integral Aleksandrov--Bakelman--Pucci
estimates for a nonlocal operator*, arXiv:2610.16162v1,
https://arxiv.org/html/2610.16162v1 , supplies a separate smooth
nested-core construction. Its Theorem 1.1 rules out finite-Lp ABP
bounds for the unrestricted nonlocal row class; Proposition 3.1
contracts the square-root integral of periodic invariant densities.
Root checked that proposition, Lemma 3.4, and the periodic solvability
argument in Appendix A directly. That result corroborates the need
to avoid a generic nonlocal occupation-density shortcut. It is not
used to substitute different rows for the explicit shell sequence
audited here, and it does not refute backward Hölder regularity.

No kinetic spatial communication theorem follows from this audit.
