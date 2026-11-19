# Independent audit of the global coefficient Jensen gap

Date: 19 November 2026 UTC. Auditor: `/root/native_law`.
Candidate: **RPI32 v1**, `notes/root_global_coefficient_jensen_gap.md`,
frozen Git blob `a78d0ff5da41a1e8a4c3ff2fc4fd29ce95cea5c3`.

**Verdict: NO_GAP_FOUND in the stated auxiliary analytic scope.** The
one-sided global coefficient coercivity, Hilbert posterior variance and
half-amplitude reverse score estimate are valid with the displayed
constant, uniformly as p decreases to one. This does not pay a physical
mark-entry face, change a fixed feature measure for free, or identify the
physical marked current with an independently averaged coefficient.

## 1. Exact minimization and constant

Write q=f b, Q=F B and a=f/F. Directly differentiating the perspective
gives

    D_Phi/F^p
      =a^p ||b||^2-2a<B,b>+[(2-p)a+p-1]||B||^2.

After division by a the a-dependent positive sum is
`a^(p-1)||b||^2+(p-1)||B||^2/a`. Its derivative has one zero,
`a^p=||B||^2/||b||^2`, and the sum diverges at both endpoints for p>1.
Its minimum is exactly `p||b||^(2/p)||B||^(2-2/p)`.
Subtracting the remaining cross term and grouping with r=2/p yields
the tangent remainder of `Psi(z)=p||z||^r`, multiplied by `||B||^(2-r)`.
There is no remaining density-ratio restriction in this step.

For a real Hilbert space and z nonzero,

    D2 Psi(z)[u,u]
      =2||z||^(r-2)||u||^2
         +2(r-2)||z||^(r-4)<z,u>^2.

Since r-2 is nonpositive, Cauchy--Schwarz gives the lower eigenvalue
`2(r-1)||z||^(r-2)`. Every point of the coefficient segment has norm
at most Lambda and scalar projection on the fixed unit vector e at
least lambda. Thus the segment avoids zero and the Hessian lower bound
is `2(r-1)Lambda^(r-2)`. Integrating with weight 1-t contributes the
factor one half. Multiplication by `||B||^(2-r)` gives

    (r-1)(lambda/Lambda)^(2-r)||b-B||^2
      >= (1/3)(lambda/Lambda)^(2/3)||b-B||^2,

because `4/3<=r<2`. Restoring `a F^p` proves the candidate's RPI3.
The proof allows signed coordinates and vector labels: positivity is
the common half-space condition, not coordinatewise positivity. The
argument takes place along one Hilbert segment and has no dimensional
constant. The stated Hilbert-valued integrals are understood in their
usual strongly measurable/Bochner sense; bounded coefficients make
all first moments below well-defined. A finite coordinate dictionary
is unnecessary.

## 2. Posterior Jensen gap, including zero densities

For a positive observed F, average the tangent remainder at (F,Q)
against the probability density k(y-x) dx. The f and q linear terms
cancel since their averages are F and Q. On a source point where f=0,
q=0, the tangent remainder equals `(p-1)F^p||B||^2>=0`; the right side
of the coefficient coercivity is zero there. Thus zero source sets
can be retained without extending b arbitrarily into the posterior.
On the remaining set the weighted coefficient square integrates to

    c_* F^(p-1) int f(x)||b(x)-B||^2 k(y-x)dx
      =c_* F^p Var_(pi_y)(b).

The posterior is the genuine f-weighted posterior. Integrating in y
and using the unit mass of k proves RPI9. For finite input potential,
all terms are integrable; otherwise the nonnegative tangent-remainder
identity is the appropriate extended formulation. In particular, the
proof never subtracts two infinite values in an application where the
candidate later assumes V(b)<infinity.

## 3. Half-amplitude covariance and finite displacements

Use the same coefficient feature at amplitudes b=a/2 and a. Semigroup
composition gives `(f_a,q_a)=(f_b,q_b)*k_b`, and the coefficient B_b
still belongs to the original convex coefficient cone. The bounded
score implies local domination of translations in each controlled
direction and justifies differentiation of numerator and denominator
where their convolution is finite. The quotient derivative is

    D B_a=E[(B_b-B_a) tensor D log k_b(y-X) | y].

The Hilbert--Schmidt norm of this rank-one integrand is the product of
the Hilbert norm and the Euclidean score norm. Cauchy--Schwarz therefore
gives `||D B_a||_HS^2 <= L_b^2 Var(B_b|y)`, with no factor equal to the
number of coefficient or derivative coordinates. RPI9 applied to the
half-amplitude channel yields exactly RPI12. A finite positive source
measure need not have a density before the first convolution. The
assumption V(b)<infinity and the positive coefficient lower bound
also imply f_b is in L^p.

For RPI13, apply the fundamental theorem of calculus along y+t z and
Jensen on t in [0,1]. The stated density-ratio bound gives
`f_a(y)^p <= R^p f_a(y+t z)^p`; translation in y then gives the full
right side in RPI13. The ratio premise is required on the domain of
integration and the whole intervening segment, exactly as stated.
There is no bound uniform in an unrestricted displacement hidden here.

## 4. Primary score input and physical scope

I independently inspected Chen--Zhang's primary PDF
`https://sites.math.washington.edu/~zchen/nonsymmetricHK-arXiv.pdf`,
arXiv:1709.04614v1. Theorem 1.1(v), displayed (1.10), printed page 3,
is the relative-gradient estimate needed here. For a constant isotropic
coefficient the spatial coefficient difference is zero, so beta=1 and
beta'=0 are admissible in the theorem's coefficient condition; its
alternative `sigma+beta>1` covers every sigma>0. The even isotropic
coefficient also meets the first-order cancellation condition at
sigma=1. Alternatively Lemma 2.4 (2.17) divided by Theorem 2.1 (2.7)
has exactly the same amplitude factor. The explicit Cauchy derivative
in the candidate has maximum `(n+1)/(2b)`, attained at radius b.

Only an independent isotropic observer kernel is used in this source
application. Neither the cited nonkinetic theorem nor the posterior
calculus asserts a density or regularity theorem for the original rough
kinetic row. The example probability feature measure with density
proportional to `min(1,|w|^2)|w|^(-d-sigma)` is finite at both zero and
infinity for 0<sigma<2. It is one fixed feature space. Changing that
measure with the observer scale, retaining a physical mark diagonal,
and paying its real entry ages remain the candidate's explicit open
interfaces.
