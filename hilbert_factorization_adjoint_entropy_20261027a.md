# Hilbert-valued coefficient factors and the necessity of a complexity bound

Date: 2026-10-27. Author: `/root/viscosity_approximation`.
Status: auxiliary extension of FRA; author checked, independent review
requested. Its analytic conclusion uses the entropy regularization and
actual-law conventions in `finite_rank_nonlocal_adjoint_entropy_20261027a.md`.
It makes no assertion for arbitrary kernels without the stated factor
bound.

## HFA1. A dimension-free factor class

Let H be a real separable Hilbert space. Suppose the stable multiplier is

    k(t,x,v,w)=<b(t,x,v),c(w)>_H,
    ||b(t,x,v)||_H<=B,   ||c(w)||_H<=C,
    c(-w)=c(w),   lambda<=k<=Lambda.                       (HFA1.1)

The maps are strongly measurable, and the increment factor c is fixed
across physical variables. Write `R_H=B C`. The actual-law existence,
conservativity, initial moment, and drift conventions are exactly FRA1's.

Then FRA's full phase-spacetime occupation entropy estimate and its
physical-time-retaining projected uniform integrability hold with
constants depending on `R_H` in place of the separated-factor bound R.
There is no dependence on the dimension of H, including when it is
infinite-dimensional. In particular a single scalar amplitude and every
finite-rank kernel with bounded factors are covered.

FRA's countable representation is a special case: take

    b(z)=(sqrt(D_j) beta_j(z))_j,
    c(w)=(sqrt(D_j) kappa_j(w))_j.

Both Hilbert norms are at most `sqrt(R)`. This observation is only an
inclusion; no converse assertion about countable representations is
needed.

## HFA2. The entropy proof retains the entire vector

Use exactly FRA's auxiliary two-oblique convolution P_h. For the actual
forward phase law rho_t set

    p_h=P_h rho_t,
    q_h=P_h(b(t,.)rho_t),
    B_h=q_h/p_h.

The q integral is a Bochner integral in H. Positivity gives
`||B_h||_H<=B`, and the flowed effective multiplier is
`<B_h(z),c(w)>`, still in `[lambda,Lambda]`. Therefore the exact positive
commutator equation FRA3.4 is unchanged. At a physical velocity increment,

    |<B_h(z+(0,w))-B_h(z),c(w)>|^2
          <=C^2 ||B_h(z+(0,w))-B_h(z)||_H^2.             (HFA2.1)

Thus the adverse coefficient contribution in the logarithmic physical
entropy estimate is at most `C_0 C^2 Q_(D_0)(p_h,B_h)`, where Q is now
defined using the squared Hilbert norm.

The small-leg comparison FRA4.1 also holds for a Hilbert-valued label:
its proof uses only the triangle inequality followed by its quadratic
Young inequality. Its oscillation bound is now `2B`. Hence the density
error is at most

    C_1 C^2 B^2 epsilon^sigma H_(D_2)(p_h).

Choosing the slope ratio epsilon small in terms of `R_H`, lambda, and
sigma absorbs that term into the positive oblique Shannon dissipation.
No component count enters this choice.

Finally the exact two-solution identity is

    -partial_h integral ||q_h||_H^2/p_h
         =sum_i a_i Q_(D_i)(p_h,B_h),                    (HFA2.2)

and its nonnegative potential is at most `B^2` because the law has
mass one. For finite-dimensional H this is the sum of the scalar
identities. For general separable H, use an increasing sequence of
orthogonal finite-dimensional projections. Squared norms and the
associated nonnegative dissipation integrals increase to the full
ones, so Tonelli and monotone convergence prove the integrated
identity. The endpoint potential is bounded by B^2 throughout.

The physical coefficient error has prefactor C^2, while the auxiliary
potential is bounded by B^2. Their product is `R_H^2`. The remaining
physical entropy edges, moment bounds, logarithmic regularization,
and passage to the actual occupation measure are exactly FRA6--FRA7.
For the positive reference regularization choose one admitted vector
`b_0=b(z_0)`, whose pairing with c(w) retains ellipticity almost
everywhere in w; Fubini supplies such a representative if the original
bounds are given almost everywhere. Its norm is at most B. This keeps
all regularized vector and scalar multiplier bounds intact.

This proves the stated extension without requiring a scalar label for
each individual radial shell or an uncontrolled sum over Hilbert
coordinates.

## HFA3. Disjoint increment shells have a square-root factor bound

Let E_1,...,E_N be disjoint even increment sets, and let
`|beta_j(z)|<=1`. For

    k_N(z,w)=a_0+epsilon sum_(j=1)^N beta_j(z)1_(E_j)(w),
    0<epsilon<a_0,

the multiplier lies between `a_0-epsilon` and `a_0+epsilon`, independently
of N. A convenient finite-dimensional factorization is

    b(z)=(sqrt(a_0),sqrt(epsilon)beta_1(z),...,
                                 sqrt(epsilon)beta_N(z)),
    c(w)=(sqrt(a_0),sqrt(epsilon)1_(E_1)(w),...,
                                 sqrt(epsilon)1_(E_N)(w)).

Its norm product is at most

    R_H<=sqrt((a_0+epsilon N)(a_0+epsilon)).              (HFA3.1)

Thus the factor bound grows at most as sqrt(N), rather than the direct
sum of N separate amplitude bounds. This gives an explicit improved
parameter for the finite-shell proper class. It still diverges with
N, so it gives no cutoff-independent full-kernel estimate.

## HFA4. Stable comparability alone cannot bound this factor norm

The preceding square-root dependence is sharp in order for a concrete
family of admissible multipliers. Let `N=2^m` and let H_N be the Walsh
matrix with entries

    (H_N)_(i,j)=(-1)^(i dot j),   i,j in {0,1}^m.

Its rows are orthogonal, so all singular values are sqrt(N). Choose
N disjoint physical phase regions Z_i and N disjoint even increment
annuli E_j. Put

    k_N(z,w)=a_0+epsilon(H_N)_(i,j)
                 for z in Z_i, w in E_j,

and use the constant a_0 outside these rectangles. This is an
increment-even Borel kernel with the same fixed ellipticity pair
`a_0-epsilon,a_0+epsilon` for every N. The physical coefficients can
also be made smooth while retaining these exact values on smaller
disjoint phase regions.

Suppose it admits ANY Hilbert factorization satisfying (HFA1.1), with
norm product `R_H`. Restrict to one representative from each phase
region and each annulus, obtaining the N by N matrix

    A_N=a_0 J_N+epsilon H_N,

where J_N has all entries one. If A_N is the matrix of inner products
of vectors with norms at most B and C, its nuclear norm satisfies

    ||A_N||_*<=N B C=N R_H.                              (HFA4.1)

Indeed, write the matrix as U V^*, use
`||UV^*||_*<=||U||_F||V||_F`, and bound the two Frobenius norms by
`sqrt(N)B` and `sqrt(N)C`. This argument also applies to an
infinite-dimensional Hilbert factorization, by finite projections or
the same Hilbert--Schmidt inequality.

On the other hand the reverse triangle inequality for the nuclear
norm gives

    ||A_N||_*>=epsilon N sqrt(N)-a_0 N.

Consequently every such factorization obeys

    R_H>=epsilon sqrt(N)-a_0.                            (HFA4.2)

For almost-everywhere representations, choose the representatives on
the full-measure rectangles where all finitely many required pairings
hold. The lower bound is therefore not a point-representative artifact.

The kernels remain uniformly positive, bounded, and increment-even.
Thus those exact target hypotheses do not imply a structural Hilbert
factorization bound. FRA/HFA identify a genuine additional coefficient
condition; they do not convert the full target into a solved case by
renaming its coefficient family. The Walsh example is a norm obstruction,
not a counterexample to backward Holder regularity or to projected
occupation overlap.
