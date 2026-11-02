# Reconstruction of source traces, the threshold current, and affine flag weights

Date: 2026-11-02. Auditor: `/root`.
Verdict: **NO_GAP_FOUND in the displayed new interfaces**, with each
proper-class, moment and inherited-chart premise retained below.
These are auxiliary results, not an unrestricted-target resolution.

Frozen sources read in full, except the explicitly scoped WSA sections:

- TSL, `rank_tagged_entropy_sobolev_lift.md`,
  `b40786885d808701d06e2343a180cf8740c30e59`.
- PSP, `rank_source_positive_slope_partner_trace.md`,
  `6e1985caea7ba555639e514cc8fd63a542a4c393`.
- CSP, `rank_critical_source_partner_trace.md`,
  `b58ef09efbe516138f06b323d128b17725742260`.
- TNC, `rank_threshold_integrated_normal_current.md`, initial
  `d581df13982476895e1fba3eca22bbf11cbfad8a`, with the explicitly paid
  no-diagonal premise in revision `a6df6797bf4dc522d7da34c4478637094c281c0f`.
  Its separate direct audit is `ad77db38b948fca005999c9be9df06a97e1ddbe7`.
- WSA1--6, `current_whole_flag_source_exact_future.md`,
  `473f25cdd229286beddeaafb2dc8dee96d897cde`.
- MCG, `current_multiplicative_flag_affine_entropy.md`,
  `5bd1e60c5ba1d254775dabd6e8af2eb9ef7ca2df`.

CIE's complete inherited conditional-count note was also read. PPA,
MEC, CPP, WCP, PWM and the source-clock interfaces are used in their
previously audited scopes; the present checks do not silently enlarge
those scopes.

## 1. Tagged Sobolev primitives: the inverse-speed cost is paid only in CIE

TSL assumes one of CIE's stated proper coefficient classes. With its
negative exponent `a0`, choose `a<min(a0/2,1/2)` and `p=1+a`.
Writing `theta=a/a0`, Holder and the exponential crossing-count
moment bound pay

    E[L^p sum |W|^(-a)]<infinity,

using the ordinary velocity moment `2p/(1-theta)<6`. Coarea converts
this to the exact Gaussian tube estimate for
`(1+|v|+|v'|)^p |v-v'|^(-p)` under the pressure-pair measure.
The shifted spatial-level constants have polynomial growth and remain
integrable against that Gaussian. Choosing a slightly larger exponent
within the strict margins also pays the small-gap and velocity-tail
removals in the tagged secants.

The extra chart term is exactly
`q ell=Cov(T eta(V),V)/D`. Its `L1` norm tends to zero by conditional
variance and CPP; its uniform `Lp` bound uses `p<2` and the ordinary
moments. The other cofactor terms have bounded source and bounded
conditional tag values. These facts give the actual `W1p` lift and
permit the weak Jacobian passage. At regular pressure, the already
anchored endpoint has the ordinary conditional tag distribution.
Nothing identifies the other endpoint or the collapsed-pressure trace.

## 2. Compact velocity entropies have a stronger elementary bound

For `eta` supported in `[-B,B]`, its affine interpolant at zero is
globally bounded by `||eta||infinity+B Lip(eta)`. If both endpoint
values vanish it is zero; otherwise use the endpoint lying in that
compact support and the Lipschitz secant bound. PPA's derivative
formulas therefore make `C_eta circ z` locally Lipschitz. This is
the fact needed for Rademacher differentiation at ordinary source
chart points; a high-moment Sobolev embedding is unnecessary.

Ordinary bounded-rate source compensation pushes to `J dy`, so it
avoids the common Rademacher exceptional set for countably many tests.
This is an ordinary SOURCE statement, not a receiving-pressure trace.

## 3. Positive-q source trace

On PSP's retained positive-quantile-slope source set, the physical
convex potential has ordinary Hessian
`rho [[u0^2,-u0],[-u0,1]]`, with `rho=1/q`. The source is absolutely
continuous there and avoids its Alexandrov exceptional set. The
uniform quadratic remainder and convex difference quotients also
give Frechet differentiability of its gradient. Equivalently the
physical Minty inverse has an invertible differential there.

Right continuity of the TRUE post-source velocity gives
`Delta X=h(u0+w)+o(h)`. The resulting chart/rank expansions are
`Delta R/h -> w/q` and `Delta A/h -> u0 w/q`. Compact entropy
potentials can be expanded at the same source, giving
`Delta C_eta/h -> G_eta+eta(u0)w/q`. The bounded primitive source
integral has its ordinary one-sided time derivative there: its
mass-coordinate Lipschitz bound pays the continuous rank displacement,
and source compensation pays the joint time/mass differentiation
exceptional set.

For a fixed first path, the independent partner's exact Ito formula
for `eta(V')1_{X'<=X}` gives the signed crossing identity. The first
path and its actual birth time are fixed, not resampled. CIE supplies
finitely many transverse crossings; bounded jump intensity and spatial
nonatomicity exclude simultaneous velocity jumps at a crossing.

Taking the combination of tests `phi(v')` and `v'phi(v')`, then freezing
the first post-source velocity, turns the signed expression into the
positive weight `|V-V'|`. FRC's full-count/h moments pay that freezing
error. PSP's fourth-moment spatial-density localization and the WSC
replication argument pay all moments of the weighted clock/h, including
its total mass. Positivity then removes the compact test cutoff.
The resulting limit is exactly `(w^2/q)delta_(u0)` in every finite
source-Palm `Lr`, through all deterministic small ages.

## 4. Critical-q source trace and the chronological commutator

CSP additionally assumes `sigma<1` and an admissible CIE exponent
`a0<1-sigma`. The velocity then has pure-jump finite variation.
To bound its variation times the future pair count, split that count
at EACH actual future first-particle jump. Its before part is
predictable and is paid by the bounded first jump moment. Its after
part is first replaced by the conditional CIE potential at the TRUE
post-jump state, then compensated. The only singular mark integral is

    int_(|z|<=M) |z|^(-sigma)|W+z|^(-a0)dz.

It is uniformly finite precisely under the stated strict inequality
`sigma+a0<1`. The positive phase powers are paid by ordinary moments
under the actual source localization. This proves
`E sum_source TV(V;[tau,tau+h]) K_N(tau,h)<=C h` without compensating
a future-defined count as if it were predictable.

At an ordinary critical source, `Dz` is invertible while the physical
inverse has rank-one differential
`DG=J [[1,u0],[u0,u0^2]]`. The true post-source direction
`(1,u0+w)` lies outside its range. Therefore the chart displacement
divided by `h` cannot have a bounded subsequence. Invertibility of
`Dz` identifies its dominant direction as
`(-u0,1)Delta R`, so `|Delta R|/h -> infinity`. Firm monotonicity of
the physical inverse fixes the eventual sign of `Delta R` to be the
sign of the actual nonzero mark.

The compact-entropy directional derivative along this chart direction
is exactly `eta(u0)`, with the source term only `O(h)`. The new
variation/count estimate makes the freezing error divided by
`|Delta R|` tend to zero IN PROBABILITY: its quotient by `h` is tight,
whereas `|Delta R|/h` diverges. This is not a claimed pathwise product
limit. The positive weighted partner law divided by `|Delta R|`
therefore tends to `|w|delta_(u0)`, and its mass/h diverges in that
source-Palm probability sense. Again the trace is pre-source, with no
later receiving-graph conclusion.

## 5. Threshold integration really pays a full normal current

For negative hinges `eta_c(v)=(c-v)+`, differentiating MEC's secants
in the threshold produces `-1_{between}/|v-v'|`. Integration in `c`
cancels that denominator exactly. The interpolant derivative costs
only the first pressure-label moment. The actual crossing lift has
NO diagonal pair mass; that paid premise is essential, since a
diagonal extension would instead create threshold atoms.

The integrated hinge generator is half the actual conditional bracket.
Thus `T=(partial_c K_c,-S_c)` is a locally integrable three-dimensional
field with zero distributional divergence. A compact cutoff makes a
finite normal current. No CIE inverse-speed bound is needed for this
threshold-integrated construction.

The bi-Lipschitz Galilean Minty change
`(a,b,c)->(a+c(m-1),b-ct,c)` gives the three component signs
`(nonnegative,nonpositive,nonpositive)` after choosing `t<=0`.
The piecewise coefficient `B_c-c M_c` lies in `[0,1]` for each pair;
its endpoint jumps do not affect the sign or the `L1` calculation.
The physical pushforward and its positive hinge-source flux are exact.
Neither normality nor this fixed cone makes the restriction to the
Borel set `c<u` normal. The actual receiving trace/flat-departure
obligation remains.

## 6. Whole-source escape removes source selection without changing dynamics

WSA retains every actual original A-flag birth. Source/age Fubini
transfers the old hyperplane constraint along the SAME continuations.
An off-carrier birth starts a positive distance from the closed carrier.
An on-carrier birth has a transverse mark almost surely; right
continuity of its postbirth velocity and continuity of the normal on
the carrier force ZERO ALMOST-EVERYWHERE TIME OCCUPATION there for
some random positive interval. Literal absence of every visit is not
asserted. Finite source mass and an approximate-identity age kernel
then give qualitative recent carrier escape by dominated convergence.
Its receiving limit still has positive carrier mass, proving the same
fixed-R uniform-integrability contradiction without a quantitative rate.

The original decaying flag has an exact conditional future expectation
under the retained B clock, so the whole-source future reward is a
deterministic lag coefficient times that flag. REST/B future-value
jumps and their bare Palm-prior response vanish. This does not make
the flag density a smooth multiple of the old population.

## 7. Multiplicative flags give an exact scalar-affine comparison

MCG changes only auxiliary weights to `G=2^N`, with each actual birth
`b=G_pre`. Its cap is pathwise: `sum b=G-1`, hence `h n_h<=m`.
The unbounded flag has every finite moment by the fixed Poisson count;
the old postweight is exactly twice its preweight. Finite weighted
source mass, fixed-R mark moderation and the same whole-source escape
remain valid. Moment assertions retain the bounded-jump auxiliary
scope; they are not claimed for unrestricted high stable moments.

Conditional count compensation gives `mD=exp(lambda l)m` and
`nD=eta n+c_h(l)m`. Consequently

    rD=rho r+kappa(1-rho),
    rho=exp(-(1/h+lambda)l), kappa=lambda/(1+lambda h).

The centered entropy in MCG7 has second derivative

    (1-rho)(1+kappa)/[(1+r)(1+rho r+kappa(1-rho))]>=0.

Its exact mass identity gives BOTH the entropy and the physical/Student
current identities. In particular the terminal heat difference is
automatically nonpositive under every common observation. This is an
algebraic identity for the same scalar-affine pair, not the false OBL
claim about contracting an existing heat loss by another channel.

For `l<=c h`, the centered entropy and its derivatives are `O(l/h)`
in the mass norms displayed in MCG15. The actual receiving source,
exact death, state terms and both physical-time faces consequently
give the signed physical transfer `O_R(l/h^2)`. Its Student upper
transfer has the same bound because the terminal centered heat has
the favorable sign. In the reverse direction the lag derivative is
exactly `((1/h+lambda)/rho)D_psi(kappa||rD)`; retaining that positive
parameter term and BOTH lag faces pays the strip-averaged heat debt.

The same attenuation multiplies the leading physical current and
entropy. The fine individual shear remains indefinite. None of these
checks turns that exact coefficient one into a strict contraction.
