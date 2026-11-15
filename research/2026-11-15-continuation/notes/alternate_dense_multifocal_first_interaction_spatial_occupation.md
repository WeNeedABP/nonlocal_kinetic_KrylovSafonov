# Dense multifocal modes: the first interaction has a uniform spatial occupation bound

Date: 2026-11-15 UTC. Author: `/root/independent_route`.
Abbreviation: **DBI**, version 1.
Status: proved first-variation calculation; independent audit requested.
There is no all-order current, total-variation, or target conclusion.

## 1. Purpose and exact scope

The common-row architecture under investigation assigns different
outgoing phases to different simultaneously active mark bands. It has
essential separate velocity dependence and can have unbounded mark
complexity. WFC already gives a Wiener-data bound for this family,
but does not cover arbitrary bounded terminal classifiers. SCH closes
the bounded-copy sparse spatial spectrum; the present calculation
allows arbitrarily dense spatial frequencies and does not invoke SCH.

The elementary potential problem is that many dense modes might each
write an order-one spatial carrier at their own focal time. The first
adjoint interaction cannot do this: modes that use the same effective
mark scale share its finite activity budget. The following exact
estimate makes that statement quantitative. Higher interactions are
not replaced by the first one.

Work on T_x^d=(R/2pi Z)^d and unwrapped R_v^d, with the GLOBAL transport
dX=V dt. Normalize the isotropic stable measure so that

    int [1-cos(eta dot w)] nu_sigma(dw)=|eta|^sigma,
    0<sigma<2.

Fix a_0>0. Let B_j be finitely many pairwise disjoint even mark sets
whose union has finite nu_sigma measure, and take arbitrary
n_j in Z^d and zeta_j in R^d. Consider the ONE row

    q_epsilon(t,x,v,w)=a_0+epsilon sum_j 1_(B_j)(w)
              cos[n_j dot x+(zeta_j-t n_j) dot v],       (DBI1)

with |epsilon|<a_0. All other marks retain the full constant row a_0.
Let mu_0 be any finite phase measure, of total variation at most M.
For positive initial measures this is an ordinary initial probability
law after normalization. Write the first derivative at epsilon=0 of
its actual spatial marginal as nu_t^(1). For each fixed finite family
this derivative is a finite signed measure by bounded-perturbation
Duhamel calculus, since the marked part has finite total rate.

**Claim.** For every h>0 and every 0<=s_x<1/2,

    int_h^(2h) ||nu_t^(1)||_(H_x^s_x(T^d))^2 dt
          <= C_(d,sigma,a_0,h,s_x) M^2.             (DBI2)

In particular nu^(1) has a space-time L2 spatial density. The constant
is independent of the number of modes, their frequencies/foci, the
minimum mark cutoff, and the total rate of the finite marked union.
The usual harmless Fourier normalization of the torus is absorbed in C.
The calculation concerns a time-integrated positive-age strip; it does
not exclude spatial focusing at a single deterministic terminal time.

This globally linear transport statement is not silently transferred
to PCE's periodic velocity transport outside the target velocity ball.

## 2. Exact first-variation formula and symbol orientation

Set

    A_j(eta)=int_(B_j)[1-cos(eta dot w)]nu_sigma(dw).

Then A_j>=0 and sum_j A_j(eta)<=|eta|^sigma. For the actual-law
characteristic function, the multiplier is evaluated at its OUTPUT
velocity frequency. This is the adjoint orientation checked in WFC;
using the shifted input multiplier here would be incorrect.

At epsilon=0, with muhat_0 the full initial Fourier transform,

    R_0(r;k,l)=muhat_0(k,l+r k)
                exp[-a_0 int_0^r |l+(r-u)k|^sigma du].

For the spatial coefficient n in Z^d of nu_t^(1), the Duhamel formula
is exactly

    R_1(t;n,0)=-(1/2) sum_(j,e=+-1)
       muhat_0(n+e n_j, t n+e zeta_j)
       int_0^t A_j((t-r)n) exp[-a_0 J_(n,j,e)(t,r)]dr,

    J_(n,j,e)(t,r)
       =int_r^t |(t-u)n|^sigma du
         +int_0^r |t n+e zeta_j-u(n+e n_j)|^sigma du.   (DBI3)

The cancellation of r n_j in the initial velocity frequency is exact
for the freely transported phase zeta_j-t n_j. No independent residual
path or frozen coefficient is introduced. The factor muhat_0 is bounded
by M; no initial spatial or velocity density is required. For n=0,
A_j(0)=0, so R_1(t;0,0)=0.

## 3. Early and late interaction times

Fix t in [h,2h]. If r<=t/2, the first integral in J is at least
c_h |n|^sigma. Summing the nonnegative A_j before estimating gives

    |R_1^early(t;n,0)|<=C_h M exp[-c_h |n|^sigma].    (DBI4)

Indeed the summed prefactor is bounded by C_h |n|^sigma, which is
absorbed by a slightly weaker exponential. Thus its weighted spatial
Fourier sum is finite in every Sobolev order.

For r>=t/2, an elementary affine-function norm equivalence gives

    int_0^r |b-u a|^sigma du
        >=c_sigma [r |b|^sigma+r^(1+sigma)|a|^sigma]. (DBI5)

One proof rescales to [0,1] and uses compactness of the unit sphere of
pairs (a,b) in this finite-dimensional space: the integral is continuous,
nonnegative, and zero only when both coefficients vanish. Since
r>=h/2, DBI3 is therefore bounded by the product of
exp[-c_h |n+e n_j|^sigma], exp[-c_h |t n+e zeta_j|^sigma], and the
remaining outgoing damping. Define, for n!=0,

    b_j(n)=int_0^infinity A_j(a n)
          exp[-a_0 |n|^sigma a^(1+sigma)/(1+sigma)]da.

The disjointness budget is exactly

    sum_j b_j(n)<=1/a_0.                            (DBI6)

Consequently

    |R_1^late(t;n,0)|
       <=(M/2) sum_(j,e) b_j(n)
           exp[-c_h |n+e n_j|^sigma]
           exp[-c_h |t n+e zeta_j|^sigma].           (DBI7)

## 4. The mark budget on a dense frequency block

Let N<=|n|<2N, N>=1, and k_N=N^(1/(1+sigma)). Changing variable
a=|n|^(-sigma/(1+sigma))u in b_j and using
1-cos z<=min(z^2/2,2) gives

    b_j(n)<=C beta_j(N),
    beta_j(N)=int_(B_j) k_N^(-sigma)
                            min(k_N^2 |w|^2,1)nu_sigma(dw).

The radial stable integral and disjointness give

    sum_j beta_j(N)<=C_(d,sigma,a_0).                (DBI8)

This estimate does not presume a matching between n_j and its mark
band. It merely controls every frequency n in the same dyadic block
by the same positive mark budget. For every n_j in Z^d,

    sum_(n in Z^d) exp[-c_h |n+e n_j|^sigma]<=C_h.

Combining this with DBI8 proves

    sum_(N<=|n|<2N) sum_(j,e)
       b_j(n) exp[-c_h |n+e n_j|^sigma]<=C_h.        (DBI9)

There is no factor equal to the number of dense spatial modes.

Apply weighted Cauchy--Schwarz to DBI7 and use DBI6. Next integrate
in physical time. Decomposing zeta_j along n and perpendicular to n,
and dropping the perpendicular component in the upper bound, gives

    int_h^(2h) exp[-2c_h |t n+e zeta_j|^sigma]dt
             <=C_h/|n|.                            (DBI10)

Thus the entire dyadic block satisfies

    int_h^(2h) sum_(N<=|n|<2N)|R_1^late(t;n,0)|^2dt
             <=C_h M^2/N.                          (DBI11)

Multiplying by N^(2s_x) and summing N=1,2,4,... is finite exactly for
s_x<1/2. DBI4 handles the early term, proving DBI2. The Fourier sequence
therefore defines an L2_t H_x^s_x density. It agrees with the actual
first-variation signed measure on trigonometric tests, hence as a
distribution and as a measure on the time strip.

## 5. The exact all-order gap

DBI2 controls the coefficient of epsilon at zero, not the full
nonlinear dependence of the law on epsilon. The total variation of
the finite-band perturbation generator is allowed to grow with the
mark cutoff, so a naive bounded-operator estimate of the Duhamel
remainder is not uniform. WFC's geometric spectral killing bounds
control Wiener tests but do not automatically provide a uniform
space-time L2 bound for the sum of all interaction words.

At higher order, one long free interval gives damping at an
INTERMEDIATE frequency. Subsequent phase shifts can move that
frequency to the observed output. To extend DBI one must prove a
weighted word estimate that retains the disjoint-mark budget under
those intermediate shifts, with summable growth in the interaction
order. Replacing the intermediate frequency by the final one, or
counting only a first interaction, would skip precisely this step.

Accordingly a dense multifocal counterarchitecture cannot justify
its spatial storage by adding independent order-one first-variation
carriers at comparable scales. It would need a genuinely cumulative
higher-order effect and, after that, common-row initial-bit separation
with a bounded terminal payoff. Neither requirement is established
here. Conversely the new bound does not yet close WFC's arbitrary
bounded-classifier gap or the unrestricted target.

## Source comparison

- WFC v1.1, `alternate_multifocal_fourier_chain_and_wiener_payoff_gap.md`,
  `3428817839d04be8a8943d6017b99b5d591a6299`, and its exact binding audit
  `95e88014dfa86e46fdec1eede48c267544f8f296`, supply the checked actual-law
  versus field Fourier orientation and the existing Wiener-only bound.
- SCH recovery receipt,
  `alternate_recovered_sparse_fourier_class_scope_receipt.md`,
  `4e98ac6583697589ba3ec3b466466f128e8263b2`, records the already closed
  bounded-copy sparse spatial spectrum. No such spectral condition is
  assumed in DBI2.

The first-interaction calculation above was reconstructed directly;
it is not asserted to be an all-order extension of either source.
