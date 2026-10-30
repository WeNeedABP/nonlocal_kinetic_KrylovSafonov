# Small power entropy: different-row collisions are absorbed by age damping

Date: 2026-10-30. Author: `/root`.
Status: auxiliary proof; independent reconstruction requested.
This extends OCE's signed calculation to powers just above one. It
does not remove the observed spatial transport production.

## PCE1. Fixed observed priors and the power functional

Let finite phase/history priors satisfy `0<=nu<=M mu`, with M finite.
Apply one common nonnegative base observation and the isotropic IMO
velocity density

    p_R(y)=c_d R^3/(R^2+|y|^2)^((d+3)/2).

Denote their observed densities by m,n, set r=n/m, and let

    p=1+epsilon,       H_p=int m r^p=int n^p m^(1-p).

Positive backgrounds can first be added as in OCE, with their exact
equation corrections retained; all statements below concern the
displayed collision and age terms. The cap pays H_p whenever the
recent mass is finite.

The two actual rows may be DIFFERENT arbitrary predictable increment-even
rows with the stable upper bound Lambda. After observation their exact
conditional multipliers q_m,q_n are those of OCE. They are even and
nonnegative and are at most Lambda. A positive lower bound is not used
for the following collision bound; GMS's common truncated support is
therefore admitted.

For `Phi(r)=r^p`, the exact signed collision contribution is

    C_p=int n L_(q_n)(p r^(p-1))
                  +m L_(q_m)((1-p)r^p).

Inserting q_m into the first term separates a nonpositive common-row
convex-perspective contribution and the remainder

    p int n (L_(q_n)-L_(q_m)) r^epsilon.             (PCE1)

The nonpositive term is retained before estimating anything. There is
no source-receiver symmetry assumption.

## PCE2. A uniform O(epsilon) bound for the remainder

For constants depending only on d, the common IMO observation gives

    |grad log r|<=C/R,     |D^2 log r|<=C/R^2,
    |log r(y+w)-log r(y)|
             <=C_d+2(d+3)log(1+|w|/R).             (PCE2)

The factor two in the last exponent is safe because both numerator and
denominator have the same polynomial shift comparison. For sufficiently
small `epsilon>0`, these imply the centered estimates

    |D_w r^epsilon(y)|
        <=C epsilon r(y)^epsilon |w|^2/R^2,
                                             |w|<=R,
    |D_w r^epsilon(y)|
        <=C epsilon r(y)^epsilon
             log(2+|w|/R)(2+|w|/R)^(2(d+3)epsilon),
                                             |w|>R.           (PCE3)

For the first inequality, differentiate `exp(epsilon log r)` twice.
Its Hessian is `epsilon r^epsilon D^2 log r` plus
`epsilon^2 r^epsilon grad log r tensor grad log r`. Along the short
segment of length at most R, r^epsilon differs by a fixed factor from
its value at the initial point. The centered Taylor formula proves the
stated bound. For the second inequality use
`|exp(epsilon u)-1|<=epsilon |u|exp(epsilon|u|)` for each of the two
logarithmic increments. Thus the O(epsilon) factor is retained also
for the large marks; bounding the two powers separately would lose it.

Fix, for example,

    0<epsilon<=epsilon_tail
          :=min(1/2, sigma/[8(d+3)]).               (PCE4)

Then the radial large-mark integral has the uniform bound

    int_1^infinity log(2+z)(2+z)^(2(d+3)epsilon)
                                    z^(-1-sigma)dz<=C_(d,sigma).

The small-mark integral is `C R^(-sigma)`. Evenness permits the centered
formula for the difference generator, so

    |(L_(q_n)-L_(q_m))r^epsilon|
            <=C0 epsilon R^(-sigma)r^epsilon.      (PCE5)

C0 depends only on d,sigma,Lambda and the fixed observation family,
and is uniform for the whole epsilon range in (PCE4). Consequently

    C_p<=C0 p epsilon R^(-sigma) H_p.               (PCE6)

One can first use finite even annuli. The cap, small-mark Taylor bound,
and integrable large-mark majorant justify the full-mark limit. The
common-row Bregman term has its correct nonpositive sign throughout.

The tail restriction in (PCE4) is deliberately conservative. The
integrated Holder refinement suggested independently by the geometry
worker can improve it, but no such improvement is needed to choose
one strictly positive structural epsilon.

## PCE3. Exact age damping and source sign

Let mu be the fixed actual source population and nu_h its normalized
recent cohort, with

    (partial_t+partial_h)nu_h+transport
                         =collision+(S0-nu_h)/h,
    partial_t mu+transport=collision+S,
    S>=0.

After a common observation, the power balance has the age/source terms

    -(p/h)H_p+(p/h)int S0_R r^(p-1)
                            +(1-p)int S_R r^p.     (PCE7)

The last term is nonpositive. There is no need to bound a receiving-phase
source density ratio. The transport contribution is exactly

    P_p=p(p-1)int (K-rJ) r^(p-1).grad_x log r,       (PCE8)

with the actual observed original-velocity currents J,K. A dot in
(PCE8) denotes the Euclidean vector pairing; the scalar factor is
`r^(p-1)`. The displayed observed velocity is not substituted for J/m.

The common IMO scale evolution decreases every convex perspective.
Thus the part of the age derivative caused ONLY by increasing R is
nonpositive. For the unchanged latent population and source, take

    R(h)=h^(1/sigma),       0<h<=1,

and decrease epsilon further so `C0 epsilon<=1/2`. The collision
remainder (PCE6) is then absorbed into half the age damping. With every
physical-time trace and base-boundary term retained, the resulting
inequality is

    H_p'(h)+(p/(2h))H_p(h)
       <=P_p(h)+(p/h)int S0_(R(h)) r_h^(p-1)
                                      +retained trace terms.  (PCE9)

This is valid first at common positive base observation. When a fixed
source bound is available only after the ordered limit in HSC, the
same order must be used on fixed positive age intervals. No assertion
here makes that bound uniform along a joint base-heat trajectory.

## PCE4. The fixed hyperplane source pays the small power birth test

For the fixed compact singular-base source in HSC/CSV, their envelope
`log(b_R/a_R)<=U_R` has a uniform exponential moment
`int S0_R exp(2theta U_R)<=C`, where
`theta=1/[12(d+3)]`. For `0<epsilon<=theta`, Cauchy--Schwarz and
`lambda0<=A0 m` give

    int S0_R r_h^epsilon
       <=C_epsilon [N_h(E)]^epsilon.               (PCE10)

Indeed `r=q_h b_R/a_R`, and
`int lambda0 q_h^(2epsilon)
 <=L^(1-2epsilon)(A0 N_h(E))^(2epsilon)`.
Where q_h=0 the left integrand is zero and no conditional recent law
is assigned. This bound is uniform in `0<R<=1` at the raw base and
after the HSC fixed-parameter base-observation limit. The test r^epsilon
is bounded continuous under the fixed-age cap, so that limit is valid
for it as well.

For the compact source in CSV, `N_h(E)->0`, hence this positive birth
test vanishes. If a separately proved FIXED transverse source gives
`N_h(E)<=C h`, then (PCE10) improves its age term in (PCE9) to
`C h^(epsilon-1)`, which is integrable at zero. The latter consequence
is conditional on that exact transverse-source construction; this
note does not replace it by an age-dependent receiver.

All requirements are compatible: choose one positive epsilon below
the three fixed thresholds in (PCE4), the collision absorption, and
the HSC exponential-moment bound. It may depend on d,sigma,Lambda,
as structural estimates are allowed to do.

## PCE5. What is still missing

The inverse-age cap gives `H_p(h)<=L h^(1-p)`, so the weighted initial
trace `h^(p/2)H_p(h)` tends to zero for p<2. The damping in (PCE9)
is therefore genuinely useful. The source and collision do not account
for all of the remaining equation: P_p and its physical-time/localization
terms are still present.

In particular, multiplying a small covariance bound by an arbitrarily
large spatial logarithmic gradient is not a proof that P_p is small.
A finite-dimensional small-mark diffusion approximation may be useful
only if its exact nonstandard current and all error terms are paid.
HZS's local posterior-matrix argument cannot be invoked solely because
the displayed matrix is finite. The unrestricted target remains open.
