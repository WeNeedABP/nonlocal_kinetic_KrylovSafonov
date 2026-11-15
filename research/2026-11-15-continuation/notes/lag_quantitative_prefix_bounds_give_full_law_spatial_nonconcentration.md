# Quantitative prefix bounds give full-law spatial nonconcentration

Date: 2026-11-15 UTC.
Authors: /root/lag_flux, with the exact generating-function observation
and the Fejer consequence independently supplied/checked by /root.
Abbreviation: **QFO**, version 1.
Status: quantitative consequence of FIO; fresh full audit requested.
This is an actual-law theorem for the DBI finite-row class, not the
unrestricted target and not a spatial density or TV-continuity theorem.

## 1. Precise setting and conclusions

Keep exactly FIO's row: on T_x^d times unwrapped R_v^d, with global
X'=V and the complete stable symbol |eta|^sigma,

    q_epsilon=a_0+epsilon sum_j 1_(B_j)(w)
                    cos[n_j.x+(zeta_j-t n_j).v],
    a_0>0, 0<sigma<2, |epsilon|<a_0.

The finitely many even B_j are pairwise disjoint with finite union
intensity; n_j are arbitrary integer vectors and zeta_j arbitrary real
vectors. Frequencies and physical marks need not be matched. The full
baseline remains outside their union. All constants below are uniform
in mark count, cutoff, union intensity, and all phase frequencies.

Let mu_0 be any finite phase measure of total variation at most M, and
let Phi_epsilon(t;n) be the spatial Fourier transform of its actual
forward law. Fix h>0 and rho=|epsilon|/a_0<1. There exist C,c>0,
depending only on d,sigma,a_0,h,rho, such that for every n!=0,

    int_h^(2h)|Phi_epsilon(t;n)|^2dt
        <=C M^2 exp[-c Psi(|n|)],
    Psi(R)=log(e+R)/log(e+log(e+R)).               (QFO1)

If mu_0 is positive, its spatial marginal nu_t therefore satisfies
the uniform small-ball estimate, for 0<r<=r_0,

    int_h^(2h) sup_(x in T^d) nu_t(B_r(x))^2dt
        <=C M^2 exp[-c Psi(1/r)].                 (QFO2)

The case epsilon=0 satisfies stronger free stable bounds and is
included after changing constants. No initial spatial/velocity density
or velocity moment is assumed.

QFO1 is a SINGLE-frequency estimate. QFO2 uses an AVERAGE of Fourier
energies, not their unweighted sum. Neither asserts L2 spatial density,
positive Sobolev order for the full law, or translation continuity in
total variation. The decay is slower than every fixed positive power.

## 2. Keep the exact positive budget operator

FIO v1 is
`lag_all_finite_interaction_coefficients_have_uniform_spatial_occupation_bounds.md`,
blob `6331c39242d9ddd3b143cc7366762bc13d6bc410`.
Its prefix component has mass budget B, density budget B/ell, and
u=1+log(T_*/ell)>=1, T_*=max(1,2h+1).

The actual one-step proof there gives more than separate polynomial
moment bounds. For EVERY nonnegative nondecreasing function phi,

    sum_children B_child phi(u_child)
       <=C B [u phi(u)+sum_(r>=0)2^(-r)
                                phi(u+(r+1)log2)].             (QFO3)

The large-radius shells retain the same width and have count O(u).
The narrow slabs have mass factors at most 2^(-r) and increase u by
at most (r+1)log2. The bounded-prefix and far-center cases are absorbed
in the first term. This C is independent of phi and interaction order.

Monotonicity gives the useful exact comparison

    sum_(r>=0)2^(-r)phi(u+(r+1)log2)
             <=4 int_0^infinity e^(-s)phi(u+s)ds.

Indeed integrate over [(r+1)log2,(r+2)log2]; its exponential mass is
2^(-r-2), and phi there is at least its left-endpoint value. Define

    (T_0 phi)(u)=u phi(u)+int_0^infinity e^(-s)phi(u+s)ds.

After increasing one structural constant, QFO3 is bounded by
C B(T_0 phi)(u). This positive operator preserves nondecreasing
polynomials with nonnegative coefficients.

## 3. Exact iterates and a quantitative fixed-order estimate

Let P_m=T_0^m 1. Their exponential generating function is exactly

    sum_(m>=0) P_m(u) z^m/m! = exp(zu)/(1-z), |z|<1.

To verify it, the derivative in z of the right side equals T_0 applied
in u: the integral contributes exp(zu)/(1-z)^2. Its value at z=0 is
one, so coefficient comparison gives

    P_m(u)=m! sum_(j=0)^m u^j/j! <=(u+m)^m.       (QFO4)

The last inequality follows coefficientwise from
m!/j!=binom(m,j)(m-j)!<=binom(m,j)m^(m-j); P_0=1 separately.

Start with FIO's first-generation budgets and

    u_N=1+log(T_*/L_N), L_N=N^(-sigma/(1+sigma)).

Iterating QFO3 with the positive polynomials P_m gives the total common
prefix mass at length j as at most C^j P_(j-1)(u_N), hence at most
C^j(u_N+j)^(j-1). This avoids the product of separate m! moment bounds.

The remaining long-interval estimate in FIO has only polynomial loss
in K. In detail, a free interval of length h/(K+1), with endpoints in
[0,2h], controls both affine coefficients with constant at least
c_(sigma,h)(K+1)^(-(1+sigma)). The translated lattice sum contributes
(K+1)^[d(1+sigma)/sigma]; the time integral, or the absorbed factor N
in the small-prefix case, contributes (K+1)^[(1+sigma)/sigma]. The
partition into K+1 intervals and the square-of-sum bound contribute
at most (K+1)^2. All row-mass factors are exponential constants in K.

Consequently the exact coefficient R_K obeys, for every K>=1,

    E_K(N):=int_h^(2h)sum_(N<=|n|<2N)|R_K(t;n,0)|^2dt
       <= C_0 C_1^K (K+1)^P M^2
                            (u_N+K)^(K-1)/N,
    P=2+(d+1)(1+sigma)/sigma.                    (QFO5)

C_0,C_1 depend only on d,sigma,a_0,h. The damping constant for the
prefix decomposition here is a_0/2, exactly as in FIO's proof. No
factorial denominator or geometric bound for E_K is inferred.

## 4. Truncate using the actual pointwise Fourier tail

DWG8 gives for the SAME finite row and every n,t

    |R_K(t;n,0)|<=M a_0^(-K).

Thus the actual amplitude series has the uniform pointwise remainder

    |sum_(K>J)epsilon^K R_K(t;n,0)|
                         <=M rho^(J+1)/(1-rho).   (QFO6)

This is a Fourier remainder, not a phase-measure TV remainder. For the
zeroth coefficient the complete free stable action gives, on t>=h,

    |R_0(t;n,0)|<=M exp(-c_h |n|^sigma).

Let N be the dyadic size of |n|. By QFO5 and the triangle inequality,
the L2_t norm of the first J positive-order terms at this ONE frequency
is at most

    C M N^(-1/2) sum_(K=1)^J
          (C_1^(1/2)|epsilon|)^K
          (K+1)^(P/2)(u_N+K)^((K-1)/2).          (QFO7)

For sufficiently large N choose

    J=floor[log N/(4 log(e+log N))].

Then J<=u_N for all sufficiently large N after enlarging the structural
threshold if needed. Since u_N is comparable to log N, the logarithm
of the sum in QFO7 is at most

    (J/2)log(C log N)+C log(J+1) <=(1/4)log N

for all sufficiently large N. Here C can depend on the fixed amplitude
and structural parameters; its effect is absorbed by that threshold.
The retained part is therefore at most C M N^(-1/4).

For 0<rho<1, J is bounded below by a fixed multiple of
log N/log(e+log N). The L2_t norm of QFO6 is consequently at most
C M exp[-c_rho log N/log(e+log N)]. Squaring, adding the free term,
and enlarging constants over the remaining finite N proves QFO1.
The amplitude zero case follows directly from the free estimate.

The same argument DOES NOT bound the full dyadic spatial L2 norm:
the remainder in QFO6 would be counted at O(N^d) different modes.
That factor is not controlled by this subpower remainder. This is why
QFO1 is stated at one frequency rather than as a summed Sobolev bound.

## 5. A positive-kernel conversion to spatial nonconcentration

Now suppose mu_0>=0, so nu_t is a positive measure of mass at most M.
On the torus with normalized Haar measure, use the tensor product of
the one-dimensional Fejer kernel

    F_N(theta)=N^(-1)|sum_(j=0)^(N-1)exp(i j theta)|^2.

Its Fourier coefficients lie in [0,1] and vanish for |n|>=N. Its tensor
product is at least c_d N^d on a ball of radius c_d/N about zero.
Hence, uniformly in x,

    nu_t(B_(c_d/N)(x))
          <=C_d N^(-d)(F_N^(tensor d)*nu_t)(x).

Cauchy--Schwarz in its at most (2N)^d Fourier coefficients gives the
pointwise bound

    sup_x nu_t(B_(c_d/N)(x))^2
          <=C_d N^(-d) sum_(|n_i|<N)|Phi_epsilon(t;n)|^2. (QFO8)

This uses positivity only for the initial kernel lower bound. It
does not assert a density for nu_t.

Integrate in t. The modes |n|<=sqrt(N) contribute at most
C h M^2 N^(-d/2), since every characteristic function has modulus
at most M. For the remaining modes, apply QFO1; their number is O(N^d),
which is canceled by the NORMALIZING factor N^(-d) in QFO8. Since
|n|>=sqrt(N), their common bound is C M^2 exp[-c Psi(N)], with a
possibly smaller c. This proves QFO2 for comparable reciprocal integer
radii and then for all sufficiently small r by monotonicity.

In particular the spatial marginals are nonatomic for almost every
observation time in each positive-age strip. Indeed the largest atom
is bounded by sup_x nu_t(B_r(x)); dominated convergence as r decreases
to zero and QFO2 force its squared integral to vanish. The useful new
statement is the uniform rate over the entire finite-row family.

## 6. Supported conclusion and next obligation

The dense multifocal finite-row architecture has a uniform, actual-law,
time-integrated spatial nonconcentration modulus even with arbitrary
unmatched phase shifts and arbitrary finite initial phase laws. This
is stronger than a calculation at the first few amplitude orders.

It does not prove overlap of two colored spatial laws, absolute
continuity, bounded-data Holder smoothing, or the original target.
Two singular measures can both obey a nonconcentration estimate.
The unresolved summation question is whether the same positive prefix
budgets admit a contrast-dependent POWER estimate for a norm strong
enough to control merged spatial occupation or bounded classifiers.
The present quantitative operator pays a logarithmic charge repeatedly;
removing that loss requires a further common-output argument.

## Exact supporting versions

- FIO v1: `6331c39242d9ddd3b143cc7366762bc13d6bc410`.
- DWG v1: `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82`.
- FAE v1: `053c8ec9e3b01c190e8323e4d9f6542190c42ebe`.

The argument is restricted throughout to DBI's global linear transport
and finite multifocal coefficient form. No extension to every Borel
increment-even stable-comparable row has been made.
