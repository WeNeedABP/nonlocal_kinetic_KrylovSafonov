# TVA36 — A scalar stable-copy tail gains one vertical derivative

21 November 2026. Author: `/root/contact_current`.
**New reference-kernel lemma; independent audit requested.**
Scope: one space and one velocity dimension, `0<sigma<2`, and the
constant-intensity additive SFC copy. This is not a density theorem for
the rough original physical law. It supplies a precise derivative estimate
for the previously heuristic separated-prior current route. The posterior
comparison required to finish that route is still unproved.

## 1. Statement

Let K_h be the reflected kinetic stable density with characteristic
function

    K_h^(xi,eta)=exp[-a c_sigma integral_0^h
                                          |eta-r xi|^sigma dr],
    a>0 fixed.

In physical coordinates its Levy measure is
`a integral_0^h (w ->(-r w,w))_# |w|^(-1-sigma)dw dr`.
For every integer j>=1 and every R>=1,

    integral_(|x|>R) |partial_v^j K_1(x,v)| dx dv
                              <=C_j R^(-sigma-1).   (T1)

The zeroth-order tail satisfies

    integral_(|x|>R) K_1(x,v)dx dv<=C R^(-sigma).     (T2)

Consequently the COMPLETE paired vertical stable activity outside that
spatial tube obeys

    J(R):=integral_(|x|>R) integral
       |K_1(x,v+w)+K_1(x,v-w)-2K_1(x,v)|
                              |w|^(-1-sigma)dw dx dv
       <= C R^(-sigma-min(sigma,1)) L_sigma(R),      (T3)

where `L_sigma(R)=1` for sigma!=1 and `L_1(R)=1+log R`.
In particular this is an estimate BEFORE cancellation among physical
marks, not merely a signed bound for the additive generator.

By the exact kinetic scaling, if
`r_h=h^(1+1/sigma)`, `R=delta/r_h>=1`, then

    integral_(|x|>delta) integral |delta_w^2 K_h(x,v)|
                                      |w|^(-1-sigma)dw dx dv
       <= C h^(-1) (delta/r_h)^(-sigma-min(sigma,1))
                                      L_sigma(delta/r_h). (T4)

Relative to the ordinary spatial tail scale `(delta/r_h)^(-sigma)`,
the additional factor in T4 is

    h^(-1)(delta/r_h)^(-min(sigma,1))L_sigma(delta/r_h).

At a fixed positive delta this is
`O(h^sigma)` for sigma<1, `O(h log(1/h))` for sigma=1,
and `O(h^(1/sigma))` for sigma>1. All are integrable at h=0.

## 2. The scalar big-jump density and its derivative

Split the copy at physical mark magnitude one. The small-jump copy has
a Schwartz density q, including all fixed-order derivatives. A direct
Fourier proof is recalled below. The large jumps form a finite compound
Poisson law with Levy measure n. The map `(r,w)->(-r w,w)` is a
two-dimensional change of variables in the scalar case, with Jacobian
absolute value |w|. Hence n has the explicit density

    n(x,v)=a |v|^(-2-sigma)
                   1_(|v|>1) 1_(0<-x/v<1).         (T5)

Its mass is `lambda_big=2a/sigma`. For B>=2,

    integral_(|v|>B) n(dx,dv)<=C B^(-sigma),
    |partial_v n|({|v|>B})<=C B^(-sigma-1).          (T6)

The second expression is total variation of a distributional derivative
measure. To check it explicitly on v>1, differentiate

    a v^(-2-sigma)1_(-v<x<0).

The interior derivative has absolute density
`a(2+sigma)v^(-3-sigma)1_(-v<x<0)`; the moving boundary contributes
`a v^(-2-sigma)delta_(x=-v)`. Integrating x and then v>B gives
`C B^(-sigma-1)`. The v<-1 half is the reflected calculation. The
cutoff atoms at v=+/-1 do not occur in the restricted region B>=2.

The full density has the convergent Poisson convolution expansion

    K_1=e^(-lambda_big) sum_(N>=0) q*n^(*N)/N!.      (T7)

The principal point is that a vertical derivative on a large copy jump
can be placed on its ACTUAL scalar density T5, including its moving
boundary. Differentiating only the Schwartz small-jump factor would
miss the extra power in T1.

## 3. Placing one derivative on a genuinely large jump

Fix R>=1 and choose a smooth scalar cutoff chi_R(x), equal to one for
`|x|<=R/4` and zero for `|x|>=R/2`. Write

    q=q_near+q_far,       q_near=chi_R q.

For any fixed j and any M,

    ||partial_v^j q_far||_1<=C_(j,M) R^(-M),
    ||partial_v^j q_near||_1<=C_j.                  (T8)

The cutoff is in x only, so vertical differentiation introduces no
cutoff derivative.

Consider first `1<=N<=R/8`, and set `B=R/(4N)>=2`.
On the convolution records contributing to `|x_out|>R`, the q_near
coordinate has `|x_0|<=R/2`. Since each large-jump record has
`|x_j|<=|v_j|`, at least one large-jump velocity satisfies

    max_(1<=j<=N)|v_j|>R/(2N)=2B.                   (T9)

Use a smooth partition chi_j of these records which sums to one where
the maximum exceeds 2B, is supported on `|v_j|>B`, and satisfies

    |partial_(v_j) chi_j|<=C/B.                    (T10)

For an explicit construction take smooth phi equal to zero on [0,1]
and one on [2,infinity), set phi_j=phi(|v_j|/B), and divide each phi_j
by a smooth positive function of S=sum phi_j which equals S when S>=1
and is bounded below when S<1. On the region in T9 one has S>=1, so
the partition sum is exactly one. Its indicated derivative has the
stated bound; the constant is independent of N.

Test the output distribution against a smooth function supported in
`|x_out|>R`. A vertical output derivative is the same as a derivative
in v_j of that test, holding its x_j coordinate fixed. In the j-th
partition piece integrate that derivative onto chi_j times n_j.
The product rule, T6 and T10 give total variation at most

    C B^(-sigma-1) lambda_big^(N-1).

The other large-jump factors integrate to their original masses; q_near
contributes its bounded L1 norm. Sum over j to obtain

    ||partial_v(q_near*n^(*N))||_(TV,|x|>R)
       <=C N^(sigma+2) R^(-sigma-1)
                                      lambda_big^(N-1). (T11)

Every integration by parts retains the boundary measure in T6. There
is no omitted endpoint of the copy's slope interval.

For derivative order j>=2 first place j-1 derivatives on q_near and
repeat this argument for the remaining derivative. The support in x
and the L1 bound from T8 are unchanged. Thus T11 holds for any fixed
j>=1 with a constant C_j.

For `N>R/8`, place all derivatives on q. Its derivative L1 norm is
bounded, so the contribution after the Poisson weight is bounded by

    C_j sum_(N>R/8) lambda_big^N/N!,

which is `O_M(R^(-M))` for every fixed M. This follows directly from
the factorial ratio, or from the exponential moment of a Poisson
variable. The q_far terms have the same rapid bound by T8 after summing
the full Poisson series. The N=0 term is Schwartz. Finally

    sum_(N>=1) N^(sigma+2)lambda_big^(N-1)/N!<infinity.

Summing T11 in T7 proves T1. The same argument without differentiation,
using the first part of T6, proves T2. Alternatively the spatial
marginal of K_1 is a one-dimensional stable law, which gives T2
directly.

For completeness, the small-jump characteristic function is smooth at
the origin because all its jump moments are finite. Its real exponent
is bounded below by `c |(xi,eta)|^sigma-C` at high frequency: on a fixed
positive fraction of slopes r in [0,1], the affine function eta-r xi
has magnitude comparable to |(xi,eta)|, and the truncated scalar stable
symbol has this lower bound. All derivatives of the exponent grow at
most polynomially, since every mark is bounded. The characteristic
function and all its derivatives are therefore Schwartz. Fourier
inversion proves the assertion about q used in T8. This is also the
specific small-jump lemma checked in Hou--Zhang, Lemma 2.2.

## 4. The entire vertical stable activity

Vertical translation preserves the region `|x|>R`. For |w|<=1,
Taylor's paired formula and T1 with j=2 give

    ||delta_w^2 K_1||_(L1,|x|>R)
                      <=C |w|^2 R^(-sigma-1).

For `1<|w|<=R`, the first-derivative translation bound and T1 with j=1
give the upper bound `C |w| R^(-sigma-1)`. For |w|>R use T2 to get
`C R^(-sigma)`. Integrating these three bounds against
`|w|^(-1-sigma)dw` yields respectively

    C R^(-sigma-1),
    C R^(-sigma-1) integral_1^R r^(-sigma)dr,
    C R^(-2sigma).

This proves T3 in all three ranges sigma<1, sigma=1, and sigma>1.
The scaling in T4 follows from

    K_h(x,v)=h^(-1-2/sigma)
          K_1(x/h^(1+1/sigma),v/h^(1/sigma)).

The full absolute paired integral T3 also dominates any multiplier
bounded by Lambda inserted in the physical mark integral, with the
corresponding factor Lambda. No regularity of that multiplier in w
is needed for this assertion.

## 5. Exact intended use and remaining obligations

For two velocity-compact priors with a fixed positive spatial gap,
the heuristic current mechanism has two parts. Common far copy outputs
give a stable overlap floor of order `h^(1+sigma)` in the scalar case.
T4 rigorously supplies the previously missing EXTRA vertical-activity
gain on each source's spatial-noise tail. This is a fact about the
full additive reference kernel, including thin endpoint ridges.

It does not yet prove an estimate for the normalized positive binary
current Q/D. The current's posterior weights can place one source on
its core and the opposite source on its tail. A proof must charge that
mixed posterior part, and must establish a uniform overlap lower bound
for the precise compact prior family. The relevant estimate cannot be
obtained by declaring that both copy noises lie in their spatial tails.
Extreme within-color masses and the full mark integral remain in that
comparison. No Q/D inequality is asserted in this note.

The scalar restriction is substantive. In d>1 the map `(r,w)->(-r w,w)`
has dimension d+1 inside phase dimension 2d; its large-jump Levy measure
does not have the density T5. Transverse vertical derivatives of that
singular measure need not be finite measures. Thus T6 and the resulting
one-derivative gain may not be copied to higher dimensions.

Even a proved fixed-gap Q/D estimate would remain a static auxiliary
statement. The predictable PGS36 good-receiver selections have a fixed
spatial gap at each time, but their changing selection creates an
additional chronological current. This note does not remove it or
establish communication for the original rough kinetic law.

## Sources

- SFC, blob `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`, for the exact
  reflected stable copy and its kinetic scaling.
- H. Hou and X. Zhang, *Heat kernel estimates for nonlocal kinetic
  operators*, arXiv:2410.18614v2, Theorem 1.1 and Lemma 2.2,
  <https://arxiv.org/html/2410.18614v2>, checked 21 November 2026.
  Their general relative derivative estimate alone has no T1 tail gain;
  T5--11 are the additional scalar argument here. No phase-dependent
  original-row heat kernel theorem is imported.
