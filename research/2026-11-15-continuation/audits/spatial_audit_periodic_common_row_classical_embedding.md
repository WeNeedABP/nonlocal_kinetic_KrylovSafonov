# Audit of the periodic common-row classical target embedding

Date: 2026-11-15 UTC. Auditor: `/root/spatial_trace`.

Candidate: `../notes/periodic_common_row_semigroup_test_has_an_exact_classical_target_embedding.md`,
PCE version 1, exact Git blob
`ab7ecc18574eee16d6f37e6dcba8f79477cb04be`.

Verdict: **CHECKED / NO_GAP_FOUND** for the stated continuum reduction,
smooth periodic classical realization, and discrimination-to-oscillation
implication. The note constructs no continuum separating sequence.
The finite-grid experiment and its optimization are outside this audit.

## 1. Complete operator and target conventions

The velocity torus is used only to construct bounded smooth exterior
values. The physical mark integral in PCE2 still ranges over ALL of
R^d with the original stable measure. Partitioning this mark space into
translated fundamental cells gives PCE3. For a small exclusion radius
epsilon<R, only the central cell intersects the excluded physical ball.
Thus the principal value is exactly the central stable singularity;
all other periodized summands are regular near zero and summable.
The half-open choice of cell changes only null boundaries.

The kernel q is a smooth function of the torus mark. Its evenness under
torus negation gives `q(pi_R(-w))=q(pi_R w)` for every physical mark.
Consequently PCE6 has precisely the target's increment evenness and
the same fixed stable upper/lower constants. Source--receiver symmetry
is neither used nor introduced.

The time convention is correct. If `u(s)=P_(s,T)phi`, then
`partial_s u+A_su=0`; hence `U(r)=u(T-r)` satisfies
`partial_r U=A_(T-r)U`. Reflecting only x gives
`partial_r f+b(pi_R v).grad_x f=L_(tilde q)f`.
Since b=v on B1, this is the exact target equation on its required
velocity bases, with h=0. The target does not impose that equation
outside B1_v, although it retains all those bounded values in the
receiving integral. PCE uses that distinction correctly.

The extra simulation-time extension before zero affects f at the
remaining required target times but does not change `P_(0,T)phi`.
Position periodicity supplies a global smooth function and adds no
boundary condition to the local target. Positivity and contraction
give the exact bounded-solution norm needed on the target's full
velocity domain.

## 2. Energy construction and the nondivergence commutators

For a symmetric physical cutoff, expand
`2u(v)[u(v+w)-u(v)]` as the difference of squares minus the squared
increment. Translation of the periodic base variable then gives

    int u L_q u
       =-1/2 int int q(v,w)|Delta_w u|^2 nu(dw)dv
          +1/2 int W_q(v)u(v)^2dv.

This is exactly PCE13. Pairing w and -w in W_q produces
`q(v-w,w)+q(v+w,w)-2q(v,w)`. Because the original q is even in
its mark, this is a second difference only in its source-v argument.
Its magnitude is bounded by `C_q|w|^2` at small marks. Thus W_q is
bounded for each fixed smooth q, and the full tail is integrable.
The lower bound on q controls the torus H_v^(sigma/2) seminorm.

For PCE14, the transformation `(v,w)->(v+w,-w)` preserves the physical
mark cutoff and the periodic base integral. Evenness of a gives the
displayed bilinear difference identity. Split

    a(v+w,w)u(v+w)-a(v,w)u(v)
       =a(v+w,w)Delta_w u+[a(v+w,w)-a(v,w)]u(v).

The first term is bounded by the two fractional seminorms. For the
second term, Cauchy--Schwarz and
`|a(v+w,w)-a(v,w)|<=C_a min(|w|,1)` give an L2 norm of u times
the fractional seminorm of z. The integral of
`min(|w|^2,1)|w|^(-d-sigma)` is finite for every `0<sigma<2`.
This verifies PCE14 after integration in x as well.

Mixed derivatives commute with the periodic receiving shift. Therefore
the differentiated generator has exactly the principal term and the
coefficient commutators stated in the note. For total derivative order
m and a nonzero coefficient derivative gamma, the remaining factor has
full order at most m-1. Its additional velocity fractional order
sigma/2 is strictly less than one, so

    ||D^(beta-gamma)u||_(L2_x H_v^(sigma/2))
                                      <=C ||u||_(H^m_(x,v)).

Young's inequality absorbs the top-order velocity seminorm in each
bilinear term into the principal coercivity. Transport has no
nonzero x-divergence, and every nonprincipal b-commutator has total
order at most m. Hence PCE15 closes, with finite constants allowed
to depend on the individual smooth row and transport derivatives.

Fourier Galerkin projection is self-adjoint and commutes with all the
derivatives used in the energy identity. Its finite-dimensional
equations therefore inherit the same estimates. Bounds at all m,
together with the equation's lower-Sobolev time derivative bounds,
give a smooth phase solution and the classical time derivative after
passage to the limit. Repeating the equation yields the stated smooth
realization for smooth time-dependent coefficients. The L2 bound gives
uniqueness. The pointwise maximum principle is then legitimate and
gives positivity, preservation of constants, and sup-norm contraction.

Smooth periodic data are uniformly dense in the continuous functions.
Contraction extends the evolution to that space, and positivity plus
constant preservation gives probability transition measures by Riesz
duality. Uniqueness gives their composition law. This supplies one
common evolution for both colors; no weak-law gluing or uniform
derivative estimate along a candidate sequence is needed.

## 3. Discrimination, smooth payoff, and fixed target tuple

Write `mu=mu_0+mu_1` and `a_i=dmu_i/dmu`. Then `a_0+a_1=1` and
`|a_0-a_1|<=1`, so

    D<=int |a_0-a_1|dmu=2 TV,
    2 TV<=sqrt(mu(1)D)=sqrt(2D).

These identities require no densities with respect to spatial Lebesgue
measure. The Hahn-set approximation by disjoint compact sets is valid
for finite regular Borel measures on the torus. Continuous separation
and smooth periodic approximation therefore give PCE9, with the small
rescaling needed to keep sup norm at most one.

Taking epsilon=D/2 gives an eta-average semigroup difference at least
D/2. Hence at some velocity in the support of the interior receiver
the same difference is at least D/2; the optional strictly-smaller
version also suffices. The ONE spatial payoff selected in PCE9 yields
the ONE smooth classical function used for both target points. At
target time r=T, PCE4 evaluates precisely `P_(0,T)phi`. Reflection
preserves the spatial distance, and translation of the common chart
places both points inside B_(1/2). The initial velocity restriction
places the common v_* in the required interior velocity ball.

The quantifier PCE12 is correct. A counterexample needs one fixed
`(d,sigma,lambda,Lambda)` and failure of every positive structural
Hölder exponent, not merely one candidate exponent. A fixed positive
lower discrimination as delta tends to zero would suffice. Conversely,
the target applied to all smooth payoffs gives the claimed structural
power upper bound in probability TV by duality and eta integration.

## 4. Remaining gate

The discrete optimizer does not yet provide a sequence for PCE12.
Small-mark quadrature, the compact initial receiver, and the smooth
transport replacement each need their stated continuum justification.
Neither positivity of a finite-grid scheme nor an adjoint derivative
check certifies a uniform lower bound for the full continuum operator.
PCE correctly preserves these obligations and claims only the exact
realization/reduction.

Fixed research window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
