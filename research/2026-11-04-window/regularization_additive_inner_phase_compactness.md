# Phase occupation and spatial compactness with an additive inner driver

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Abbreviation: AIC. Status: complete auxiliary candidate; audit requested.

Inputs: TJK `bfce06ef4905bb8bc576904d68816798a19d95c0`, audited in
`c45fd495cb6c1738452cfe7cb2ebb920344a061d`; TSCM
`0d081b2bb06b2aa63c3e4bc5db7c564ac232c010`, audited in
`e390aec87ba71315049adc0efed8ba4482ffc7cb`; BMK
`d9479933fac674a83de5cc395096947959744770`.

This extends TJK's density/compactness mechanism to an infinite-activity
ADDITIVE inner component. The new assertion is an occupation power
bound and strong spatial compactness. Fixed-core communication itself
already has earlier no-outer-jump and completion mechanisms in the
repository; it is not claimed as new here.

## AIC1. Actual model and driver scope

Let 0<epsilon<=1. Let an existing actual kinetic process satisfy

    V_t=V_0+W_t+sum_(outer jumps s<=t) Delta V_s,
    X_t=X_0+int_0^t V_s ds.                            (AIC1)

Here W is the compensated symmetric pure-jump integral of a marked
point measure N_in with FIXED deterministic compensator
`nu_in(dw)dt`. Infinite activity is allowed, but

    nu_in is even, supp(nu_in) subset {|w|<=R epsilon},
    int |w|^2 nu_in(dw)<infinity.

The actual outer point measure has a predictable even compensator
`n_t^out(dw)dt`. It is bounded between two fixed finite even measures:

    nu_-<=n_t^out<=nu_+,
    nu_-(R^d)>=lambda_0 epsilon^(-2),
    nu_+(dw)<=M_1 epsilon^(-d-2)1_{|w|<=R epsilon}dw.   (AIC2)

Thus its total rate is at most `M_0 epsilon^(-2)`, for structural M_0.
Assume the total actual covariance is uniformly elliptic and bounded,

    lambda_A I <= (1/2)int ww^T[n_t^out+nu_in](dw)
                                                <=Lambda_A I.    (AIC3)

There is no continuous martingale part or additional drift. All actual
rows and any initial tag are adapted to one retained filtration. The
inner and outer components have no simultaneous jumps. Initial phase
is deterministic; compact families are allowed in the compactness
statement.

The fixed compensator of N_in is required relative to this FULL
filtration, not merely as an unconditional one-time marginal law. This
is the exogeneity needed below. The actual accepted outer process is
not asserted to be independent of W.

## AIC2. Joint Poisson extension and conditional clock bounds

One may enlarge the probability space as follows. Thin actual outer
points into a baseline N_- with compensator `nu_-dt` and an actual
remainder. Complete that remainder, using independent auxiliary marks,
to a potential measure N_rem with compensator `(nu_+-nu_-)dt`.
The baseline is included in the actual outer points, which themselves
are included in N_-+N_rem. All these components can be arranged with
no common jump points.

The joint marked point measure `(N_-,N_rem,N_in)` has a deterministic
compensator. The Poisson characterization, applied first to finite
mark regions and then to their increasing union, shows that its
components are independent Poisson random measures, with independent
future increments relative to the full retained filtration. This is
a statement about the completed driving measures. It does not turn
accepted outer points into an independent Poisson process.

Now enlarge initially by the ENTIRE path of N_in on the time interval
under consideration. N_- and N_rem are still Poisson relative to this
enlarged filtration. To check this directly, at any deterministic time
s their joint future increments are independent of the old F_s and
independent of the inner future increments; the inner past is already
in F_s. Conditioning on the complete inner path therefore preserves
their future-increment law. The stopping-time version follows from
the usual right-continuous strong Markov argument for these driving
measures.

The actual outer measure remains between the baseline and potential
measures pathwise. Its compensator in the enlarged filtration is
therefore between `nu_-dt` and `nu_+dt`. It need not be identified with
the original n_t^out, and evenness in the enlarged filtration is not
needed or asserted. In particular the same conditional outer marked
hazard upper bounds and total-rate survival lower bounds used in TJK
remain valid after freezing the entire inner path.

## AIC3. The two outer marks retain their phase determinant

Condition at an actual outer source birth tau, retaining its phase and
the entire inner path. Write s,r,u for the first outer wait, the next
outer gap, and the age after the second outer jump, and ell=s+r+u.
Define the inner free-flight increment

    Z_in(tau,ell)=
       (int_0^ell[W_(tau+a)-W_tau]da, W_(tau+ell)-W_tau).

The actual endpoint is exactly

    (X_tau+ell V_tau,V_tau)+Z_in(tau,ell)
                       +((r+u)w_1+u w_2,w_1+w_2).    (AIC4)

Once the inner path has been frozen, Z_in(tau,ell) depends on the
total lag ell, but NOT on the selected outer jump times or marks.
The map from (w_1,w_2) to the last phase increment still has determinant
r^d. The conditional outer two-mark kernel is consequently exactly
the TJK8 upper kernel, translated by Z_in(tau,ell). Its constants and
the dyadic middle-gap weights do not depend on the frozen inner path.

This is the precise additional structure missing for a general
state-dependent inner process: its path cannot simply be frozen while
retaining outer clock bounds and a mark-independent endpoint shift.

## AIC4. Source disintegration and the only use of BMK

There is a conditioning issue at actual source births which must be
handled in the right order. The translated kernel depends on inner
increments AFTER the source, so its source test is not predictable in
the original filtration. Do not apply original-filtration Campbell to
that future-dependent test.

Instead use Campbell in the initially enlarged filtration of AIC2,
where the inner path is known at time zero. Its actual outer source
compensator is bounded above by the deterministic measure nu_+dt.
Replace it by that upper bound before integrating out the inner path.
The source postjump velocity shift is bounded by R epsilon, just as
in TJK3.

At a deterministic source time a, the original-filtration future inner
increments are independent of F_a. Their phase increment at lag ell
has a fixed law P_ell^in, independent of the retained source phase.
Thus, AFTER the deterministic source-rate bound has removed the
conditional source coefficient, averaging the translated kernel gives
the actual UNCONDITIONAL source law convolved with P_ell^in.

Let f_a^ell be the sheared, rectangular-Gaussian BMK copy of the actual
full process in AIC1, as in TJK12--13. Its covariance and fourth-moment
bounds follow from AIC3 and the maximum jump bound; a structural
rescaling meets BMK's normalization. The full pure-jump process, not
a conditional outer-only law, is the input to BMK. Consequently

    sup_(ell>=0)||f_a^ell||_Lp(da dx dv)<=C,
    ||f_a^ell*P_ell^in||_Lp(da dx dv)<=C.              (AIC5)

The second inequality is ordinary convolution contraction for each
fixed lag ell. No uniform conditional-on-inner-path BMK estimate is
assumed. This order of disintegration is essential.

## AIC5. Power occupation bound after the third outer jump

Let S_j^out count actual outer jumps. The third flights after every
outer source birth j>=1 partition the actual occupation with at least
three outer jumps. Split the middle OUTER gap into TJK9's dyadic
intervals at scale epsilon^2. AIC3--5 replace TJK's source Gaussian by
its convolution with P_ell^in and otherwise leave every calculation
unchanged.

For a small-gap layer indexed by k, its density r_k therefore satisfies

    ||r_k||_Lp<=C 2^(k(d-1)).

Its ACTUAL occupation mass is at most C2^(-k): the upper outer hazard
bounds the short-middle-gap probability, the lower outer hazard bounds
the following flight mean by epsilon^2/lambda_0, and the outer source
count has expectation at most M_0 epsilon^(-2). These are still actual
clock statements, not estimates on the Gaussian upper envelope.

Interpolating with theta=1/(2d) gives summable L^q norms exactly as in
TJK19. Hence

    E[1_{N_t^out>=3}delta_(t,X_t,V_t)]dt
           =r_epsilon(t,x,v)dt dx dv,
    ||r_epsilon||_Lq<=C,
    E min(S_3^out,1)<=3epsilon^2/lambda_0.             (AIC6)

The constants depend on the fixed driver and covariance bounds, not
on epsilon or the arbitrary physical/history dependence of the outer
row. There is no claim that these constants remain bounded if those
driver bounds degenerate.

## AIC6. Adapted forward balance and strong spatial compactness

The indicator `1_{N_t^out>=3}` is adapted and monotone. Its exact
forward balance has the same form as TJK20:

    T r_epsilon=sum_(i,j)partial_(v_i v_j)G_epsilon^(ij)
                                                   +J_3^out.     (AIC7)

The chord measure now includes BOTH the actual outer jumps and all
inner jumps. The second-moment bound makes its trace mass finite,
even when the inner activity is infinite. The third-outer-jump birth
measure has mass at most one. Symmetric compensation handles all
first-order terms, and the segment identity is justified by the
integrable second moment.

TSCM's compact-measure source averaging reduction therefore applies
without change. As epsilon->0, for fixed class constants and compact
initial phases, the actual projected spacetime occupations are strongly
precompact in total variation. Every limit has an L^1 spatial-time
density. Common x-only decoder purity, if supplied on these actual AIC
laws, passes to disjoint limiting densities as in TSCM4.

## AIC7. Application to actual completion of a fixed stable inner ratio

Consider the normalized bounded stable row

    n_t^old(dw)=epsilon^(sigma-2) k_t(w)|w|^(-d-sigma)
                                      1_{|w|<=epsilon}dw,
    0<lambda<=k_t(w)=k_t(-w)<=Lambda,
    0<sigma<2.                                         (AIC8)

Fix once and for all 0<c<1. Keep all actual old outer points
`c epsilon<|w|<=epsilon`. Complete only the old inner points to the
fixed measure

    nu_in(dw)=Lambda epsilon^(sigma-2)|w|^(-d-sigma)
                                      1_{|w|<=c epsilon}dw.

The added inner compensated martingale C_t has compensator
`epsilon^(sigma-2)(Lambda-k_t(w))|w|^(-d-sigma)dw dt`
on that inner range. Define

    Vbar=Vold+C,
    Xbar=Xold+int_0^t C_s ds.

The retained old row is evaluated on the original retained history;
no Markov reconstruction at (Xbar,Vbar) is asserted. The completed
inner driver, the thinned fixed outer baseline lambda, and the
completed remaining outer potential Lambda-lambda have deterministic
joint compensators and no common jump points. Thus AIC1--2 apply.

For fixed c, the outer density upper and total-rate bounds are
structural, the total covariance bounds are uniform, and the maximum
jump is epsilon. Therefore AIC6--7 give the occupation power and
strong spatial compactness for these ACTUAL completed laws.

The completion path error obeys the elementary bound

    E sup_(t<=1)|C_t|^2
       +E sup_(t<=1)|int_0^t C_s ds|^2<=C c^(2-sigma).  (AIC9)

It follows by the compensated-jump isometry, the radial second-moment
integral, and Doob's inequality. The bound is uniform in epsilon.

## AIC8. The exact fidelity obligation is unchanged

AIC9 is a path-distance estimate. It does not transfer an arbitrary
rough common decoder b_n(t,x) from Xold to Xbar. In particular small
path distance does not bound total variation against a discontinuous
or rapidly oscillating spatial test. Choosing c separately from each
classical profile's continuity modulus also loses uniform constants
in AIC6 and is not a uniform research-target argument.

The next needed assertion is a native, fixed-ratio payment of

    E int |b_n(t,Xbar_t)-b_n(t,Xold_t)|dt,

or another equally strong actual-law label transfer, using the already
paid full curvature / near-bit budgets. This note proves no such
payment. Its value is the unblurred occupation/compactness theorem
for the completed law, with all source conditioning justified.
The unrestricted stable-like Holder target remains unresolved.

