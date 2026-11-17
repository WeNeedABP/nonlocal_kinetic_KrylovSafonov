# Native bit fidelity gives a positive Fourier sum, not positivity of each mode

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Abbreviation: BFM27, version 1.
Status: exact same-prior identities and an actual short-age diagnostic;
independent audit requested. The fixed-positive-age, uniformly tight native
FMD defect estimate remains open.

## 1. The conditional objects are different

Let `(X,V,I)` have one actual ordinary colored law, normalized once, with
immutable `I in {0,1}` and `S=2I-1`. The raw-position nearbit controls I
conditioned on X. FMD27's imaginary Fourier velocity measure concerns the
phase of X conditioned on V INSIDE an original color. These conditional
objects cannot be identified without an additional argument.

The following identities retain the same law, same original color, and its
literal product velocity receiver. They describe exactly the positivity
that the nearbit does supply.

## 2. Exact positive measure obtained from the same noisy posterior

Observe `Y=PX+epsilon Z` with the actual independent Student noise, and put

    r_epsilon(y)=E[S|Y=y],
    B_epsilon=E Var(I|Y),
    F_epsilon(x)=E_Z r_epsilon(x+epsilon Z).             (BFM1)

Then `|F_epsilon|<=1` and

    E[S F_epsilon(PX)]=E[r_epsilon(Y)^2]=1-4B_epsilon.  (BFM2)

Indeed S has square one, and `Var(S|Y)=4 Var(I|Y)`. The independent
observation noise is integrated only inside F; no new physical prior or
future-dependent color is introduced.

Define a signed velocity measure and its nonnegative deficit by

    Xi_epsilon(dv)=E[S F_epsilon(PX); V in dv],
    D_epsilon(dv)=E[1-S F_epsilon(PX); V in dv]>=0.

The exact relations are

    Xi_epsilon=mu^V-D_epsilon,
    ||Xi_epsilon-mu^V||_TV=D_epsilon(R^D)=4B_epsilon.    (BFM3)

Thus the ordinary velocity measure is approximated in TOTAL VARIATION by
one decoder-weighted colored measure. Xi itself need not be positive at
finite width; its entire negative/cancellation deficit is the explicitly
paid nonnegative measure D.

Now take the literal instantaneous receiver

    B(dX,dI,dv)=mu^(X,I)(dX,dI)eta(v)dv.

It leaves precisely the same `(X,I)` marginal. Consequently the SAME
function F_epsilon gives the exact receiver identity

    Xi_epsilon^B(dv)=(1-4B_epsilon)eta(v)dv>=0.          (BFM4)

This is not a risk under a substituted prior: B_epsilon uses only `(X,I)`
and independent observation noise, so it is unchanged by that literal
velocity reset. In a homogeneous finite cohort, replace one by its original
mass M and retain `D(all)=4B`; the source coefficient is `M-4B`.

These formulas are valid at each physical time or on each already declared
original birth fiber. They may also be integrated over the unchanged birth
measure or time window. In particular PFF/CWG's complete raw-X Brier budget
pays the corresponding complete logarithmic-width integral of D(all).

## 3. What this says in Fourier variables

F_epsilon is a bounded smooth function of position: it is the convolution
of the bounded posterior r_epsilon with the Student observation kernel.
On a fixed compact spatial box, approximate it uniformly by a bounded real
trigonometric polynomial after a smooth cutoff and periodization.

More precisely, choose `|G|<=1`, continuous and periodic on a larger box,
which equals F_epsilon on a compact core K. Positive Fejer means produce
finite real trigonometric polynomials H with `|H|<=1` and
`||H-G||_infinity<=delta`. Then

    E|H(PX)-F_epsilon(PX)|<=delta+2P(PX outside K).

The measure

    Xi_H(dv)=E[S H(PX);V in dv]

therefore obeys

    mu^V-Xi_H>=0,
    ||mu^V-Xi_H||_TV
       <=4B_epsilon+delta+2P(PX outside K).               (BFM5)

The first inequality follows from `|H|<=1`, independently of the
approximation. Original-source tightness pays the displayed tail at each
chosen error level; no compact birth-support assumption is inserted.

Writing `H(x)=sum_(K in F) a_K exp(iK.x)` in the chosen periodic coordinates,
BFM5 becomes the exact finite-sum statement

    Xi_H(dv)=sum_(K in F) a_K E[S exp(iK.PX);V in dv].    (BFM6)

The conjugate coefficients make the sum real. It is this COMPLETE sum
that is close to the positive velocity marginal. BFM5 does not say that
any individual color-frequency measure is positive after a scalar phase
rotation, or that its imaginary part beta is small. The sum can contain
the zero mode, and its number of modes and coefficient l1 norm are not
controlled by BFM5. The source version of the same sum is the scalar
`E[S H(PX)]` times eta, with its original receiving measure unchanged.

A common-frequency estimate capable of using BFM6 would connect actual
bit fidelity to a positive Fourier observable. Applying a per-frequency
estimate separately loses the cross-frequency cancellations and requires
an unpaid frequency-count/coefficient norm. This is the exact place where
NFT's sparse-library estimate and FMD's individual-phase estimate stop.

## 4. An actual product-start short-age test of individual-mode positivity

Here is an explicit diagnostic with the SAME actual full natural law,
original product birth, true receiving source, and bounded future martingale.
It shows that bit fidelity alone cannot make the individual-mode imaginary
defect small uniformly down to age zero. It does NOT satisfy the fixed
positive-age buffer of CWG/NFT, and is not a target counterexample.

Fix a dimension D with `D+2sigma>2`, use the fixed radial ground g, and choose
one constant original coefficient q=kappa in [lambda,Lambda]. The natural
velocity kernel is

    Q(v,w)=kappa g(v+w)/g(v).

Its full receiving flux is reversible for eta proportional to g^2:
`eta(v)Q(v,v'-v)|v'-v|^(-D-sigma)` is a constant times
`g(v)g(v')|v'-v|^(-D-sigma)`, symmetric in v,v'. Thus the standard conservative
natural law started from eta has stationary velocity marginal eta. This is
the same smooth constant-coefficient ground transform used by the existing
natural-law construction, not a finite-activity or drift replacement.

At the true original birth time zero choose equal color masses, positions
`PX_0=-2` for I=0 and `PX_0=2` for I=1, all other position coordinates zero,
and independently draw V_0 from eta. The row is independent of X and I.
Let `h_n=1/n` and inspect the ordinary law at time h_n.

For either normalized original color define the full velocity Fourier measure

    M_(i,n)(dv)=E_i[exp(-in PX_(h_n));V_(h_n) in dv].    (BFM7)

Write x_i for its deterministic birth position. Cadlag right continuity at
zero gives almost surely

    h_n^(-1) integral_0^(h_n) e.V_s ds - e.V_(h_n) ->0,

where e is the first observed velocity direction. Since the complex
characters are bounded and `V_(h_n)` has exactly law eta, it follows in
TOTAL VARIATION of complex velocity measures that

    exp(in x_i) M_(i,n)(dv)
                               -> exp(-i e.v)eta(v)dv.   (BFM8)

Indeed the total variation difference is bounded by the expectation of
`|exp[-i h_n^(-1)integral_0^(h_n)e.V_s ds]-exp(-i e.V_(h_n))|`, which tends
to zero by bounded convergence. No strong convergence of terminal phase
laws or Borel path-closeness transfer is used.

Let eta_1 be the smooth strictly positive scalar projection of eta. Then

    inf_phi integral |sin(phi-e.v)|eta(v)dv =:c_eta>0.    (BFM9)

For example it is bounded below by
`4 min_(u in [0,2pi])eta_1(u)>0`, since the integral of absolute sine over
one period is four. Hence BFM8 yields, for all sufficiently large n,

    inf_phi ||Im[exp(i phi) M_(i,n)]||_TV>=c_eta/2.       (BFM10)

The phase phi is arbitrary and may depend on n and on the color, so the
birth translation phase cannot explain away this defect. It is the genuine
velocity-dependent ballistic phase accumulated during a short actual age.

At the corresponding literal product receiver B_(h_n), each color's Fourier
velocity measure is instead the scalar spatial characteristic function times
eta. It has zero imaginary part after a scalar phase rotation, or is zero.
Thus the ordinary and receiver Fourier-phase properties differ even in this
complete actual smooth-row example.

## 5. The same diagnostic has vanishing actual bit and receiver errors

Choose a smooth `0<=chi<=1` of the observed position, equal to zero on a
fixed neighborhood of -2 and one on a fixed neighborhood of 2. Set

    U_n(t,x,v)=E_(x,v)^Q[chi(PX_(2h_n-t))],
                                    0<=t<=2h_n.          (BFM11)

This is the actual bounded backward Markov observable; along the unchanged
natural process it is the future conditional-expectation martingale. No
independence of the future from a realized velocity is asserted.

Fix any `p in [2,D+2sigma)`. Stationarity of the initial eta velocity and
Jensen give

    E|PX_t-PX_0|^p<=t^p E_eta|e.V|^p.                    (BFM12)

The plateaus of chi imply
`|chi(PX_t)-I|^2<=C |PX_t-x_I|^p`. Conditional Jensen at the future time
2h_n therefore yields, uniformly for `0<=t<=h_n`,

    E|U_n(t,X_t,V_t)-I|^2<=C h_n^p.                      (BFM13)

At a genuine receiving test, keep the actual current `(X_t,I)` and refresh
V independently from eta. The subsequent full natural future starts with
eta, and has the same displacement moment bound, since the row is independent
of X. The triangle inequality between the true birth position, current
position, and future receiving displacement gives

    E_(B_t)|U_n(t,X,V)-I|^2<=C h_n^p,     0<=t<=h_n.     (BFM14)

Thus this example has two positive original colors, compact fixed birth
positions, uniform finite velocity moments, the actual complete natural row,
and vanishing ordinary and literal receiving fidelity errors. Nevertheless
BFM10 remains bounded below. In particular no estimate of the individual
FMD imaginary defect by a vanishing function of ONLY these fidelity errors
can hold with a constant uniform down to zero physical age.

The example does not claim that U_n is a normalized witness from a failing
original Holder sequence. Its role is narrower: actual martingale fidelity
and the literal product source, by themselves, do not identify the conditional
Fourier phase. The observation ages and available future horizons in this
example both shrink to zero. CWG/NFT deliberately retain a fixed positive-age
ordinary interval, so this diagnostic does not answer their remaining gate.

## 6. Exact remaining native obligation

For the live continuation, the useful positive conclusion is BFM3--6 on the
actual fixed-age source mixture. The complete logarithmic Brier budget gives
small deficits for those positive SUMS. A closure must either control their
whole common-output frequency block, or prove a further dynamical relation
which controls the individual signed/imaginary velocity phases with the
fixed age, uniform source tightness, and true source chronology all retained.

The actual short-age test shows why dropping the age condition is invalid.
It does not show that the desired fixed-age relation is false. No uniform
beta estimate, no spatial density, and no target resolution is claimed here.
