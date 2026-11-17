# Independent written reconstruction of the multiscale annular covariance gain

Date: 2026-11-17 UTC. Auditor: /root/challenge_geometry.
Candidate: MAL26 version 1, exact blob
4bd95f84378fc3ca3fcc761321a4869808fe7cfd.
Intended candidate path:
notes/native_multiscale_annular_covariance_and_critical_log_gain.md.

Verdict: **NO_GAP_FOUND** in MAL1--22 at the stated actual smooth-stage
ordinary-law scope. The three-regime every-output covariance floor,
its complete inverse-pressure estimate and its displayed spatial
concentration consequences reconstruct.

Disclosure: this auditor independently derived the same affine-loss
remainder summation before the note was frozen and communicated it to
the author/root. The author supplied the simpler ratio-eight
exact-one-jump disjointness argument. This is a complete independent
written reconstruction of the frozen proof, not a claim of blind
review or sole independent discovery. The KCS dependency was separately
read and audited in full, including its two delicate steps.

## 1. Exact assumptions and unchanged full law

The actual process is the globally extended constructed smooth NLA
natural law, with original increment-even q between fixed positive
bounds, complete natural row q g(v+w)/g(v), stable measure
|w|^(-d-sigma)dw, and the canonical ground drift. Its actual second
velocity moment is finite. The observation is only raw position plus
independent Student noise of width epsilon, with fixed tail exponent
b>d. A positive elapsed-time buffer permits every backward window
used below.

Nothing in the proof removes a receiving tail from the final law,
assigns original ellipticity to a killed process, or replaces the
ordinary population by an artificial recent source. The small/killed
processes are exact finite-jump decompositions of that same law.
Their state-dependent survival factors remain inside expectations.

KCS26 v2, 0122ccf44a308c0f833da3ceb8aa4bbbf0fd6cf9, was independently
audited in full by this auditor; its v2 audit is
ae4e863ed525c53dce676b7b3da527326154c10d.
The complete NGB antecedent and its audit were also read. NML's moment
input and NPB's exact ordinary positive determinant theorem are
inherited, separately audited inputs rather than new claims here.

## 2. Why KCS extends to the two inequalities MAL4

The KCS small-process argument only needs

    h r^(-sigma)<=c_t,    h r/epsilon<=c_t.

The first gives a uniformly small scaled quadratic variation and
bounded scaled exponential compensator; its drift after division by r
is bounded by C h r^(1-sigma)<=C c_t r. It also bounds the complete
large-rate killing by C c_t. The second pays every Student likelihood
shift caused by a good small segment or a shift of the last receiver
by O(r). Thus every KCS small-segment moment and exterior-hole
affine-variance estimate remains valid under exactly MAL4.

The exterior-hole argument retains ALL receiving velocities and has
a constant independent of the parent, affine intercept and output.
The terminal suffix transfer is valid in the explicit positive-part
form written in MAL: first lower-bound the nonnegative square
(|xi.u-b_0|-delta r|xi|)_+^2, then lower-bound kernel/killing/good
probability, and only then use the quadratic-minus-error inequality.
Delta is chosen before c_t. This gives

    L_big,r >= c r^2|xi|^2 m_big,r.

Since L_big,r<=L for the same current affine loss, MAL6 follows
with precisely the same xi and b_0. No covariance minimizer depending
on the scale has been inserted.

## 3. Separate annular variance is necessary and is correctly proved

An exterior-hole covariance bound cannot simply be restricted to a
thin annulus. MAL correctly supplies a different argument.

Condition on the entire good prefix from the same parent at t-h.
Its velocity v_s is then arbitrary but fixed. On the complete radial
annulus r<|w|<2r, reflection symmetry of the REFERENCE measure gives

    int (xi.(v_s+w)-b_0)^2 nu(dw)
       = (xi.v_s-b_0)^2 int nu
             + int (xi.w)^2 nu
       >= c r^(2-sigma)|xi|^2.

The cross term vanishes exactly. Also int_ann nu=C r^(-sigma).
Subtracting the positive-part error delta^2 r^2|xi|^2 times this
mass leaves a fixed positive multiple of r^(2-sigma)|xi|^2 when
delta is sufficiently small.

The actual annular q and ground ratio need not be symmetric; their
UNIFORM LOWER bounds are applied to the nonnegative positive-part
integrand before the radial reference calculation. Because
|w|<=2r<=1/2, these bounds are uniform even for an arbitrarily remote
prefix velocity. The terminal output kernel is uniformly comparable
to K_free=k_epsilon(y-x-hv) on the two good segments. The exact
kinetic cancellation eliminates the full possibly unbounded parent
velocity from the error, leaving only O(hr)<=O(epsilon).

From each random prefix state and receiver, the killed good suffix
has a uniform positive mass. The killed good prefix also has a
uniform positive mass. Integrating them and the middle-third time
interval yields

    L_r,parent >= c h r^(2-sigma)|xi|^2 K_free.

The no->r output from that SAME parent is at most C K_free.
Integrating both inequalities against exactly mu_(t-h) gives MAL11.
No posterior replacement, future-path independence assertion, or
unpaid conditional-density bound occurs.

## 4. The disjointness is pathwise, despite different parent times

Set r_j=8^j epsilon^(1/(1+sigma)) and h_j=c_t epsilon/r_j.
For j<k, h_k<=h_j/8. The E_j mark lies at age between h_j/3
and 2h_j/3 from t. The E_k mark lies at age at most 2h_k/3,
which is at most h_j/12. Hence the two marks occur at distinct times,
and both lie in the longer interval [t-h_j,t].

The E_k mark has size >r_k>=8r_j, so it is another >r_j mark.
This contradicts E_j's EXACTLY ONE >r_j mark requirement.
Therefore E_j and E_k are disjoint as events of the ONE actual
trajectory. Their good-prefix/suffix restrictions only shrink them.
The varying Duhamel parents mu_(t-h_j) merely represent these
different events; they do not resample unrelated trajectories.

It follows that sum_j L_j<=L pointwise in the output, with the same
nonnegative terminal affine loss. This is stronger and more precise
than summing event probabilities obtained from separate auxiliary laws.

## 5. The same-affine-loss correction closes without a smallness gap

MAL11 and disjointness give

    L >= c epsilon |xi|^2
              sum_j r_j^(1-sigma)(m-m_big,j).

Apply MAL6 separately, but with this same full L, xi and b_0.
The negative remainder is at most

    C epsilon L sum_j r_j^(-1-sigma).

Thus

    [1+C epsilon sum_j r_j^(-1-sigma)]L
       >= c epsilon |xi|^2 m sum_j r_j^(1-sigma).

The left coefficient is uniformly finite because the geometric sum
starts at r_min=epsilon^(1/(1+sigma)):

    epsilon sum_j r_j^(-1-sigma)
       <= 1/(1-8^(-1-sigma)).

It need not be less than one. Moving a finite nonnegative multiple
of L to the left is valid and leaves a uniform lower bound.
There is therefore no hidden absorption-smallness requirement.

For small enough epsilon, the final radius lies in (r_*/8,r_*].
The remaining sum is checked directly:

- If sigma<1, its largest terms dominate, so it is comparable to
  epsilon.
- If sigma=1, every term equals epsilon and the number of terms is
  comparable to log(1/epsilon).
- If sigma>1, its first terms dominate and it is comparable to
  epsilon r_min^(1-sigma)=epsilon^(2/(1+sigma)).

Constants may depend on the fixed sigma and r_*, which is allowed.
The sigma=1 logarithm is a true sum of disjoint physical contributions,
not a logarithm inserted by optimizing a one-scale estimate.

For xi=0 the final inequality is trivial. For nonzero xi the above
argument holds for every affine intercept b_0. The actual second
moment and bounded observation kernel make each conditional square
finite; the Student output mass is strictly positive. Minimization
over b_0 therefore gives exactly MAL2 at EVERY output. Integration
of the matrix inverse gives MAL3. A positive ridge is unnecessary.

The candidate's single fixed-annulus observation for sigma<1 is
also correct: the annular lower loss is c epsilon m_0, while the
missing large component is paid by the same L at a fixed radius.
This directly yields the pointwise c epsilon floor. It is stronger
than merely an integrated inverse-pressure estimate.

## 6. Determinant and ball consequences retain their exact costs

On the buffered ordinary strip, NPB supplies

    int m^(1+1/d)(det Sigma)^(1/d)<=C,

with the complete natural force and BOTH actual physical endpoint
fluxes retained. Since det(Sigma)^(1/d)>=c Phi_sigma(epsilon),
MAL19 follows with cost Phi_sigma(epsilon)^(-1).

The Student noise places a fixed positive fraction of a true ball's
mass inside its doubled output ball. Holder on that output spacetime
set, whose volume is comparable to epsilon^d on the fixed time strip,
gives exactly

    mu(I x B_epsilon)
       <= C [epsilon/Phi_sigma(epsilon)]^(d/(d+1)).

At sigma=1 this equals C[log(1/epsilon)]^(-d/(d+1)).
At sigma>1 it is the KCS power
d(sigma-1)/((d+1)(sigma+1)).
At sigma<1 it remains critical. The powers and logarithm in
MAL19--21 are therefore correct.

These estimates do not imply uniform zero-noise L^(1+1/d), absolute
continuity of the unsmoothed spatial occupation, same-time overlap,
or the full Holder result. The candidate explicitly retains these
limitations. In particular the vanishing epsilon-weighted inverse
budget at sigma=1 is a quantitative improvement, not by itself a
communication theorem.

## 7. Immutable-color and Brier scope

All estimates are homogeneous in actual initial mass and uniform in
the initial spatial distribution. They apply separately to nonzero
ORIGINAL birth-measurable immutable colors following the same row.
They do not apply to conditioning on an arbitrary future event.

For p=P(I=1|Y), the normalized squared-error velocity mixture has
weights p for color zero and 1-p for color one. The covariance of
that mixture is the displayed convex combination of color
covariances plus the nonnegative mean-difference square. Thus
MAL22 inherits the same strengthened floor exactly. At p=0 or1
the squared-error mass is zero. No live-U weighted transfer or
old-parent source sign follows without another argument.

The NGB/KCS/TRP distinctions are accurate: the intrinsic scale and
sigma>1 positive-noise phenomenon have antecedents; the new displayed
argument is the disjoint multiscale every-output improvement for
the full natural law at sigma<=1. The target is correctly left open.

Final verdict: NO_GAP_FOUND in the complete stated MAL26 v1 theorem.
No correction is requested. This audit is separate from the author's
and root's derivations and from Fourier's review, with the prior
co-discussion transparently disclosed above.

Storage: unattached GitHub blob during local execution-server failure.
Parent owns publication. Fixed deadline: 2026-11-17 05:39:07 UTC.


## Version 2 provenance-only rebind

I fetched and read MAL26 v2,
339fb2fb8f461747a991a78c011f0af2b1660066. Exact comparison confirms
Sections 1--6 are unchanged. Section 7's color formulas and mathematical
conclusions are unchanged; the added paragraph records the TPD/PTC
scalar-concentration antecedent. The header/footer identify v2.

I independently fetched and read the COMPLETE TPD26 source
6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630 and the COMPLETE original PTC
source b2e48bd3e2adf15c23fc469d1f9b6860b004ccca. Their exact terminal
focal projection gives a positive all-contrast scalar/spatial
concentration power on buffered times for the original law.
For the native product-born cohorts, NML's bounded original-to-natural
likelihood transfers that unconditional power to the actual natural
law. The new provenance paragraph correctly preserves that specific
likelihood premise and does not substitute a bounded conditional
ground density.

Accordingly MAL's sigma=1 logarithmic spatial ball modulus is only
a consequence of this determinant route and is not the best known
scalar concentration estimate. The every-output covariance floor,
its inverse-pressure gain and the disjoint annular proof remain
distinct from an unconditional scalar power. The v2 provenance
statement makes this distinction accurately.

The verdict remains NO_GAP_FOUND for MAL26 v2 at the same exact scope.
Preserve v1 candidate 4bd95f84378fc3ca3fcc761321a4869808fe7cfd and
v1 audit 651bc6631484d7c92e117877b7bfc1eef40e55c3 separately.
