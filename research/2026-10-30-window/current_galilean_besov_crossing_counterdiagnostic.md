# Galilean time-erased Besov bounds and cross clocks still allow singular ranks

Date: 2026-10-30. Author: /root/sharp_current.
Status: explicit diagnostic, independently checkable. This is a FREE
kinetic law with K=0, not an actual full-stable law or a target
counterexample. It strengthens the inherited PCT4 diagnostic precisely
for the new BWT and WOC interfaces.

Inputs being compared: BWT,
cutoff_time_erased_bv_weight_translation.md,
da63e78f05fe42bc9ff150ccdb7eb21534c76419; WOC,
current_weighted_opposite_pair_collision_clock.md,
307f79ccc1c74abd0584eca679ea520896a4edf3; and PCT4,
pair_crossing_rank_trace_budget.md,
4496347fca0cc83cc55134fe1ed5e38ebd7a7ae0.

## GBC1. Fully specified nonatomic inputs

Let C be the base-16 Cantor set with digits 0 and 15, and let nu_C be
its equal Bernoulli Cantor probability. Its dimension is

    d_C=log(2)/log(16)=1/4.

The cylinder-interval calculation gives the uniform concentration
nu_C([z-r,z+r])<=C r^(1/4), 0<r<=1. The product C x C has Hausdorff
dimension 1/2: coverings by its 4^n scale-16^(-n) cylinder squares
already give the upper bound that is all this note needs.

Choose a dense sequence of rational shifts q_n with |q_n|<=n, and set

    nu_A=sum_(n>=1)2^(-n) (q_n+.)_# nu_C,
    A_carrier=union_(n>=1)(q_n+C).

Then nu_A is nonatomic, supported on the Lebesgue-null F-sigma set
A_carrier of dimension 1/4, has full support R, has every finite
moment, and has the same uniform 1/4 concentration exponent.

For tag zero take independent A~nu_A and V~1+nu_C, so 1<=V<=2.
For tag one take independent B~nu_A and W~-1-nu_C, so -2<=W<=-1.
The two complete path laws are independent, and

    X_t^0=A+tV,         X_t^1=B+tW.                 (GBC1.1)

Each velocity is a bounded cadlag martingale, constant in time and
nonatomic. Each spatial marginal is nonatomic and has full support at
every deterministic time. On every fixed finite interval the marginal
velocity concentration has a positive power, uniformly in its center;
it can be put in the numerical form r^theta t^(-theta/sigma) with a
horizon-dependent constant and any theta<=1/4. This is ONLY an
unconditional concentration statement. Conditional restart PTC fails:
after revealing the past the future velocity is a point mass.

## GBC2. A readable spatial tag and singular crossing times

Let S_1=-1-C and define the Borel spacetime carrier

    E_1={(t,x): x in A_carrier+t S_1}.

On every compact time interval it is a countable union of compact
images of (time interval) x (q_n+C) x S_1. Tag-one paths lie in E_1 at
every time. For a fixed tag-zero path (a,v), its times in E_1 belong to

    union_(n>=1) { (b-a)/(v-w): b in q_n+C, w in S_1 }.

Since v-w>=2, the displayed map is Lipschitz on each compact product.
Its image has Hausdorff dimension at most 1/2 and therefore zero
Lebesgue measure. Thus tag-zero occupation gives E_1 zero mass.
The function chi=1_(E_1) is an immutable spatial decoder dt-almost
everywhere for the equally weighted mixture of the two path laws.

Conditional on any tag-zero path (a,v), the crossing time with an
independent tag-one path is

    tau=(B-a)/(v-W).                                (GBC2.1)

Its law is nonatomic, since conditional on W the variable B is
nonatomic. It is singular, by the same dimension-1/2 carrier above.
It charges every nonempty open time interval: for every W the
corresponding B interval is nonempty, and nu_A has full support.
Consequently

    t -> P(X_t^1<=a+vt)=P(tau<=t)

is continuous, strictly increasing and singular BV on every nontrivial
time interval. Strictly positive bounded terminal weights on the
reference path preserve all three properties. The reverse cross-rank
has the corresponding decreasing singular-BV behavior.

## GBC3. The strongest possible opposite-pair clearance and clock bounds

For every pair of paths, under ANY coupling,

    |V-W|>=2,
    inf_t (|V-W|+|X_t^0-X_t^1|^(1/(1+sigma)))>=2.

Every pair crosses exactly once on the full real time line, and at
most once on a fixed interval. For the Gaussian kernels of WOC,

    sup_e int_J phi_e(X_t^0-X_t^1)dt <=1/2,
    sup_e int_J phi_e(X_t^0-X_t^1)|V-W|dt <=1.

These are pointwise bounds, already with weights one. Hence the WOC
conclusions and any positive-product-weight version hold, while the
conditional crossing-time measures are singular. The associated
spatial mass and current measures are finite normal currents on every
compact strip and satisfy their exact free continuity equations.

## GBC4. Uniform Galilean TV/Besov estimates for EVERY future weight

Fix either tag, a zero-extended BV time weight a on [0,T], any real
Galilean slope c, a bounded velocity function b, and any terminal
path weight H with |H|<=1. The path is determined by its initial
(A,V), so H is an arbitrary bounded measurable function of those
variables. Define

    m(E)=E[H int_0^T a(t)b(V)1_E(A+t(V-c))dt].

For 0<r<=1 use the same smooth even off-slab cutoff chi as BWT and
replace m by

    j_r(E)=E[H int_0^T a(t)b(V)chi((V-c)/r)
                                  1_E(A+t(V-c))dt].

The concentration of V gives, uniformly in c and H,

    ||m-j_r||_TV <=C||b||_infinity ||a||_1 r^theta,
                  theta=1/4.                       (GBC4.1)

For compact smooth phi, an ordinary integration by parts in time gives

    int phi' dj_r
      =-E[H b(V) chi((V-c)/r)/(V-c)
                         int phi(A+t(V-c)) Da(dt)].

The zero extension includes both endpoint terms. Thus

    |D j_r|(R)<=C||b||_infinity |Da|(R) r^(-1).

As in BWT4, j_r has a BV L1 density. Its TV approximation to m shows
that m has a density, and

    ||translation_z m-m||_TV
      <=C||b||_infinity A(a)[r^theta+|z|r^(-1)]
      <=C||b||_infinity A(a)|z|^(theta/(1+theta)).   (GBC4.2)

The constants are uniform in every Galilean slope and every bounded
future path weight. Here theta/(1+theta)=1/5. One may decrease theta
to any positive value below min(1/4,sigma) to match BWT's initial-layer
convention; the free exponent theta/(1+theta) is then still stronger
than BWT's theta/(theta+1+sigma) at that same theta.
The same argument proves the corresponding small-set mass bound and
weak-L^(1+theta) estimate. Adapted bounded FV path weights are also
allowed: integration by parts adds only
C r^(-1)||a||_infinity E TV(B), exactly as in BWT5.

Thus uniform time-erased Galilean TV regularity for arbitrary future
weights, positive-power velocity concentration, full spatial support,
nonatomic marginals, finite normal currents, and the strongest uniform
opposite-pair clocks are simultaneously compatible with readable tags
and singular conditional rank variation.

## GBC5. The exact missing actual-law input

This example has no nonzero velocity jumps, no fresh full-density
receiver source, and no conditional restarted stable production. It
does not satisfy the ancient sharp-field hypotheses or their original
PDE. In particular it cannot be used against the authoritative Holder
claim, NCF, or a theorem genuinely using the actual lower jump bound.

Its limited purpose is to prevent a false combination of the new BWT
norm estimate with WOC's weighted crossing clocks. Those two conclusions
alone, even with the extra properties listed above, do not yield rank
absolute continuity. A successful next step must use a further
conditional consequence of the full stable jump law and its genuine
receiving marks, or retain additional sharp-field structure.
