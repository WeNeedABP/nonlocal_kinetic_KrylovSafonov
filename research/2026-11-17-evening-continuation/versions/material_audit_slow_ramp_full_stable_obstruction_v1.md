# Independent audit of the slow-ramp full-stable current obstruction

Date: 2026-11-17 UTC. Auditor: `/root/material_time`.
Identifier: **ARMP28**, version 1.
Verdict: **NO_GAP_FOUND in the stated all-prior current diagnostic.**

Audited source: `../notes/product_slow_ramp_full_stable_current_obstruction.md`,
RMP28 v1, exact blob `395b175c7394ad1bfad3208cd4f13389b314b9e2`.
The complete source was read and its Fourier coefficient, actual finite
prior limit, full stable tails and scope were independently reconstructed.
No native time-strip counterexample or target refutation is established.

## 1. First variations and the exact periodic source

For `R(a,b)=a Psi(b/a)`, differentiation gives

    R_0=Psi(r)-r Psi'(r),       R_1=Psi'(r).

Under RMP1, at `r=t_n g`, division by `Psi_n(t_n)` gives the limits
`R_0/Psi_n(t_n)->(1/2)sqrt(g)` and
`t_n R_1/Psi_n(t_n)->(1/2)/sqrt(g)`, uniformly for g in the
fixed positive compact interval enforced by RMP10. Only this C1
regular variation is needed for the final periodic current limit.

With `q=qbar-c cos v` and `f=b cos v+cos(2v)`, direct multiplication is

    q f = -cb/2 +(qbar b-c/2)cos v
          +(qbar-cb/2)cos(2v) -(c/2)cos(3v).

For the actual variance-two Gaussian, let `A_m=exp(-m^2)`.
The full stable operator with sigma=1 has multiplier
`-c_sigma |m|`. Consequently

    Y_0=c_sigma c A_1 cos v,
    H=-c_sigma[(qbar b-c/2)A_1 cos v
               +2(qbar-cb/2)A_2 cos(2v)
               -(3c/2)A_3 cos(3v)].

This is the full stable forward source `S(g_2*(q mu))`; no local
diffusion approximation or mark cutoff occurs. For the monomial
entropy the resulting current is exactly RMP4.

## 2. Expansion and strict sign

Expand `g=1+delta G`. The coefficient of Y_0 at first order cancels
because `(1-theta)theta+theta(theta-1)=0`, and the remaining first
order term has mean `theta H=0`. At second order one obtains

    theta(1-theta) delta^2
      [(1/2) average(G^2 Y_0)-average(G H)].

The only term contributing to `average(G^2 cos v)` is the cross
term. The identity `average(cos^2 v cos(2v))=1/4` gives

    (1/2) average(G^2 Y_0)
       =c_sigma c b A_1^2 A_2/4.

Orthogonality in the other term gives

    -average(G H)=c_sigma[
       (b A_1^2/2)(qbar b-c/2)
          + A_2^2(qbar-cb/2)].

Thus the factor 2 from the stable mode two and the factor 1/2 from
its cosine-square average cancel exactly. With qbar=5, c=4, b=1/5,

    T=(1/5)e^(-6)-(1/10)e^(-2)+(23/5)e^(-8),
    10 e^8 T=46+2e^2-e^6<0.

The last sign follows, for example, from e^2>4 and the strict
increase of `x^3-2x-46` for x>=4, where its value is already 10.
The analyticity in delta holds uniformly on a sufficiently small
interval because g stays positive. Hence a strictly negative
second coefficient proves the existence of a fixed positive delta
with negative exact current; a numerical remainder estimate is
not needed for the existential assertion made in RMP8.

## 3. Finite priors and the full-tail limit

For each fixed n, the two compact flat priors have pointwise ratio
bounds after Gaussian convolution, since their unconvolved densities
are bounded above and below by the stated fixed multiples of one
another. Therefore both first variations are bounded everywhere by
finite constants depending on n but not on R. Their Gaussian
backprojections have uniformly bounded C2 norms. The even stable
generator of each backprojection is bounded by its second-derivative
norm on |w|<=1 and its supremum norm on |w|>1, so RMP11 is an
absolutely convergent pairing for every finite R and n.

One can take the bulk distance `l_R=sqrt(R)`. On a region separated
from the support endpoints by a fixed multiple of l_R, the observed
ratios converge uniformly to the periodic ratios, with Gaussian
errors. This gives uniform convergence of first-variation values
for the fixed n. Gaussian backprojection then gives convergence of
their derivatives through order two on a smaller bulk region.

For a generator comparison at a bulk point, marks |w|<=1 are bounded
by the C2 difference, marks 1<|w|<=l_R/2 by the uniform value
difference, and marks |w|>l_R/2 by the bounded tests times
`C l_R^(-sigma)`. Each error tends to zero. The omitted endpoint
layer has prior mass `O(l_R/R)` and the generator is uniformly
bounded there, so its entire contribution vanishes. The remaining
long-interval average converges to the period average. This verifies
the flat-background limit with all large-mark gains retained.

Only after that fixed-n limit is taken is RMP1 used. The periodic
sources are smooth, fixed functions, so uniform convergence of the
normalized first variations suffices to pass to the limit in their
pairings. The entropy converges by the first half of RMP1. The
limiting denominator is `average sqrt(g)>0`, and the limiting
numerator is strictly negative. A diagonal choice of finite R_n
therefore yields RMP13. No uniform-in-n bound on endpoint slopes,
third derivatives, or flat-limit errors is required.

## 4. Rescaling and balancing

Under the spatial rescaling v=z/R, the prior support becomes [-1,1],
the actual observation variance becomes `2/R^2`, and the row becomes
q(Rv). The entropy integral is invariant under the common coordinate
change. Stable homogeneity multiplies the current by R^sigma, while
the Gaussian leverage kappa^sigma is multiplied by the same factor.
The normalized obstruction is consequently unchanged.

For the balancing construction, add exactly the missing color-one
mass on a disjoint spatial slice and apply a COMMON normalization
to the two colored measures. The original rare ratio on the first
slice is preserved and the global masses become equal. A small
positive spatial Gaussian variance decouples the slices in the
limit. At each fixed n and R the first variations are bounded and
their velocity-backprojection C2 bounds are independent of the
spatial observation width. Dominated convergence in the full stable
pairing is therefore legitimate. The pure slice contributes zero
entropy and zero current in the decoupled limit. This is sufficient
for the source's assertion about balanced compact color cores alone.

For the generic contrast parameter r=c/qbar and b=r/4, the second
coefficient divided by qbar is

    e^(-8)+r^2[(1/16)e^(-6)-(1/32)e^(-2)-(1/8)e^(-8)].

It is negative on a fixed neighborhood of r=1. Analytic remainders
are uniform there for a sufficiently small fixed delta, giving the
stated growth proportional to the large but fixed contrast. A
backward common Gaussian heat derivative of a concave degree-one
entropy is nonpositive, so it cannot reverse the adverse physical
sign. The note correctly leaves the exact kinetic horizon
normalization to any proposed application.

## 5. Exact scope

RMP28 disproves a uniformly vanishing ALL-prior Gaussian current
clock for entropy families satisfying RMP1. It is already sufficient
to keep the structural tuple fixed at sigma=1, lambda=1, Lambda=9.
For any fixed structural coefficient C, a proposed bound of size
`C(p_n+M_n^(-2)) kappa^sigma E` tends to zero, whereas the constructed
normalized adverse current stays strictly positive.

The assumptions are not claimed for every bounded-slope concave
entropy. A nonslow transition need not satisfy RMP1. The example
also does not realize the native almost-bit error, material
variation, transport and full jump budgets on a time strip. The
rare overlapping physical color mass can be much larger than the
native alpha. The compact-support and balanced-mass variants do
not repair that missing temporal hypothesis. A native transition
estimate may still exploit it, and the source explicitly retains
that possibility. Nothing in this audit upgrades the diagnostic
to a refutation of the classical target.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
