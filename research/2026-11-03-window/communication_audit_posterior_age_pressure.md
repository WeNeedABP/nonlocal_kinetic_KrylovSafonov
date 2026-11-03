# Independent audit of posterior-age total pressure decay

Date: 3 November 2026. Reviewer: /root/communication, separate from the author.

CANDIDATE_VERSION: pairing_posterior_age_total_pressure_decay.md,
Git blob 165ecd18b4a1dbc8e3698e4281919e4dd3ea7ebf.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Full written-source reconstruction,
including the factorial-source augmentation, the past-source concentration
argument and the ordinary-population domination. This is independent LLM
scrutiny, not formal verification or a complete-target audit.

VERDICT: NO_GAP_FOUND in APT1--APT19 with the explicitly stated ordinary-time,
bounded-source, positive-age and finite initial p-moment scopes. The note
does not pay the exceptional receiving source trace or the antisymmetric
original-chart current, and this audit does not extend those conclusions.

## A. The positive majorant and its exact mass decomposition

For c>=1 the scalar inequality
`log(1+z)<=log(1+c)+z/c` holds for z>=0. Its difference has its minimum
at z=c-1 (or the endpoint when c=1), where it is nonnegative. Thus the
displayed normalization L_c gives

```
(1+psi_age(a))/L_c <= 1+a+a^2/c.
```

Conditional Jensen uses the ordinary conditional mean at a deterministic
time. It therefore supplies domination of the ordinary phase population
by the conditional expectation of `1+T+T^2/c`. No actual source receiving
version is used in this step.

For every t in the short slab, `T_h(t)<=A+cn`. Expanding the right side
exactly gives

```
1+(A+cn)+(A+cn)^2/c
=1+A+A^2/c+2cn+2An+c*n*(n-1).
```

Hence APT5 is a single fixed terminal weight dominating the whole slab,
not a collection of incompatible timewise tilts.

I checked the diagonal/off-diagonal count expansion of A^2/c. Its
off-diagonal part has expectation `h m_s^2`. The future source count is
Poisson with deterministic mean `lambda ell h`, conditionally on the
whole past at s, so the two remaining rare expectations are exactly

```
2 E[A n] = 2 m_s lambda ell h,
E[c(n)_2] = lambda^2 ell^2 h.
```

The main finite path measures have total mass bounded independently of h;
the sum of all remainder masses is O(h). Positivity is preserved in every
part of this decomposition. In particular no signed cancellation is used
to discard the remainder.

## B. The factorial-source law retains the original physical row

Let an initial F_s weight be fixed, and distinguish m ordered future
source events, with m in {0,1,2}. In the augmented filtration with k
distinguished events still to come, the conditional future factorial
weight is

```
H_k(t) = [lambda*(b-t)]^k / k!.
```

An ordinary unflagged jump does not alter k. Its likelihood ratio has no
jump, so its actual physical compensator remains the original K. A jump
that is the next distinguished source changes k to k-1, and its additional
marked compensator is

```
lambda * H_(k-1)(t)/H_k(t) * Gamma(dw) dt
= k/(b-t) * Gamma(dw) dt.
```

This is the finite-event source augmentation, not suppression of all
ordinary source events. In particular the physical row contains the
original selected-channel intensity as part of K, in addition to the
finite number of distinguished events. After the last distinguished
event, the remaining likelihood is measurable from the actual past and
the future is the original conditional future.

This reconstruction agrees with the independently inherited one-source
version LMT18--20. The calculation uses the full retained history and
does not require a state-only Markov projection.

The distinguished rate diverges at b, but precisely m such events occur.
For a pair there are at most four. Thus the bounded-test pressure
calculation pays their realized increments by a fixed constant, rather
than integrating the hazard after throwing away its survival factor.

## C. The conditional pressure potential is uniform after true stopping times

For `D=X-X'` and `Zpsi=arctan(V)-arctan(V')`, take F'=g,
`0<=F<=1`, with g a nonnegative probability density. The streaming term
in the product F(D)Zpsi is exactly

```
g(D)*(V-V')*[arctan(V)-arctan(V')] >= 0.
```

The original-row drift of arctan is uniformly bounded: evenness gives a
quadratic small-mark increment, and boundedness pays the large marks.
The product has bounded endpoints; each distinguished jump changes
Zpsi by at most pi. Standard bounded localization followed by positivity
and Fatou therefore gives the conditional bound APT11 at every actual
bounded stopping time in the augmented pair law.

No first absolute velocity moment is required for this pressure bound.
The finite pathwise velocity bound on each compact time interval permits
the localized product formula; its expectation is paid using the bounded
potential and generator. Thus APT11 applies also to the rare components
without a uniform normalized moment bound. Their true total masses then
pay every product term involving the remainder by O(h), as claimed.

## D. The past-source left law is concentrated at the required scale

The proof of APT13 correctly conditions on the true source stop before
using the full-tail maximal p-moment bound. The post-source mark is bounded,
so its effect on the pre-source maximum is bounded. Only after that
conditioning is the predictable pre-source maximum compensated. The
exponential kernel has bounded integral, removing the apparent factor c.

For p in `(0,min(1,sigma))`, this gives a uniform p-moment of the past
maximum under each unnormalized Lambda_q,s, q=1,2. Their masses stay
bounded away from zero for positive s and small h, so the same bound holds
after normalization.

For recent births within `u0=h log(1/h)`, on the event `M_s<=R`,
the deterministic kinetic identity gives

```
X_s in B(x,r)  implies  X_tau = X_(tau-) in B(x,r+R*u0).
```

The right event is predictable at the original source because X is
continuous. Dropping the endpoint/future condition before compensation
is essential and is done in the candidate. PTC5 at the original positive
age then yields the spatial term `(r+R h log(1/h))^beta`. The maximal
tail contributes R^{-p}; births older than u0 contribute e^{-q log(1/h)}.

I read PTC1--5 completely. It is a fixed-time concentration estimate for
the original actual law and permits singular marginals. No terminal
density is inferred. Applying it at the predictable birth position in
the compensator is legitimate.

The unweighted and one-future-source main components have exactly the
original left law. The at-most-one bounded distinguished future mark,
together with the actual upper-row maximal estimate, gives APT15. This
is sufficient for the subsequent first-exit argument.

## E. First-exit localization and the exponent

Before the first velocity exit above R, any support encounter of g_e
implies the left-measurable event

```
|D_s| <= 2*R*ell*h + C*e.
```

Conditional pressure potential is uniform given both left histories, so
one can multiply it by this event. Independence of the two component
experiments and the just-proved left concentration bound pay its
probability. After the first true exit, APT11 applies at the actual
post-exit state; its contribution is at most the probability of that exit
times the same constant. This gives

```
C * [(R*h*(log(1/h)+ell)+C*e)^beta + R^(-p) + h].
```

The order `e->0` first is correctly stated. Balancing the first two
terms at

```
R = [h*log(1/h)]^[-beta/(beta+p)].
```

gives exponent `gamma_p=beta p/(beta+p)>0`. Since p<1, this exponent is
less than one, and the O(h) rare remainder is smaller. The chosen
`p=sigma/2` is valid for every `0<sigma<2`.

Positive domination of nu_h by the finite path mixture passes the
nonnegative pair-pressure estimate to the nonlinear ordinary posterior
population. At fixed h, the same dominating mixture supplies the local
first transport moment required for the fixed-space/common-time
observation diagonal. This does not assert a uniform cross-time bound
for arbitrary independently chosen observation scales.

## F. Current algebra and scope

The untagged own-population bound is the BCI pair expansion. The symmetric
cross bound follows by applying it to mu+nu_h and retaining the nonnegative
pair majorant. Neither step estimates the antisymmetric term separately.

I verified the explicit algebraic test at velocities +/-epsilon:

```
N_mu h_nu = (2*epsilon*arctan(epsilon), 2*epsilon),
N_nu h_mu = (2*epsilon*arctan(epsilon), -2*epsilon).
```

Thus cancellation in their sum genuinely hides a linear term in either
individual expression. The candidate correctly leaves this debt open.

The ordinary posterior domination says nothing about FAT's source
receiving trace. It also does not automatically import the full-tail
population into the bounded-jump whole-graph FPE chart theorem. Both
scope restrictions are explicit in APT7 and remain essential.

## Sources inspected

- Candidate APT1--APT19 at the frozen blob above: read completely.
- PTC, source_power_terminal_projection_concentration.md, blob
  b2e48bd3e2adf15c23fc469d1f9b6860b004ccca: read completely.
- LMT5--6, entropy_linear_age_martingale_tilt_chart.md, blob
  40de10f98b32229ca3356010845e08fc4632d8e8: actual-source moment and
  distinguished-event arguments read in full.
- LAC1--2, entropy_logarithmic_age_source_and_chart_budget.md, blob
  e66b02c47e844a23d47258155a76a595dac243a4: age normalization, ordinary
  moments and the separate receiving-trace convention read.
- BCI's pair-pressure/current calculations and PAP's left-event/
  first-exit mechanism had already been read and independently
  reconstructed in this window; their exact scopes were rechecked
  against the candidate rather than enlarged.

This audit certifies the auxiliary positive pressure estimate in its
stated scope. Macroscopic same-field communication and the original
mathematical target remain unresolved.
