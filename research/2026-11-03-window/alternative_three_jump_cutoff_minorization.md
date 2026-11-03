# Three genuine cutoff jumps give a central full-phase minorant

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: written auxiliary proof, author checked; independent audit requested.
The full target remains unresolved. The cutoff in this note is an explicit
extra premise. No claim about a density of the untruncated process follows.

## TJM1. Exact finite-cutoff statement

Put `sigma=2s`, let `d>=1`, `0<sigma<2`, and `0<lambda<=Lambda`.
For every `epsilon>0`, consider the time-inhomogeneous jump process

    dX_r=V_r dr,
    jump intensity k(r,X_(r-),V_(r-),w) 1_(|w|>=epsilon) dw dr,

with no other velocity drift, where `k` is Borel and

    lambda |w|^(-d-sigma) <= k(r,x,v,w)
                              <= Lambda |w|^(-d-sigma).

Increment evenness may be imposed, as in the target, but is not needed
for this finite-activity lemma. No continuity or regularity of `k` is used.
The finite-cutoff process exists by ordinary Poisson thinning from the
constant dominating intensity; its total jump rate is at most

    Q_epsilon=(Lambda |S^(d-1)|/sigma) epsilon^(-sigma).

Start at `(x0,v0)` at elapsed time zero and let `t=epsilon^sigma`.
The coefficient's physical time may be translated by any starting time.
For backward comparison one can instead use `X'=-V` and decreasing
physical time; reflecting the spatial coordinate gives the same assertion.

Define the central kinetic box

    E_epsilon(x0,v0) = {
      |v-v0| < epsilon/10,
      |x-x0-t v0| < t epsilon/100
    }.

There is an explicit positive constant

    c0 = exp[-Lambda |S^(d-1)|/sigma]
         lambda^3 |B_1| 10^(-4d-3sigma) 50^(-3)

such that for EVERY Borel set `A` in phase space,

    P((X_t,V_t) in A) >=
        c0 epsilon^(-d(2+sigma)) |A intersect E_epsilon(x0,v0)|.
                                                               (TJM1)

The same lower bound is a subprobability minorant of a process killed
on leaving an equation domain, provided the tube

    |V_r-v0|<6 epsilon,
    |X_r-x0-r v0|<6t epsilon,       0<=r<=t,
                                                               (TJM2)

is contained in that domain's physical-time section. Only that tube is
used by the favorable paths below; arbitrary outside extensions of the
kernel do not change their contribution.

## TJM2. Three jumps, with all holding factors retained

Fix any unit vector `e`. Restrict the ordered jump times to

    I1=[(1/4-1/100)t,(1/4+1/100)t],
    I2=[(1/2-1/100)t,(1/2+1/100)t],
    I3=[(3/4-1/100)t,(3/4+1/100)t].

These intervals are strictly ordered and each has length `t/50`.
Require exactly three jumps on `[0,t]`, at times `r_i in I_i`, and
no other jumps. If the jump marks are `w1,w2,w3`, the event density is

    exp[-integral_0^t q_epsilon(r,X_r,V_r) dr]
      product_(i=1)^3 k(r_i,X_(r_i-),V_(r_i-),w_i)
      dr1 dr2 dr3 dw1 dw2 dw3.                         (TJM3)

Here `q_epsilon` is the FULL cutoff total rate, including marks not used
in this event and marks that would leave the domain. Formula (TJM3)
is the usual finite-activity path density, obtained by conditioning on
the successive waiting times and marks. Its factors are well defined
for measurable state fields along each deterministic inter-jump path.
Equivalently it follows directly from the dominating Poisson thinning
construction. There is no frozen-rate or independent-future assertion.

The holding factor obeys, on EVERY such path,

    exp[-integral_0^t q_epsilon dr]
               >= exp[-Q_epsilon t]
               = exp[-Lambda |S^(d-1)|/sigma].          (TJM4)

Restrict the last mark to `w3 in B_(epsilon/10)(4 epsilon e)`.
For an endpoint in `E_epsilon`, put

    eta=v-v0,        xi=x-x0-t v0.

Free transport and the three actual jumps give exactly

    eta=w1+w2+w3,
    xi=(t-r1)w1+(t-r2)w2+(t-r3)w3.                   (TJM5)

For fixed times and `w3`, the unique first two marks are

    w1=[xi-(t-r2)eta+(r3-r2)w3]/(r2-r1),
    w2=eta-w3-w1.                                    (TJM6)

No inverse stochastic flow is involved: these are identities on the
event of exactly three jumps.

## TJM3. Receiving annuli, determinant and containment

On the selected time intervals,

    .23t <= r2-r1,r3-r2 <= .27t,
    .49t <= t-r2 <= .51t.

Writing `a=(r3-r2)/(r2-r1)` and
`b=[xi-(t-r2)eta]/(r2-r1)`, one has

    23/27 <= a <= 27/23,
    |b| <= (61/230) epsilon < .266 epsilon,
    3.9 epsilon <= |w3| <= 4.1 epsilon.

Since `w1=a w3+b` and `w2=eta-(1+a)w3-b`, it follows that

    3 epsilon < |w1| < 5.1 epsilon,
    6.8 epsilon < |w2| < 9.3 epsilon,
    3.9 epsilon <= |w3| <= 4.1 epsilon.              (TJM7)

Thus EVERY prescribed mark is admitted by the cutoff and is smaller
than `10 epsilon`. The product of the three intensity densities is
therefore at least

    lambda^3 (10 epsilon)^(-3(d+sigma)).              (TJM8)

The linear map `(w1,w2)->(xi,eta)` in (TJM5), with times and `w3`
fixed, has absolute determinant `(r2-r1)^d`. In particular its inverse
Jacobian is at least `t^(-d)`; keeping the sharper factor `.27^(-d)`
would only improve the constant. This determinant is independent of
the coefficient field, which enters only the already bounded weight.

The relative velocities on the successive legs are

    0, w1, w1+w2=eta-w3, eta.

Their norms are less than `6 epsilon`. Integrating these velocities
over an interval of length at most `t` proves (TJM2). This checks
spatial containment on the ENTIRE path, not only at the endpoint.

The unrestricted third-mark volume is `|B_1|(epsilon/10)^d`; the
time volume is `(t/50)^3`. Integrating (TJM3) over those marks and
times, then changing variables by (TJM5), gives endpoint density at
least

    exp[-Lambda |S^(d-1)|/sigma]
      lambda^3 (10 epsilon)^(-3(d+sigma))
      |B_1|(epsilon/10)^d (t/50)^3 t^(-d).

Since `t=epsilon^sigma`, this is precisely the right-side density
in (TJM1). Fubini applies to the nonnegative event density and proves
the assertion for all Borel `A`, without any assumed terminal density
for the remaining paths.

## TJM4. A genuine local overlap and a truncated-equation consequence

Consider two starts `z_i=(x_i,v_i)` at the same physical time with

    |v1-v0| <= epsilon/10,
    |(x1-x0)+t(v1-v0)| <= t epsilon/100.

Their central boxes have an intersection containing the product of
balls of radii `epsilon/20` and `t epsilon/200`, centered at the
midpoints of the respective centers. Therefore the terminal laws,
or their surviving subprobabilities under the stated tube containment,
have common mass at least

    p0=c0 |B_1|^2 4000^(-d)>0.                       (TJM9)

Both starts may have DIFFERENT Borel coefficient fields with the same
ellipticity bounds: the minorant is still in the same physical phase
coordinates and at the same terminal time. This statement does not
condition the future of either process on the favorable event.

For a bounded classical solution of the corresponding CUTOFF backward
equation, the usual stopped Dynkin representation and this common
terminal component yield

    |f(z1)-f(z0)| <= (1-p0) Osc + 2 t ||h||_infinity,
                                                               (TJM10)

where `Osc` is the oscillation of all values on the two stopped path
domains, including true jump exits and earlier-time boundary values.
At a common terminal state the same solution value is used, so its
contribution cancels. The remaining endpoint/exit records have total
mass `1-p0`; their difference is bounded by `(1-p0) Osc`. The two
bounded source integrals cost at most `2t||h||_infinity`. If the solution
and kernel are global no stopping qualification is needed. This is a
one-scale cutoff estimate; no iteration uniform in the cutoff has yet
been established.

## TJM5. Exact relation to the unrestricted target

The theorem concerns `K_epsilon=K 1_(|w|>=epsilon)`. This kernel lacks
the target's lower stable bound at smaller marks. For a fixed classical
solution of the full equation on a compact comparison region, evenness
gives the deterministic truncation remainder

    |(L_K-L_(K_epsilon)) f|
       <= C_(d,sigma) Lambda epsilon^(2-sigma)
                           sup_(receiving compact) |D_v^2 f|.
                                                               (TJM11)

The Hessian here is the individual classical solution's Hessian; it is
not structural. At `t=epsilon^sigma`, its contribution in (TJM10) is
`O(epsilon^2 sup|D_v^2 f|)`. This vanishes for each fixed solution as
`epsilon->0`, but the tested kinetic box also shrinks with epsilon.
It does not establish a fixed-scale lower bound for the full-row law,
a uniform Holder exponent, or any compactness of an arbitrary sharp
family. In particular, exchanging the sharp-family limit with this
individual truncation limit would require a new estimate.

More generally, keeping favorable marks of scale `r` while excluding
all other marks above `eta r` retains the holding factor

    exp[-C Lambda t (eta r)^(-sigma)].

It must NOT be replaced by the scale-`r` holding factor. On a time
interval `t~r^sigma` this is `exp[-C Lambda eta^(-sigma)]`.
Deleting the smaller marks then leaves an aggregate perturbation,
not an exact full-row endpoint law. Even a coupling whose endpoint
error is small in a Wasserstein or tube sense does not transfer
(TJM1) to arbitrary Borel sets. A new measure-sensitive or
solution-sensitive interface is needed at that step.

## Sources and provenance

The proof TJM1--9 is self-contained finite-activity probability and a
linear change of variables. TJM10 explicitly assumes the ordinary
stopped classical Dynkin representation; it is not used to construct a
new full-row martingale law. TJM11 is the elementary paired Taylor bound.

Inspected inherited files:

- `../../extremal_reduction.md`, blob
  `7e2fd2691c69902a83d580e20c1d26a18b3b8de1`: exact target/Pucci reduction.
- `../../kinetic_abp_20261025.md`, blob
  `6d530444482eacf598b0fe22195f4840d23d2feb`: contact geometry and its scope.
- `../2026-10-29-window/coupling_velocity_contact_abp_obstruction.md`,
  blob `851f90dde9e46e2445e625e5118e1fe98ebcd57b`: the full velocity-contact
  countertest; no reuse of a disproved contact-only ABP premise.
- `../../finite_reset_extremal_control_20261025b.md`, blob
  `5e7d758ef83ce3e1565f6b862e2028f02dd31c29`: full residual jumps cannot be
  silently removed; its finite added-source energy result is unchanged.

Next executable task: find a nontrivial fixed-scale consequence of TJM
for the original classical solution that controls the truncation error
without a structural Hessian premise, or prove a discrete kinetic
oscillation estimate uniform in epsilon on scales larger than epsilon.
Neither follows merely by taking epsilon to zero in TJM1.
