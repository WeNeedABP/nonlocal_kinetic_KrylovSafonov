# Independent challenge audit: last physical large mark and intrinsic conditional spread

Date: 2026-11-17 UTC. Auditor: /root/challenge_geometry.
Candidate: KCS26 version 1, exact blob
a4341c08368736863914673768b56cbe1d6b408a.
Intended candidate path:
notes/native_last_large_mark_conditional_velocity_spread.md.

Verdict: **NO_GAP_FOUND** in the stated smooth-stage, complete-natural-law
conditional covariance theorem and its displayed determinant consequences.
This is an independent reconstruction after reading the complete frozen
candidate. Root and Fourier separately examined the proposed mechanism;
this audit does not adopt their verdict. The present auditor had earlier
audited TRP and authored RPO's young-product conditioning argument, but
neither gives the physical last->r decomposition used here. The scope is
an actual ordinary continuation with a positive elapsed-time buffer,
finite actual second moment, and the exact complete natural jump row.
It is not a rough-row existence theorem or a complete communication proof.

## 1. Exact audited statement and dependencies

Write m=d+sigma only in this audit's tail calculations; the candidate's
output density is still m_epsilon. The natural row is
Q=q g(v+w)/g(v), with g proportional to <v>^(-d-sigma), original q
increment-even and lambda<=q<=Lambda, and the complete measure
|w|^(-d-sigma)dw. The canonical natural drift is retained.
For Student position noise with tail exponent b>d, put
r=epsilon^(1/(1+sigma)), h=c_t r^sigma, and assume [t-h,t] is inside
the same actual continuation. The audited assertion is

    Cov(V_t | X_t+epsilon Z=y) >= c_* r^2 Id

at every output y, with constants independent of the selected smooth
row's derivatives, the starting parent law and epsilon. Positive output
mass follows from the strictly positive Student kernel. The actual
second moment makes the conditional covariance finite at every y
because the observation kernel is bounded.

I checked the exact NLA natural-generator convention against the
already read NLA/NML sources and the explicit generator calculation
below. NML v2 (4e3c82f3e99140dcb5623cce6f500514d923e758) supplies the
declared actual moment regime; it is inherited, not newly established
here. NPB v2 (c5772d2f513c6cbff58ea8ce57999e0ec08ff8a7) was independently
audited in full by this auditor, including Serre's measure theorem,
the complete natural force and both true physical faces. Its un-ridged
ordinary-law form suffices for the final interpolation. No recent-law
moment source is silently omitted.

## 2. Full tail and exact finite deletion

For r<=1/4, the annular ground ratio on r<|w|<2r is bounded above and
below uniformly over v. Thus its rate is at least c r^(-sigma).
For r<|w|<=1, the same local ground-ratio upper bound gives a rate
at most C r^(-sigma). The full |w|>1 rate is uniformly bounded:
the Student convolution estimate

    int_(|w|>1) g(v+w)|w|^(-d-sigma)dw <= C g(v)

retains receivers near the origin when the sender is arbitrarily far
away, as well as every other receiving tail. This gives KCS3 with no
large-velocity cutoff.

In the usual compensated representation, subtracting the finite
generator int_(|w|>r)(f(v+w)-f(v))Q nu leaves a small compensated
process whose drift is the original natural drift minus the
compensators on r<|w|<=1. By original increment parity this equals

    b_r=int_(|w|<=r) w q(v,w)[g(v+w)/g(v)-1]nu(dw).

The uniform local estimate |g(v+w)/g(v)-1|<=C|w| yields
|b_r|<=C r^(2-sigma), and the small-jump quadratic variation rate is
at most C r^(2-sigma). Thus neither an odd natural row nor an induced
finite-jump drift has been dropped.

At each fixed r the removed rate is bounded. On the constructed smooth
stage the finite-jump interlacing and killed small semigroup are legal.
The factor exp(-int Lambda_r) is state dependent and must remain
inside the expectation; the candidate does so. The last-large-jump
Duhamel formula

    mu_t=mu_(t-h) S_r(t-h,t)
            +int_(t-h)^t mu_s J_r(s) S_r(s,t)ds

has the actual full mu_s before the last jump. Its second term is not a
fresh product source, and its first term is exactly the no-large-mark
remainder. This identity also fixes the correct chronology for the
one-annular-jump submeasure used later.

## 3. Uniform small-segment estimates

Scale the compensated velocity martingale by r. Its jumps are bounded
by one; its predictable quadratic variation over a<=c_t r^sigma is
bounded by C c_t. For every fixed real exponential parameter theta,
the compensated exponential term is bounded by

    C_theta a r^(-sigma) <= C_theta c_t.

The exponential martingale inequality, applied to both signs of each
coordinate, gives all fixed polynomial moments of the scaled supremum.
The scaled finite-variation displacement is at most
C a r^(1-sigma)<=C c_t r. Taking c_t small relative to a fixed delta
therefore gives

    P(sup |V-u|/r>delta) <= C c_t/delta^2,

uniformly in the initial phase, time and selected row. These facts use
only predictable coefficient bounds, not independence of the
state-dependent small jump intensity from its path.

For X'=V, the position displacement from x+a u is at most a r times
that same scaled supremum. As a r/epsilon<=c_t, the Student Peetre
inequality plus the fixed b-th supremum moment pays the complete
small-segment output upper bound. On the good event, the two-sided
Student shift comparison gives a positive lower bound relative to
k_epsilon(y-x-a u), simultaneously for every output y.
The killing factor is between exp(-C c_t) and one. No conditioning on
a future small-jump path is treated as independent of its receiver.

## 4. Receiver hole, full tail and affine variance

This is the first delicate step requested for independent challenge.
For fixed actual parent (x,v), last time s and remaining age a, define

    rho(u)=q(s,x,v,u-v) g(u)/g(v)
           |u-v|^(-d-sigma) 1_(|u-v|>r)
           k_epsilon(y-x-a u).

Its mass is finite and positive. With the actual second-moment
condition its affine square integrals are finite; the lower-bound
argument would also be valid for extended nonnegative integrals.

For any |u-v|>r, set e=(u-v)/|u-v| and
B_u=B_(r/4)(u+(r/2)e). Every u' in this ball satisfies

    |u'-v| >= |u-v|+r/4 > r,
    |u'-u| <= 3r/4,
    1 <= |u'-v|/|u-v| <= 7/4.

Thus the exterior receiving hole is preserved. The ground ratio over
the shift u'-u is uniformly bounded, even for remote u. The original
row need not have any continuity: lambda/Lambda supplies its comparison.
Finally, a|u'-u|/epsilon<=3c_t/4 pays the observation likelihood ratio.
It follows that rho(u')>=c rho(u), with one structural c.

The Lebesgue affine-square integral over a radius r/4 ball is at least
c r^(d+2)|xi|^2, independently of the center and affine intercept b_0.
Integrating this fact against rho(u) gives a lower double integral.
Reverse the order. For fixed u', every possible u lies inside
B_(3r/4)(u'), of volume at most C r^d, and the preceding pointwise
comparison gives rho(u)<=C rho(u'). Hence

    c r^(d+2)|xi|^2 int rho
        <= C r^d int rho(u')(xi.u'-b_0)^2du'.

This proves KCS13. The normalization is correct, the comparison does
not require translation symmetry of q, and no compact truncation of
the full receiving law is present. The same proof works in d=1.

## 5. Suffix transfer: a nonnegative intermediate resolves the sign detail

This is the second part of the receiver check. Let
l=xi.u-b_0 and e_delta=delta r|xi|. On the good small suffix,

    (xi.V_end-b_0)^2 >= (|l|-e_delta)_+^2.

The right hand side is NONNEGATIVE and deterministic conditional on
the receiver u. It is therefore legitimate to multiply it by the
lower bound for the killed observation weight, and then use the
uniform good-event probability >=1/2. Only after that step use

    (|l|-e_delta)_+^2 >= l^2/2-e_delta^2.

This yields, with structural constants,
a positive multiple of int rho l^2 minus C delta^2 r^2|xi|^2 int rho.
Choose delta small relative to the fixed receiver-variance constant,
and only then choose c_t small relative to delta. Since the terminal
component mass is at most C int rho, this proves KCS15.

This nonnegative intermediate is a clarification of the candidate's
displayed calculation, not a repair to its estimate. It avoids the
formally invalid operation of multiplying an arbitrary signed lower
bound by only a lower likelihood bound. All needed constants and
choices already occur in the frozen proof. There is no residual
uncovered receiver regime after delta and c_t are fixed.

KCS15 holds for every affine intercept b_0, not just a parent-specific
mean. Therefore it passes directly to arbitrary positive mixtures of
actual parents and last-jump times. This quantifier is essential.

## 6. No-large remainder: exact same-parent annular coverage

This is the other specifically requested challenge. Starting at the
same (x,v) at time t-h, the no-large output is bounded above by
C k_epsilon(y-x-hv). Consider the exact positive submeasure

    int_(middle third)
       S_r(t-h,s) J_(r,2r)(s) S_r(s,t) ds.

This is the event of one physical annular jump, no other >r mark,
and the specified killed small prefix and suffix. It is contained
in the full last-large-jump term because the actual full parent
mu_s dominates the no-large continuation of mu_(t-h).
No replacement of mu_s by a hypothetical product law is made.

Restrict the prefix to its good event. Conditional on its random end
state and any selected annular receiver, the suffix good probability
is uniformly positive by the already established state-uniform small
estimate. Both survival factors have the uniform positive lower bound.
At every prefix state the annular receiving rate is >=c r^(-sigma).

The terminal position is compared with x+h v. The exact decomposition
has four errors: prefix position error, suffix age times the prefix
velocity error, suffix age times the annular mark, and suffix position
error. Each is at most C h r. The arbitrarily large parent velocity
cancels identically. As h r=c_t epsilon, the terminal Student likelihood
is bounded below by c k_epsilon(y-x-hv) at EVERY output.

Integrating the middle-third time interval produces mass at least

    c h r^(-sigma) k_epsilon(y-x-hv)
       = c c_t k_epsilon(y-x-hv).

After integrating over precisely the same mu_(t-h), the no-large
output is at most a fixed multiple of this actual annular component,
and hence of the total last-large output. The constants may depend on
the previously fixed c_t; this is allowed and does not depend on
epsilon or y. There is no posterior rare-event loss and no conditioning
on an entire future path. In particular, the last-large component
occupies a uniform fraction of every output posterior, which is
exactly what a mere unconditional last-jump probability would not show.

## 7. Covariance, inverse bound and determinant power

Combine the every-intercept affine-square inequality for the last-large
component with its uniform posterior fraction. Division by m_epsilon
and minimization over b_0 proves the claimed floor.

It follows pointwise and then by mass integration that

    int m_epsilon tr(Sigma_epsilon^(-1))dy
       <= C epsilon^(-2/(1+sigma)).

Adding a positive ridge only decreases the inverse. This remains an
ordinary-law estimate; no 1/h recent source has been imported.

NPB's un-ridged budget on the fixed positive-age strip is

    int m_epsilon^(1+1/d)(det Sigma_epsilon)^(1/d) <= C.

The covariance floor gives (det Sigma)^(1/d)>=c r^2, hence the
L^(1+1/d) cost C epsilon^(-2/(1+sigma)). To check the stated ball
exponent explicitly, on an output ball of radius epsilon the
Student kernel lower bound gives

    int_I mu_t(B_epsilon(x_0))^(1+1/d)dt
       <= C epsilon^(1-2/(1+sigma)).

Holder only in physical time then yields the exponent

    d(sigma-1)/((d+1)(sigma+1)).

Thus KCS21 is correct and positive exactly for sigma>1. It is
time-retaining occupation concentration on a buffered strip. Neither
a pointwise-time spatial density nor common-measure overlap follows
from this inequality alone. At sigma=1 the displayed exponent is
zero. For sigma<1 this determinant consequence has no positive power,
although the covariance theorem remains valid under its moment
assumption. In the sigma>1 regime the finite second moment is already
compatible with every original d>=1; a dimension lift is not needed
merely for that regime.

## 8. An immediate homogeneous extension and exact scope

The proof is homogeneous in the initial parent mass and all its
constants are independent of the initial spatial distribution.
Consequently it applies, without dividing an aggregate fidelity error,
to each nonzero original immutable-color fiber whose subsequent law
has the same full row. Normalizing that fiber only normalizes a measure
for the covariance statement. Each conditional color covariance has
the same floor, and any normalized positive mixture of those
within-color covariances inherits it. This observation adds no native
harmonic-field or signed-source estimate.

The result does not assert a uniform zero-noise covariance floor,
a density of the actual spatial marginal, a closed old-parent
transport inequality, or the full Holder target. All feedback,
receiving tails, no-large histories and physical time labels remain
present. No deleted-jump process is assigned the full ellipticity
of the original process.

Final verdict: NO_GAP_FOUND in KCS26 v1 at the exact scope above.
The nonnegative suffix intermediate is recorded as a transparent
verification detail. No mathematical revision to the frozen theorem
is requested.

Storage: unattached GitHub blob during local execution-server failure.
Parent owns publication. Fixed deadline: 2026-11-17 05:39:07 UTC.


## Version 2 audit rebind and exact provenance

I fetched and read KCS26 version 2, blob
0122ccf44a308c0f833da3ceb8aa4bbbf0fd6cf9. Exact text comparison confirms
that Sections 1--7, including every last-mark proof and original
conclusion, are unchanged from the audited v1. The header is updated,
Section 8 adds the color/Brier corollary, and the provenance/version
paragraphs are expanded.

I independently reconstructed the added color statement. Conditioning
on an ORIGINAL birth-measurable immutable color changes the initial
submeasure but does not change the subsequent actual row or any bound
used in the proof. All positive-kernel comparisons are homogeneous in
that submeasure's mass. Hence each nonzero color law has the same
every-output covariance floor. For p=P(I=1|Y), squared immutable error
gives unnormalized weights (1-p)p^2 and p(1-p)^2; dividing by p(1-p)
leaves weights p and 1-p respectively. The law of total covariance
therefore gives exactly

    Sigma_B=p Sigma_0+(1-p)Sigma_1
              +p(1-p)(u_0-u_1) tensor (u_0-u_1).

This proves KCS22--23. At p in {0,1} the weighted mass vanishes.
The corollary does not condition on a future reward, replace I with U,
or infer a signed parent source estimate. My suggestion of this
homogeneous extension is disclosed; the written formulas were
independently checked.

I also fetched and read the COMPLETE inherited NGB source
4c9f15064d9f5327c4c54b5ef6d42d48163d9508 and its complete audit
ad783134549d53c8547075a473b10928f28cbc21. NGB already has the intrinsic
epsilon^(1/(1+sigma)) velocity scale for arbitrary observed hyperplanes
under Gaussian position noise, an original increment-even law with
bounded-reset extension, a stopped covariance bad-set estimate, and
subendpoint compensated-integrability smoothing. Its subendpoint
smoothing indeed already yields a positive sigma>1 spatial ball power
in that stopped scope. The new candidate's provenance paragraph
states these facts accurately. KCS's distinct statements are its
every-output UNSTOPPED full-natural floor, Student observation, exact
last-large-mark coverage, and the strong 1+1/d endpoint. Neither the
intrinsic exponent nor the existence of some sigma>1 spatial power
is mislabeled as new.

Verdict remains NO_GAP_FOUND for KCS26 v2 at the stated exact scope.
Preserve v1 candidate a4341c08368736863914673768b56cbe1d6b408a and
v1 audit a1c62ff5ac42c6e0d377b550fe0f44538fcad4cf separately.
