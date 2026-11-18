# Small powers do not generically reduce the conditional-copy clock below kp

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **PCS28**, version 1.
Status: exact conditional-product limit and a same-common-row calibration.
This uses a fixed product Cauchy observer, not FRA's oblique observer.
It does not claim a native fixed-macroscopic-strip counterexample.

## 1. A general product derivative limit

Let p_i(t,y), i=0,1, be two probability densities with an L1 derivative
at t=0. Assume their initial log-likelihood ratio

    L(y)=log[p1(0,y)/p0(0,y)]

and their initial time scores

    l_i(y)=partial_t p_i(0,y)/p_i(0,y)

are bounded. Suppose p0!=p1 and the initial conditional entropies
D_i=KL(p_i||p_(1-i)) are positive. Define

    D0'= -E0[l0 L+(l1-l0)],
    D1'=  E1[l1 L+(l1-l0)].                         (PCS1)

These are the ordinary initial derivatives of the directed KL
divergences; integral partial_t p_i=0 is used.

Take k whole independent copies CONDITIONAL ON ONE balanced bit I.
Thus the original colored output densities are

    P_i,k(t,Y)=(1/2) product_(j=1)^k p_i(t,Y_j).

Fix c>0 and put p_k=c/k, for k large enough that p_k<=1/2. Use the
degree-one binary power R_p=P[u(1-u)]^p and write E_k(t)=int R_p.
Then

    E_k(0) ->(1/2)[exp(-c D0)+exp(-c D1)],           (PCS2)

and its complete initial first-variation current satisfies

    E_k'(0) ->-(c/2)[exp(-c D0)D0'
                              +exp(-c D1)D1'].       (PCS3)

For each fixed k, ordinary nonlinear differentiability follows when
the stated L1 expansion is used with the uniformly interior BASE
posterior. Its lower bound may depend on k; no uniform bound is
needed before taking the displayed limit.

### Proof of the limit, including the score term

Let S_k=sum_j L(Y_j) and

    ell(s)=2 log[2 cosh(s/2)],
    F_k(s)=exp[-(c/k)ell(s)].

Euler homogeneity gives
E_k=(1/2)E0 F_k(S_k)+(1/2)E1 F_k(S_k).
Under color zero S_k/k tends to -D0, and under color one to D1.
Since ell(s)-|s| is bounded and 0<F_k<=1, dominated convergence
proves PCS2.

The time derivative has TWO terms, because both the sampling density
and the likelihood ratio move:

    E_i[F_k(S_k) sum_j l_i(Y_j)]
       +E_i[F_k'(S_k) sum_j(l1-l0)(Y_j)].            (PCS4)

Here F_k'=-(c/k)tanh(s/2)F_k. For the first term use E_i l_i=0 and
leave out coordinate one:

    k E_i[l_i(Y1){F_k(S_k)-F_k(S_k-L(Y1))}].

Express the difference as the integral of F_k' over the interval of
length L(Y1). Since k|F_k'|<=c, bounded scores and likelihoods justify
dominated convergence. If s_i=E_i L, its limit is

    -c sign(s_i) exp(-c|s_i|) E_i[l_i L].

The second term in PCS4 converges similarly to
-c sign(s_i)exp(-c|s_i|) E_i(l1-l0).
Adding and using PCS1 proves PCS3. Omitting the sampling-score term
would give an incorrect derivative.

## 2. An explicit Cauchy experiment

For f_a(v)=a/[pi(a^2+v^2)], let

    p0(t)=f_(a+A0 t),     p1(t)=f_(b+A1 t),
    a=1, b=2, A0=1, A1=4.

These are the actual vertical Cauchy semigroup evolutions of their
one-block observations. Both L and the time scores are bounded.

The elementary Poisson integral
E_(f_a) log(V^2+b^2)=2 log(a+b) gives

    KL(f_a||f_b)=KL(f_b||f_a)
                  =log[(a+b)^2/(4ab)]=:D.
    D'=(b-a)(A1 a-A0 b)/[ab(a+b)].

Thus D=log(9/8) and D'=1/3. Equations PCS2--3 become

    E_k(0)->exp[-c log(9/8)],
    E_k'(0)/E_k(0)->-c/3.                           (PCS5)

The exponent p_k sqrt(k)=c/sqrt(k) tends to zero, while the relative
adverse current stays strictly negative. The p-scaled product
entropy also stays bounded below by a fixed positive number.
Thus a generic O(p sqrt(k)) current clock does not follow from
conditional-product structure, even in that coarse-entropy regime.

## 3. One actual common full-stable law and fixed compact priors

The preceding strict sign can be realized at time zero on NAC28 v2's
actual common-law construction. This paragraph records the relevant
continuity reductions rather than silently replacing the law by
permanent color-dependent rows.

Choose a fixed positive velocity Cauchy observer of scale s_obs<1.
The latent initial velocity priors have scales 1-s_obs and 2-s_obs,
and are symmetric. Truncate both to one sufficiently large fixed
compact interval and normalize. Their density ratios stay uniformly
bounded above and below. Their observed densities and vertical
generator derivatives converge in L1 to the displayed Cauchy ones.
The observed derivative-to-density ratios are uniformly bounded,
using the fixed observer's relative derivative bounds.

Place the two original initial positions at x=-1 and x=1 and use one
broad fixed Cauchy spatial observer. Its two translated density ratios
converge uniformly to one as its scale grows. The velocity KL derivatives
therefore stay positive for a sufficiently broad fixed choice.
The transport contribution to BOTH directed KL derivatives is zero:
each flux K*(v mu_i) is odd in v, whereas the relevant density ratios
and logarithms are even.

Next replace the excess right-color stable multiplier A1-A0 by its
restriction to one fixed sufficiently large finite symmetric annulus E.
The omitted paired generator tends to zero in L1. Uniform bounded
base posterior ratios and bounded score ratios preserve both strict
KL derivative signs.

Finally declare one smooth common row

    q(x,v,w)=A0+b(x)1_E(w),

with b=0 on a neighborhood of x=-1, b=A1-A0 near x=1, and
0<=b<=A1-A0. This is the exact full stable baseline plus accepted
finite-annulus process of NAC. The actual initial derivatives equal
the selected channel derivatives because the source priors lie on
those plateaus. The law, compact priors, observer and original bit
are now fixed ONCE, independently of k.

The full observed one-block log-likelihood ratio is bounded. Its time
scores are bounded: the finite annulus has bounded Cauchy translation
ratios, the baseline obeys |L K|<=C K, the compact latent velocity
bounds the transport flux ratio, and the spatial observer has bounded
logarithmic derivative. Hence PCS1--3 apply to the actual conditional
product of this ONE common law. The resulting D0',D1' are both strictly
positive, so its limiting current is still strictly negative.

This supplies an actual full-stable initial-current calibration.
It does not turn the fixed product Cauchy observer into the FRA kernel,
and it does not assert a fixed future native buffer with a vanishing
error parameter.

## 4. A separate exact fine-scale Cauchy energy check

For two balanced point colors at velocities -a,+a, a>0, observed with
the scalar Cauchy kernel f_h, direct integration gives

    B_h=int P0P1/(P0+P1)
            =h/[4 sqrt(a^2+h^2)],

    S_h=int [(P0+P1)log(P0+P1)-sum_i Pi logPi]
            =log[1+h/sqrt(a^2+h^2)].                 (PCS6)

For verification, write b=sqrt(a^2+h^2). The total density is
(h/pi)(v^2+b^2)/[((v-a)^2+h^2)((v+a)^2+h^2)].
Integrating its logarithm with
E log((V-c)^2+r^2)=log((h+r)^2+(mu-c)^2)
gives the Shannon formula; the Brier density is
h/[4pi(v^2+b^2)].

Consequently,

    h partial_h S_h=4 B_h(1-4B_h),
    B_h/[h partial_h S_h] ->1/4 as h/a->0.           (PCS7)

Thus separated fine input alone does not make the coefficient in a
reverse Brier/scale-energy estimate arbitrarily small. Coarse balanced
observations also show why no global finite reverse constant follows
from monotonicity alone. This is a scalar stable observation check,
not a claim about every kinetic smoothing geometry.

## 5. Remaining possibilities

The results exclude a generic product-concentration replacement of
kp by p sqrt(k) and an unpriced vanishing fine-scale absorption
constant. They leave open a specifically native signed cancellation,
a special property of FRA's oblique current, or an integrated argument
whose time/scale edges use additional original-field structure.

Sources used for the common-law realization: NAC28 v2
1b1a1746a39813d08532aafa169729289bdc69bb and NDS28 v2
aa000806bb00d8f7be73fe735afcc5955486c05d. The product limit and exact
Cauchy scale-energy formulas are derived here.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
