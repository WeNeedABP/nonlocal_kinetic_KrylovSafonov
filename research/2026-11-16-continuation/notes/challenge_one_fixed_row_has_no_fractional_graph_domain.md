# One fixed continuous row can destroy the reference fractional graph domain

Date: 2026-11-16 UTC. Author: `/root/target_challenge`.
Identifier: **FGD26**, version 1.
Status: complete written auxiliary theorem; independent audit requested.

This strengthens RGA's varying-row graph-norm obstruction to ONE fixed
row, at arbitrarily small strict contrast. It also gives a bounded continuous
function in the reference fractional domain whose modified principal value
is positive infinity almost everywhere. The limiting function is not a
classical solution. The smooth test family has a growing source norm and a
uniform positive Holder modulus. No target counterexample is claimed.

## 1. Statement and normalization

Fix `0<sigma<2` and normalize the complete stable measure on the line by

    nu_sigma(dw)=c_sigma |w|^(-1-sigma)dw,
    integral_R (1-cos w)nu_sigma(dw)=1.

Thus `L0 cos(kv)=-|k|^sigma cos(kv)`. Periodic functions have period
`2pi`, but their operators always integrate REAL increments over the
ENTIRE line. Let `m(dv)=dv/(2pi)` be normalized circle measure.

For every fixed `0<epsilon<1` there exist one Borel row q, continuous in
`(v,w)` for `w!=0`, and smooth real periodic functions f_N such that:

1. `q(v,w)=q(v,-w)` and `1-epsilon<=q<=1+epsilon` everywhere.
2. q is independent of N, physical time and position. All stable tails
   are retained. The physical ellipticity constants are exactly bounded
   by `c_sigma(1-epsilon)` and `c_sigma(1+epsilon)`.
3. For every fixed finite `1<=p<infinity`,

       sup_N [||f_N||_infinity+||L0 f_N||_(L^p(m))]<infinity,
       ||L_q f_N||_(L^p(m)) >= c_sigma,B epsilon log(N+1)-C_p. (FGD1)

   In particular no finite constant, even depending on this fixed row,
   bounds L_q by the reference fractional graph norm on smooth tests.
4. The f_N converge uniformly and in every finite-p reference graph norm
   to a bounded continuous f_infinity. In particular
   `f_infinity in H^sigma_2(T)`. The ordinary symmetric truncated stable
   integrals converge to a finite value almost everywhere, whereas

       lim_(delta downarrow0) (1/2) integral_(|w|>delta)
          delta_w^2 f_infinity(v) q(v,w)nu_sigma(dw)=+infinity (FGD2)

   for Lebesgue almost every v.

The proof supplies an explicit row and verifies convergence for ALL
sufficiently small truncations, not just along an unexamined subsequence.

## 2. The fixed lacunary function

Choose an even integer B sufficiently large, depending only on sigma.
Its exact quantitative requirement is given below. Put

    k_j=B^j,  b_j=1/j,
    f_N(v)=sum_(j=1)^N b_j k_j^(-sigma) cos(k_j v),
    f_infinity(v)=sum_(j>=1) b_j k_j^(-sigma) cos(k_j v).       (FGD3)

The last series converges uniformly, since its absolute coefficients
are summable. It defines one real continuous periodic function.

Two elementary geometric-sum estimates will be used repeatedly. For
each fixed `a>0`,

    sum_(j<=N) k_j^a/j <= C_(a,B) k_N^a/N,
    sum_(j>N) k_j^(-a)/j <= C_(a,B) k_N^(-a)/N.               (FGD4)

For the first, split at N/2. On the upper half use `1/j<=2/N` and a
geometric sum; the lower half is bounded by a constant times
`k_N^(a/2)`, whose ratio to `k_N^a/N` is uniformly bounded. The second
follows directly from `1/j<=1/N` and the geometric tail. Constants can
be enlarged to include N=1.

## 3. An annular test eliminates every higher mode exactly

Write `D(v,w)=delta_w^2 f_infinity(v)` and

    A_delta(v)=(1/2)integral_(|w|>delta)|D(v,w)|nu_sigma(dw).

For `I_j=[2pi/k_j,4pi/k_j]`, define

    J_j(v)=integral_(I_j) D(v,w) cos(k_j w)dw.                 (FGD5)

The uniformly convergent Fourier series may be integrated termwise on
this fixed finite interval. Substituting `z=k_j w` gives

    D(v,w)=-2 sum_l b_l k_l^(-sigma)cos(k_l v)[1-cos(k_l w)].

The l=j term in FGD5 is exactly
`2pi b_j k_j^(-sigma-1)cos(k_jv)`. Every l>j term vanishes:
`k_l/k_j=B^(l-j)` is an integer greater than one, and the functions
`cos z`, `cos(B^(l-j)z)cos z` integrate to zero on `[2pi,4pi]`.
This exact elimination, not a bound on their absolute sizes, is the
reason no upper-frequency error remains.

For l<j, use `1-cos(rz)<=r^2z^2/2`. With the explicit bound

    C_* = integral_(2pi)^(4pi) z^2 dz = 56pi^3/3,

one obtains

    k_j^(1+sigma)|J_j(v)|
       >=2pi b_j|cos(k_jv)|
          -C_* sum_(l<j) b_l (k_l/k_j)^(2-sigma)|cos(k_lv)|. (FGD6)

Evenness of D and the lower bound for `w^(-1-sigma)` on I_j imply

    (1/2)integral_(I_j union -I_j)|D|nu_sigma
       >=c_sigma(4pi)^(-1-sigma) k_j^(1+sigma)|J_j|.          (FGD7)

The intervals I_j have disjoint interiors for B>=2. Set `delta_N=1/k_N`;
all I_j with j<=N are contained in `|w|>delta_N`. After summing FGD6,
the total lower-frequency error is at most

    [C_* /(B^(2-sigma)-1)] sum_(j<=N)b_j|cos(k_jv)|.

Choose an even B>=16 satisfying

    C_* /(B^(2-sigma)-1)<=pi.                               (FGD8)

Such an integer exists because sigma<2. Equations FGD6--8 give, for
one positive structural constant c0,

    A_(delta_N)(v)>=c0 sum_(j<=N) b_j|cos(k_jv)|.             (FGD9)

All inequalities are pointwise in v. A negative individual right side
in FGD6 causes no problem; it is a valid lower bound and the summed
error is paid before drawing FGD9.

## 4. Absolute curvature grows uniformly at every velocity

For even B,

    |cos theta|+|cos(B theta)|>=delta_B>0                    (FGD10)

uniformly in theta. Indeed the continuous left side has no zero: if
`cos theta=0`, then `B theta` is an integer multiple of pi, so the
second absolute cosine equals one. An explicit weaker choice is
`delta_B=1/(4B)`. If the first cosine is smaller than this, its distance
to an odd multiple of pi/2 is at most `2/(4B)`; after multiplication
by B the second absolute cosine is at least `cos(1/2)>1/2`.

Pair consecutive modes. Since `b_(2r-1)>=b_(2r)=1/(2r)` and
`k_(2r)=B k_(2r-1)`,

    sum_(j<=N) b_j|cos(k_jv)|
        >=(delta_B/2)sum_(r<=floor(N/2))1/r.

Consequently there are positive c_A and finite C_A, depending only on
sigma and the chosen B, such that

    A_(delta_N)(v)>=c_A log(N+1)-C_A,  for EVERY v and N.    (FGD11)

The full absolute centered-increment integral is therefore infinite at
every velocity. This conclusion uses the complete physical operator and
does not substitute a discrete jump law or a frequency norm for it.

## 5. One fixed continuous coefficient and its smooth-test lower bound

For w!=0 put

    a(w)= |w|^sigma /
          [(1+|w|^sigma)(1+log(1+1/|w|)^2)],
    q(v,w)=1+epsilon tanh(D(v,w)/a(w)).                     (FGD12)

Set q(v,0)=1 if a value on the null mark is desired. The row is fixed
once f_infinity is fixed. It is even in w, has the asserted bounds,
and is continuous jointly in v and w away from w=0. The tanh does
not destroy the full tails or introduce a drift.

The error weight is integrable against nu_sigma. Near zero it is
bounded by a constant times `|w|^sigma/log(1/|w|)^2`, so its radial
integral is bounded by `integral dr/[r log(1/r)^2]`. At infinity
`a(w)<=1` and the stable tail is integrable. Write

    C_a=(1/2)integral_R a(w)nu_sigma(dw)<infinity.

The elementary scalar inequality

    0<=|z|-z tanh(z/a)<=a,  a>0,                            (FGD13)

follows from `1-tanh r<=2 exp(-2r)` for r>=0 and
`sup_(r>=0)2r exp(-2r)<=1`. Thus softening the absolute-increment
selector costs at most C_a on the ENTIRE mark space.

For the smooth partial sum, compare only at the finite cutoff delta_N.
By FGD4,

    ||f_infinity-f_N||_infinity<=C k_N^(-sigma)/N,
    ||f_N''||_infinity<=C k_N^(2-sigma)/N.                  (FGD14)

Hence the full outer-tail difference and the entire small-mark part obey

    integral_(|w|>delta_N)|delta_w^2(f_infinity-f_N)|nu_sigma
                                                       <=C/N,
    integral_(|w|<=delta_N)|delta_w^2 f_N|nu_sigma<=C/N.     (FGD15)

The first uses the finite outer mass `C delta_N^(-sigma)`; the second
uses `|delta_w^2f_N|<=||f_N''||_infinity |w|^2` and
`integral_(|w|<=delta_N)|w|^2nu_sigma=C delta_N^(2-sigma)`.
No difference of two divergent full absolute integrals is taken.

Split the fixed-row perturbation at delta_N, use `|tanh|<=1` on the
two errors in FGD15, and use FGD13 on the outer f_infinity term. This
gives, at EVERY v,

    L_q f_N(v)-L0 f_N(v)
       >=epsilon[A_(delta_N)(v)-C_a]-C epsilon/N
       >=epsilon c_A log(N+1)-C epsilon.                  (FGD16)

Each L_q f_N is an ordinary finite absolutely convergent centered
integral, since f_N is smooth. FGD16 is already sufficient for the
fixed-row graph-norm failure once the reference norms are bounded.

## 6. Uniform finite-p reference norms

For uniform V on the circle let `F_j=sigma(exp(i B^j V))`, a decreasing
filtration, and `X_j=cos(B^j V)`. Conditional on F_(j+1), the B roots
for `exp(i B^jV)` are equally likely. Their cosines have conditional
mean zero. Since B is even they occur in opposite pairs, giving for
every real t

    E[exp(t b_j X_j)|F_(j+1)]
        <=cosh(t b_j)<=exp(t^2 b_j^2/2).

Reverse any finite block j=m,...,n and iterate. Therefore

    E exp[t sum_(j=m)^n b_jX_j]
        <=exp[(t^2/2)sum_(j=m)^n b_j^2].                   (FGD17)

The usual one-line exponential Markov optimization gives a subgaussian
tail at scale `(sum b_j^2)^(1/2)`. Integrating that tail proves

    ||sum_(j=m)^n b_j cos(k_jv)||_p
        <=C_p (sum_(j=m)^n b_j^2)^(1/2),  1<=p<infinity.  (FGD18)

Since `sum j^(-2)<infinity`, the reference derivatives
`L0 f_N=-sum_(j<=N)b_j cos(k_jv)` are uniformly bounded and Cauchy
in every such Lp. Together with uniform convergence of f_N this is
convergence in every finite-p reference graph norm. Parseval also gives
`f_infinity in H^sigma_2`, directly from its displayed coefficients.

Combining FGD16 with FGD18 and the reverse triangle inequality proves
FGD1. This is ONE q for all N and all finite p; q does not depend on p.
It fails even a row-dependent finite graph constant, not merely a
uniform constant over a varying sequence of coefficients.

## 7. Almost-everywhere principal-value convergence is checked explicitly

First the weighted lacunary series `sum b_j X_j` converges almost surely.
Here is a maximal argument, to keep the pointwise statement separate
from the preceding Lp convergence. On a finite block m,...,n, reverse
the decreasing filtration. Its reversed partial sums form a martingale.
The L2 maximal inequality, followed by subtraction from its terminal
sum, gives

    E max_(m<=k<=n)|sum_(j=m)^k b_jX_j|^2
                       <=8 sum_(j=m)^n b_j^2.              (FGD19)

Let n increase to infinity in the maximum event. Choose `m_l=2^l` and
threshold `2^(-l/4)`. Since `sum_(j>=m_l)j^(-2)<=C2^(-l)`, the
probabilities of exceeding that threshold are summable. Borel--Cantelli
then makes the partial sums Cauchy almost surely.

Next identify EVERY symmetric truncation of the physical stable
integral. If

    k_(N+1)^(-1)<=delta<=k_N^(-1),

decompose f_infinity=f_N+(f_infinity-f_N). The omitted small-mark
integral of f_N is at most C/N by FGD14, since delta<=1/k_N. The
truncated outer integral of the tail is at most

    C ||f_infinity-f_N||_infinity delta^(-sigma)
        <=C_B/N.

Consequently, UNIFORMLY in v and in every delta in this interval,

    |L0^delta f_infinity(v)-L0 f_N(v)|<=C_B/N.               (FGD20)

This proves that the actual principal value L0 f_infinity exists and
equals the finite almost-sure lacunary limit. It does not infer a
principal value merely from convergence of Fourier coefficients.

For the fixed q, at every positive cutoff the identity is legal:

    L_q^delta f_infinity
      =L0^delta f_infinity
        +(epsilon/2)integral_(|w|>delta)D tanh(D/a)nu_sigma.

The second term is nonnegative, increases as delta decreases, and is
at least `epsilon(A_delta-C_a)`. By FGD11 it tends to positive infinity
at every velocity. By FGD20 the first term has a finite limit almost
everywhere. This proves FGD2 for the full delta-to-zero limit.

## 8. Why none of this refutes the exact Holder target

The limiting f_infinity is outside the modified generator's classical
domain; it cannot serve as a classical target solution. The finite f_N
can be made stationary target solutions by setting `h_N=-L_q f_N`, but
their local source norms diverge. In fact v=0 is a global maximum of
every f_N, all its centered increments there are nonpositive, and

    L_q f_N(0)<=(1-epsilon)L0 f_N(0)
              =-(1-epsilon)sum_(j<=N)1/j.                 (FGD21)

The operator applied to each smooth f_N is continuous in v by dominated
convergence, so FGD21 is also a lower bound for the essential source norm
on the target velocity ball containing zero.

Moreover, for every `0<alpha<min(sigma,1)`, the family f_N has a uniform
global C^alpha bound: use
`|cos(kv)-cos(ku)|<=C_alpha k^alpha|v-u|^alpha` and sum
`j^(-1)B^(-j(sigma-alpha))`. Thus the smooth family itself is uniformly
Holder in an exponent independent of N.

The result is specifically a domain and operator-norm obstruction to
fractional-Sobolev perturbation arguments under only pointwise stable
bounds, even for one continuous off-diagonal row at arbitrarily small
contrast. It supplies no all-exponent countersequence and does not
weaken the existing small-contrast target theorem.

## 9. Provenance and exact related sources

RGA v2, `rough_mark_rows_defeat_uniform_fractional_graph_norm_absorption.md`,
blob `992669c86f620d22e6e9ff98e154500faba69fe4`, motivated the graph-norm
question. Its independently written audit is
`../audits/challenge_audit_rough_mark_fractional_graph_norm_obstruction.md`,
blob `3cf987a47078f93129055d7f8e064f94d69b2780`. The fixed-row construction,
annular annihilation and complete principal-value argument above are new
derivations in this continuation. The parent requested explicit separation
of finite outer and small-mark errors before the final write-up; that
interaction is not described as a blinded audit.

Prior AWO (`baaced7a7a138a1d2413f221644d36e0b1ea0881`), LSF
(`68e877f310801d9240768d572b30389b74f45a3b`) and BGD
(`2908e75e3b7bc251a7ef7085f684b11d0de3e827`) were read to check scope:
they concern absolute signed-defect work, raw selector-factor complexity,
and capped contact barriers respectively. None is being relabeled as the
fixed-row theorem above.

Next action: independently check FGD6--16, the weighted reverse-martingale
normalization, and the uniform truncation bridge FGD20. No numerical test
is needed for this explicit proof.
