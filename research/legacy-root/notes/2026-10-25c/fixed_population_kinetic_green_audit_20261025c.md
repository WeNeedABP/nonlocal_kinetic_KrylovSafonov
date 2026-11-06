# Independent audit: the fixed-population kinetic Green potential

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen sources, provenance, and verdict

The complete initial candidate `fixed_population_kinetic_green_20261025c.md`
was reviewed at Git blob `b3a15f0a021f7067245fce15c1bcea74ec4d7fbb`.
The final source, after the raw-versus-centered notation repair described
below, is frozen at `638789a49bc9d8d0431ebd8d33423ed245689302`.
Both identifiers were verified from local bytes with
`git hash-object --no-filters`.

The following dependencies were read in full for this audit:

- GPA, local `global_phase_area_barrier_20261025b.md`, blob
  `1aaa2706ac10b9120878b42fcd16ebc6d07c99fb`;
- LTA, `linear_tail_all_dimensions_20261025b.md`, retrieved from the
  repository at pinned ref `d6bad21`, returned blob
  `cf326d07f7142ba1774f7650de70aa2f9098cf60`;
- TAD, `tail_transport_all_dimensions_20261025b.md`, retrieved at the
  same pinned ref, returned blob
  `69f57b0ac0ef63265a2586f4d12610e953d899ff`.

The reviewer has also independently audited the earlier GPA
supermartingale and measure-state transfers. The current review
reconstructed the new Green identity and its analytic bounds directly;
it did not infer them from the earlier area estimate or the author's
confidence. No candidate source or shared checkpoint was edited by the
reviewer.

**Verdict: NO_GAP_FOUND for the final, explicitly scoped actual-process
occupation theorem.** Its constants are uniform in the LTA approximation
parameter, and the one-time transfer to actual killed marginal laws is
valid under the stated own-coordinate assumptions. The resulting inverse
spatial-spread exponents are strictly subcritical. No projected uniform
integrability or original Holder conclusion follows from this verdict.

## 1. Scope and the repaired raw-coordinate interface

The candidate concerns the explicit existing LTA laws, not an arbitrary
raw measurable martingale problem. LTA constructs an additive small-q
baseline and interlaces finitely many Borel updates above its approximation
threshold. The linear baseline slope lies in the same structural interval
[ell,L], so all positive q scales remain present in the interpolation.
The frozen maps may depend on the entire population for the joint
generator calculation.

The initial text declared X_i,V_i to be centered states throughout, but
then used delta_(X_i,V_i) for the one-coordinate marginal and asserted
conditional independence. Centered coordinates depend on the entire
population and are not independent. The final source now explicitly uses
raw (x_i,v_i) for the actual marginal laws, coefficient rules, and
own-coordinate killing. It uses centered (X_i,V_i) only inside the
population test, with A=sum_i|x_i-xbar|² repeated in KGP5. This repairs
the interface without altering the intended theorem or its estimates.

In particular, conditional independence is never asserted for the
centered coordinates or after conditioning on the event that the entire
population survived. The common-clock construction is used on raw paths,
including their individual killing flags.

## 2. Frozen-direction interpolation and the q-annulus

Let Y=X+hV, D=r²+|Y|²+kappa h^b, and P be the orthogonal centering
projection. The uncentered covariance of the scalar interpolations is
D_cov=diag_i(a_i² theta theta^T). Since Y is centered,

    tr(P D_cov)=(1-1/N)sum_i a_i²>=ell² q(N-1),
    Y^T D_cov Y<=L²q|Y|².

The Hessian of D^(-p/2) in V is

    -p h² D^(-(p+2)/2)P
       +p(p+2)h² D^(-(p+4)/2)YY^T.

Half its covariance contraction yields exactly KGP2.1, after using
|Y|²<=D. The scalar frozen-direction covariance has rank N-1; the proof
does not incorrectly replace this by the full centered dimension
d(N-1).

The interpolation martingale starts from zero and has bounded quadratic
variation, so its square identity gives

    E D(u)<=D(0)+N L²h²q u.

The power D^(-(p+2)/2) is convex and decreasing. Jensen, followed by the
upper bound for E D(u), supplies a lower bound for its expectation in
the negative drift integral. Under the stated factor-two margin, the
negative coefficient is a structural positive multiple of N. On
q in [D/(Nh²),2D/(Nh²)], the shifted denominator is comparable to D.
Integration against q^(-1-sigma/2)dq therefore gives a factor

    N^(sigma/2) h^sigma D^(-sigma/2)

relative to K_h. The spherical measure contributes only its finite
structural factor. Every omitted q scale has nonpositive averaged
increment. This verifies KGP2.2, with constants independent of the
configuration and of the actual approximation cutoff.

At h=0 the velocity generator is zero. The annular calculation is needed
only for h>0, which is sufficient for the Green integral.

## 3. Transport cancellation and parameter absorption

Physical transport differentiates |X+hV|² by 2Y dot V. The h derivative
additionally differentiates kappa h^b. Thus the sign in

    T K_h=partial_h K_h
              +(pb/2)kappa h^(b-1)D^(-1)K_h

is positive, as stated. With b=2+2/sigma, the exact identity
b sigma/2=1+sigma and D>=kappa h^b imply

    kappa h^(b-1)D^(-1)
        <=kappa^(sigma/2)h^sigma D^(-sigma/2).

Choosing kappa small absorbs this term into half the collision bound.
The h endpoints are K_0=(r²+A)^(-p/2) and K_infinity=0, giving
G U_r<=-(r²+A)^(-p/2). This is an actual source inequality for spatial
occupation; h itself remains a deterministic integration parameter, not
a changed physical clock or a rule selecting particles.

The uniform bound U_r<=C r^(a-p) follows by h=r^a kappa^(-1/b)u and
a=2/b. The tail integral converges for p>a, which is automatic in the
stated range p>=2.

## 4. Derivatives, absolute interchanges, and bounded-test Dynkin

For r>0, differentiation under the h integral is legitimate globally.
The velocity Hessian is bounded by

    C h²(r²+kappa h^b)^(-(p+2)/2).

Its large-h exponent is 2-b(p+2)/2<-1 for p>=2 and b>3, and its small-h
behavior is O(h²). The first velocity derivative and the spatial
derivatives have the corresponding smaller powers of h and are likewise
integrable. This gives the required smooth bounded test and bounded
velocity derivatives.

The transport term is controlled by the exact cancellation rather than
an assumed velocity moment. Its integrated positive correction is at
most

    (pb/2)kappa integral_0^infinity
         h^(b-1)(r²+kappa h^b)^(-p/2-1)dh=r^(-p).

Together with the finite h=0 endpoint this gives the stated uniform
bound on T U_r. At each finite state the differentiation is already
valid; this identity makes the resulting bound global.

For the jump integral, put D_min=r²+kappa h^b. Heat interpolation and the
global Hessian give an averaged increment bound

    C N h² q D_min^(-(p+2)/2),

while boundedness gives C D_min^(-p/2). Splitting the q integration at
D_min/(Nh²) gives

    |L_joint K_h|
      <=C N^(sigma/2)h^sigma D_min^(-(p+sigma)/2).

This bound integrates in h: it is O(h^sigma) near zero, and the identity
b sigma/2=1+sigma gives a strictly integrable tail for every p>0. Scaling
h=r^a kappa^(-1/b)u makes its integral C r^(-p).

One may therefore first restrict q to a finite clock range, interchange
h and the averaged jump increments there, and then remove the q cutoff
by absolute domination. Symmetry/oddness supplies the small-jump
centering; absolute first jump moments are not assumed when sigma>=1.
The calculation concerns averaged increments, not an unjustified
integration of their uncompensated absolute values.

LTA paths are nonexplosive and bounded on each compact time interval
almost surely. Localization, followed by the global bounds on U_r,
T U_r, and L U_r, supplies bounded-test Dynkin for U_r. This also justifies
optional stopping at the bounded comparison times in KGP3, without any
velocity moment or any condition on the velocity after an exit jump.

## 5. Starting at positive age, killing, and the exact velocity power

For E in F_(t_*), multiply the conditional Dynkin identity from t_* by
1_E. The nonnegative terminal U_r can be discarded after applying the
Green inequality. This is KGP3.1. For an earlier killing time, take
E={tau_kill>t_*} and stop at min(tau_kill,T) on E; equivalently replace
the stopping time by its maximum with t_* outside E. There is no
conditioning that divides by survival probability.

For B>0 and Delta>0,

    A+2Ch+Bh²=B(h+C/B)²+Delta/B.

Dropping kappa h^b and extending the integral from h>=0 to the whole
real line increases it. The substitution
y=B(h+C/B)/sqrt(Delta) then gives

    U_0<=c_p B^((p-2)/2)Delta^(-(p-1)/2),
    c_p=integral_R(1+y²)^(-p/2)dy.

This reconstructs both powers; c_2=pi. GPA at beta=p-1 applies under
KGP1.1 to the unrestricted underlying coupled process. It excludes
Delta=0 at deterministic positive t_* and bounds the inverse-area
moment with exponent (p-1)(1+2/sigma).

At p=2 the B factor disappears, giving the completely moment-free
occupation estimate for any bounded stopping horizon after t_*.
At p>2, on the alive starting event, the raw bound |v_i|<=R gives
B=sum_i|v_i-vbar|²<=sum_i|v_i|²<=NR². Consequently the only added factor
is N^((p-2)/2)R^(p-2). Multiplication by the alive indicator and the
unconditional GPA estimate prove KGP4.5. No high moment of stable
velocities and no velocity bound after t_* on the unrestricted law is
used. A first-exit rule retaining all original jumps is sufficient.

All limiting inverse kernels are nonnegative and increase as r decreases.
Monotone convergence therefore passes both the occupation integral and
the initial U_r expectation. One never applies Dynkin directly to the
singular U_0.

## 6. Convex transfer for subprobability laws at deterministic times

For p>0, the Laplace representation of (r²+A)^(-p/2) and the elementary
Gaussian completion of the square give a positive integral representation
of J_(r,p)(mu) by powers

    [integral exp(-l|x-y|²)dmu(x,v)]^N.

Each is convex on finite nonnegative raw phase measures. This argument
has no integer restriction on p and uses no normalization by mass. In
particular it applies directly to subprobability laws of killed particles.

Under the own-coordinate assumption, condition on the complete common
LTA clock. The independent private Gaussian series and subsequent
own-history updates make the raw coordinate paths conditionally iid;
identical own-coordinate killing preserves this property for the flags.
The conditional probability of all N flags and states factors as the
N-fold product of their common conditional sublaw. Jensen therefore
gives KGP5.1 at each deterministic t, with
mu_t^kill=E mu_t^clock. This is precisely the joint alive integrand in
the previously proved coupled occupation bound.

Tonelli then integrates this one-time inequality in physical time.
Decreasing r to zero gives KGP5.2. There is no iid path-supermartingale
statement, no selection of a population by spatial rank, and no
conditional iid claim at a joint stopping time. These distinctions are
essential to the valid transfer.

## 7. Gaussian normalization and the strict dimension deficit

The small-spread event bound follows from
1_(A<=r²)<=r^p A^(-p/2), with extended inverse at A=0.
Likewise e^(-A/(2r²))<=C_p r^p A^(-p/2). For the normalized Gaussian
g_r of covariance r²I, direct integration in its center yields

    integral (g_r*m)^Ndy
      =N^(-d/2)(2pi r²)^(-d(N-1)/2)
                       integral exp(-A/(2r²))m^(tensor N)(dx).

Thus KGP6.2 has exactly the displayed exponent p-d(N-1).

Even discarding the factor-two safety margin, the first frozen-direction
sign condition requires

    p<(ell²/L²)(N-1)-2<=N-3<d(N-1).

The GPA condition at beta=p-1 gives a compatible restriction, not a route
around this deficit. The stated factor-two range is smaller. Increasing
N within these inequalities does not reach the critical transverse
spatial dimension m=d(N-1).

For a smooth nonzero spatial density, use orthogonal coordinates consisting
of the population mean and the centered vector in dimension m. On a small
region where the product density is bounded below, the inverse-spread
integral contains integral_0^c rho^(m-1-p)d rho. It diverges at p>=m,
logarithmically at equality. Literal critical inverse-moment finiteness is
therefore the wrong endpoint statement, even for smooth laws.

Conversely, a compact Ahlfors-type spatial Cantor law of dimension delta
with delta(N-1)>p has finite inverse sample-spread moment. Indeed A<=r²
forces each of the remaining samples within distance 2r of the first,
giving probability at most C r^(delta(N-1)); layer cake then converges.
Choosing delta<d leaves a singular law in the present subcritical range.
Keeping such a law constant in an abstract time parameter demonstrates
the logical insufficiency of the received estimate, not an admissible
kinetic evolution.

The repaired candidate is therefore a genuine new actual-law projected
occupation power with a correct one-time marginal transfer. Its stated
critical Gaussian-cluster or renormalized-endpoint obligation remains
unproved. A separate endpoint probe records the distinction between
critical logarithmic normalization and a fixed log-damped moment; neither
is supplied by the subcritical theorem audited here.
