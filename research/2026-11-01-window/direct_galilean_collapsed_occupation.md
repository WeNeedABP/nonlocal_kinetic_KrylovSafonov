# Quantitative time-collapsed occupation in every Galilean frame

Date: 2026-11-02, within the fixed research window.
Author: `/root/direct_route/audit_ock`.
Status: proved in dimension one. The theorem erases physical time and
does not assert joint `dt dx` occupation regularity.

Inherited comparison: `source_moving_frame_coarea.md` (MFC) already gives
qualitative pathwise absolute continuity of the time-erased projection
under every past-known AC frame. The present result is a quantitative
Lorentz/Krylov refinement for constant slopes, using buffered velocity
PTC and the bounded product-Ito test. The local inventory contained no
copy of the displayed quantitative bound.

## GCO1. Hypotheses and a weighted L-infinity density

Let `(X,V)` be an actual conservative one-dimensional adapted kinetic
law with `X'=V`, cadlag V, no continuous velocity martingale, zero
symmetric-truncation drift, and an increment-even stable upper row.
On a buffered interval I, suppose the paid velocity concentration is

    sup_z P(|V_t-z|<=r)<=C r^beta,     t in I, 0<r<=1,
    beta>0.                                         (GCO1)

The lower-active class supplies this estimate; the weighted argument
below uses only the upper row. Choose one bounded smooth odd increasing
function psi equal to the identity on `[-1,1]`. Uniformly in the slope
`c in R`, its actual collision generator and jump bracket rates are
bounded by structural constants.

Put `D_t=X_t-c t`, `Y_t=psi(V_t-c)`, and, for nonnegative smooth compact
phi, let `F(x)=integral_(-infinity)^x phi(y)dy`. The product formula gives

    E integral_I psi(V_t-c)(V_t-c)phi(D_t)dt
      =E[Y_b F(D_b)-Y_a F(D_a)]
          -E integral_I F(D_t)L_t psi(V_t-c)dt.      (GCO2)

The martingale term has mean zero: F is bounded and the bracket rate of
the bounded smooth velocity test is bounded. If needed, first localize
the paths; the left integrand is nonnegative, so Fatou proves the bound
without a velocity moment. Thus

    E integral_I psi(V_t-c)(V_t-c)1_E(D_t)dt
                              <=C(1+|I|)|E|         (GCO3)

for every Borel spatial E, uniformly in c. Extension from smooth tests
is by domination of the resulting positive locally finite measure.
The weighted measure may have infinite total mass on all of R; its
local L-infinity density bound is what is asserted.

## GCO2. Lorentz and strong Lq bounds after time is erased

Let

    bar rho_(I,c)(E)=E integral_I 1_E(X_t-c t)dt.

For `0<epsilon<=1`, monotonicity of psi gives
`psi(w)w>=epsilon^2` whenever `|w|>epsilon`. Splitting the occupation
and using GCO1--3 yields

    bar rho_(I,c)(E)
       <=C |I| epsilon^beta+C(1+|I|)epsilon^(-2)|E|. (GCO4)

In particular the measure is absolutely continuous. Let its density be
`r_(I,c)`, and put `r_*=1+beta/2`. If `h=|I|<=1`, optimization, together
with the total mass h, gives

    bar rho_(I,c)(E)<=C h^(1/r_*) |E|^(1-1/r_*),
    ||r_(I,c)||_(L^(r_*,infinity))<=C h^(1/r_*).      (GCO5)

For sets larger than h use the total mass bound; for smaller sets the
optimizer in GCO4 lies below one. The weak bound and `||r||_1=h` imply

    ||r_(I,c)||_q^q<=C_q h,       1<q<1+beta/2,      (GCO6)

uniformly over slopes and buffered windows. For example, split the
distribution-function integral at the fixed intersection of
`h/lambda` and `C h/lambda^(r_*)`. This proves the exact h scaling.

## GCO3. Fixed rational observation after the same time collapse

Form the finite measure of `(X_t-c t,V_t)` averaged over I, and then
convolve only its velocity coordinate with any probability kernel
`p in L^q`; the fixed rational p_R is an example. Disintegrate the
unobserved collapsed measure as `r_(I,c)(x)dx pi_x(dv_0)`. Its observed
density is

    f_(I,c,R)(x,v)=r_(I,c)(x) integral p_R(v-v_0)pi_x(dv_0).

Fiberwise Young's inequality gives

    ||f_(I,c,R)||_(L^q(dx dv))^q
       <=||p_R||_q^q ||r_(I,c)||_q^q<=C_(q,R) h.     (GCO7)

No conditional velocity density or velocity moment is used. Physical
time has already been integrated out on both sides of GCO7.

## GCO4. Bounded-variation time weights with their mass retained

For a nonnegative deterministic BV weight w supported in the buffered
interval, define

    M=integral w(t)dt,
    K=||w||_infinity+Var(w)+M.

Apply the product formula to `w(t)Y_t F(D_t)`. Its endpoint and BV terms
are bounded by `C K ||phi||_1`, while the small-velocity part is bounded
by `C M epsilon^beta`. Repeating the optimization gives

    ||r_(w,c)||_(L^(r_*,infinity))^(r_*)<=C M K^(beta/2),
    ||r_(w,c)||_q^q<=C_q M K^(q-1),       1<q<r_*.   (GCO8)

The zero-mass case is immediate. Signed BV weights are controlled by
their absolute values. Arbitrary bounded measurable scalar time weights
are also allowed, with the weaker bound obtained by domination by
`||w||_infinity bar rho_(I,c)`. These are estimates of spatial densities
after time collapse; they do not identify an arbitrary current-time
source with a scalar time weight.

## GCO5. Conditional restart and source-time tags

Now use the full lower-active conditional velocity PTC. Let S be a bounded
stopping time, let c be finite and F_S-measurable, and consider a delayed
window `[S+ell,S+ell+h]` inside the horizon, with `0<ell,h<=1`. The same
product argument holds conditionally on F_S, and the conditional
concentration bound is

    P(|V_(S+u)-c|<=epsilon | F_S)
           <=C epsilon^beta ell^(-beta/sigma),    u>=ell. (GCO9)

Use the relative frame `X_(S+u)-c u`; its known translation compared
with `X_t-c t` is immaterial. SCALE the bounded velocity test to
`b=ell^(1/sigma)`: take `Y=psi((V-c)/b)`. Stable scaling gives
`|L Y|<=C b^(-sigma)=C/ell`, whereas `||Y||_infinity<=C`.
For `epsilon=b z`, `0<z<=1`, its positive transport weight satisfies

    psi((V-c)/b)(V-c)>=b z^2  whenever |V-c|>b z.

The conditional product estimate and GCO9 consequently give

    rho(E)<=C h z^beta+C (1+h/ell)b^(-1)z^(-2)|E|.

Its mass is h. The same Lorentz interpolation as before yields a
version of the conditional collapsed density r satisfying

    ||r||_q^q<=C_q h ell^(-(q-1)/sigma)(1+h/ell)^(q-1),
                                      1<q<1+beta/2. (GCO10)

In particular, when `h<=ell`, the last factor is bounded. This scaled
test improves the earlier fixed-test power `ell^(-2(q-1)/sigma)`.
Countable test families and conditional monotone convergence justify a
common measure version; simple approximations handle the F_S-known c.

For an event A in F_S, taking the mixture with weight `1_A` gives an
unconditional Lq norm at most

    C_q P(A) h^(1/q) ell^(-(q-1)/(sigma q))
                                (1+h/ell)^((q-1)/q). (GCO11)

The linear tag probability uses the uniform CONDITIONAL estimate, not
an illicit future-conditioned compensator. For a nonnegative BV time
weight w in this delayed window, put `M=integral w` and
`K_ell=||w||_infinity+Var(w)+ell^(-1)M`. The same proof gives

    ||r_w||_q^q<=C_q M ell^(-(q-1)/sigma)K_ell^(q-1).

Future tags are not covered by these bounds.

### Exact justification of the stopping-time input

The inherited source `source_power_terminal_projection_concentration.md`,
blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`, expressly states the
stopping-base version in PTC1 and proves the concentration recursion for
arbitrary predictable rows and arbitrary initial laws. The extension
needed here also follows directly from that unconditional theorem, as
follows; no strong Markov assumption is needed.

Fix a deterministic future length H and assume `S<=T-H` almost surely.
Use the shifted filtration `G_u=F_(S+u)` on `[0,H]`. Optional stopping
of the original smooth-test and finite-annulus compensated martingales
shows that `U_u=V_(S+u)-c` is a cadlag semimartingale for this filtration,
with shifted predictable compensator
`K_(S+u)(w)dw du`, the same stable bounds, no continuous martingale part,
and zero symmetric-truncation drift. Subtracting the G_0-measurable
constant c changes none of those characteristics. Starting at V_S uses
the post-stopping state, so a jump at S is not counted again.

For ANY event A in F_S of positive probability, conditioning the shifted
law on A is an initial conditioning in G_0 and preserves its compensated
martingale identities and the same characteristic bounds. Apply the
unconditional PTC theorem to this shifted, initially conditioned law at
elapsed deterministic time u, with target zero. Its arbitrary initial
law is allowed by PTC1. The resulting estimate is uniform in A; therefore
the defining property of conditional expectation gives

    P(|V_(S+u)-c|<=r | F_S)
          <=min(1,C(r/u^(1/sigma))^beta)           almost surely.

This argument avoids disintegrating the entire future filtration. The
conditional spatial measure used above can be constructed from a
countable family of real-valued distribution tests. Taking `H=ell+h`
proves GCO9 on the delayed window, and `H=h` suffices for GCO6 below.
If S does not satisfy the horizon bound globally, restrict once to the
F_S-measurable event `{S<=T-H}`. No estimate is applied after the original
horizon and no future-dependent shortening or source conditioning is
introduced.

## GCO6. A no-delay conditional spatial Krylov estimate

Take

    1<q<1+min(beta/2,sigma),
    theta=[1-(q-1)/sigma]/q>0.

Decompose `(S,S+h]` into the delayed dyadic windows
`[S+2^(-j-1)h,S+2^(-j)h]`. Their conditional spatial Lq norms from
GCO10 are bounded by `C(2^(-j)h)^theta`. Minkowski and the geometric
sum therefore show that the entire conditional collapsed measure has
Lq density of norm at most `C_q h^theta`. Equivalently, for any fixed
nonnegative spatial test phi in L^(q'),

    E[integral_0^h phi(X_(S+u)-c u)du | F_S]
                         <=C_q h^theta ||phi||_(q'). (GCO12)

There is no delay in this estimate and no moment assumption on the
initial state. A source-time event may again multiply it through the
conditional expectation. It controls fixed spatial tests after a genuine
restart. It is not a Krylov estimate for arbitrary Borel functions of
the current pair `(t,X_t)`.

## GCO7. Exact distinction from joint spacetime regularity

MFC already isolates the missing disintegration: after a slope and
spatial-coordinate projection is made regular, the conditional TIME
kernel along those lines need not be absolutely continuous. The estimates
above do not silently replace that kernel by dt.

The inherited FCS example makes the unconditional non-implication fully
concrete. Take independent initial Cantor variables X_0,V_0 of dimension
`d_0<1/4`, and run `X_t=X_0+t V_0`, `V_t=V_0`. Its zero row satisfies
every stable upper bound, and its velocity marginals satisfy a uniform
Frostman estimate with beta=d_0. Hence GCO1--4, including all Galilean
slopes, time windows, BV time weights, and collapsed rational Lq bounds,
apply to it.

Nevertheless `X_t` is carried by `C+t C`, of dimension at most `2d_0<1`,
for every t. The joint carrier is the compact image of `I x C x C` under
`(t,x,v)->(t,x+t v)` and has zero dt dx measure by Fubini. Its full
spacetime occupation is singular, as is its CURRENT rational-observed
phase occupation. This is not a counterexample to the stable lower-floor
problem. In particular it fails GCO9 after conditioning on its initial
history, because its future velocity is then deterministic.

GCO5--6 retain genuine lower-active conditional chronology and are
therefore stronger than that diagnostic. An additional argument is still
needed to turn them into control of arbitrary current-time Borel source
sets; no such conversion is supplied here.


## GCO8. A further endpoint improvement when sigma is below one

For `0<sigma<1`, the delayed argument permits the larger range
`1<q<1+beta/(1+sigma)`, with exactly the powers in GCO10--11. At the
splitting scale `epsilon=b z`, use `Y=psi((V-c)/(b z))` instead of
`psi((V-c)/b)`. Its transport weight outside the small-velocity set is
at least `b z`, and its generator is bounded by `C ell^(-1)z^(-sigma)`.
Thus

    rho(E)<=C h z^beta
              +C b^(-1)[z^(-1)+(h/ell)z^(-1-sigma)]|E|
           <=C h z^beta+C (1+h/ell)b^(-1)z^(-1-sigma)|E|.

Lorentz interpolation now has endpoint `r_*=1+beta/(1+sigma)`.
Its q-norm scaling is still `h [(1+h/ell)/b]^(q-1)`, proving the
claim. Combining both tests, put `kappa=min(2,1+sigma)`; the no-delay
conditional estimate holds for

    1<q<1+min(beta/kappa,sigma),
    theta=[1-(q-1)/sigma]/q>0.

The inherited PTC proof chooses beta<sigma, so its native beta makes
the second restriction automatic. This refinement is only of the
collapsed/conditional spatial estimate, not of its joint-time scope.

For the unconditional buffered bounds, the same test at scale epsilon
has upper-row cost `C(1+h epsilon^(-sigma))` and exterior transport
weight epsilon. For epsilon<=1 and h<=1 it gives

    rho(E)<=C h epsilon^beta+C(1+h)epsilon^(-1-sigma)|E|.

Consequently GCO5--8 also hold with the enlarged endpoint
`r_*=1+beta/(1+sigma)` when sigma<1, and in particular the buffered
strong bound remains `||r||_q^q<=C_q h` throughout that range. For BV
weights replace `1+h` by K as in GCO4: the weak-norm bound is then
`||r_w||_(r_*,infinity)^(r_*)<=C M K^(r_*-1)`, and the strong bound
remains `C_q M K^(q-1)`. Thus this section consistently permits
`r_*=1+beta/kappa` in all the time-collapsed statements.
