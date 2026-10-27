# Independent audit of the same-time failure-profile reduction

Date: 2026-10-27. Reviewer: `/root/near_local_audit`.
Reviewed source: `same_time_sharp_failure_profiles_20261027a.md`, frozen
hash `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`.

**Verdict:** no substantive gap found in STF1–STF6 within the named
weighted-blowup and viscosity-stability inputs. The new reduction gives
a sharp **same-time** seminorm and a same-time normalized contact. It
does not give sharp constant one for the full spacetime modulus and
does not prove the remaining spatial overlap.

## SFA1. Phase confinement and the two scalar inequalities

Fix \(\alpha\le\alpha_0<q<\sigma\). In scaled variables
\(V=v/r\), \(X=x/r^{1+\sigma}\), the allowed same-time oscillation
is bounded by a constant times
\(|V|^\alpha+|X|^{\alpha/(1+\sigma)}\). The smooth penalty grows
with powers \(q\) and \(q/(1+\sigma)\), so a sufficiently large
fixed coefficient confines every winner in a fixed scaled compact.
The nonquadratic behavior at the origin causes no difficulty: only
confinement and an \(O(r^\alpha)\) envelope error are asserted.

At winners, the velocity term in the penalty has stable extremal
size \(O(B r^{\alpha-\sigma})\). The spatial penalty has zero
velocity collision contribution, while
\(|vD_x\Pi_r|\le C B r\,r^{\alpha-(1+\sigma)}\).
This proves the two terms of STF1.2 with the same scaling.

For the upper phase envelope, an upper scalar time test plus the
phase penalty touches the original function from above. The upper
Pucci inequality gives an upper bound for the scalar derivative.
For the lower envelope, the lower Pucci inequality gives the reverse
derivative bound. Using both is essential: together with the envelope
errors they yield

\[
 |u(t_1)-u(t_0)|
 \le CBr^\alpha+
       (CBr^{\alpha-\sigma}+CH)|t_1-t_0|.
\]

On a bounded original patch, exterior receivers contribute at most
\(CM\) times a fixed finite jump rate. The scalar envelope itself is
between \(-M\) and \(M\), because the penalty is nonnegative and
vanishes at the central competitor. Thus no uncontrolled constant is
hidden in this tail estimate. Optimizing \(r\) proves STF2, including
the free-characteristic translation. The central/one-sided kinetic
increments differ by \(\Delta t\Delta v/2\), which has the correct
order \(1+\sigma\). A same-time structural estimate therefore would
imply a positive full Euclidean exponent, as claimed.

## SFA2. The expanding-box tail and the additive time value

In STF4, the phase maximization must be over the expanding **inner**
box furnished by the weighted normalization, on which the same-time
seminorm and relative spatial growth are uniform. This is the box of
STF3.2; no estimate at the distant original boundary is used. Its
radius tends to infinity, and fixed-\(r\) winners remain in a fixed
central compact, so this choice loses no limiting information.

The unknown function \(u_n(t,0,0)\) does not invalidate the tail
calculation. The original strip bound gives \(|u_n|\le C/A_n\).
Since \(\Pi_r\ge0\) and \(\Pi_r(0,0)=0\), both scalar envelope
levels satisfy \(|m_{n,r}^{\pm}|\le C/A_n\). Beyond the expanding
velocity patch, the original value and this additive test level cost

\[
 C A_n^{-1}R_n^{-\sigma}=e_n\longrightarrow0.
\]

The nonconstant test costs
\(C r^{\alpha-q}R_n^{q-\sigma}\to0\) for fixed \(r\), while its
finite-velocity collision is \(C r^{\alpha-\sigma}\). Hence the
two scalar inequalities have exactly the bounds asserted in STF4.
The source normalization tends to zero as well.

Take first one fixed \(r\), for example \(r=1\), to bound the
additive time value on any fixed ancient interval from its value zero
at the normalized endpoint. For equicontinuity, choose \(r\) from
the desired error, then \(n\) from the two tail errors, then the time
increment. This gives asymptotic equicontinuity; a finite initial
segment of continuous functions is harmless. Repeating at fixed
free-characteristic centers and using the same-time estimate gives
joint local equicontinuity. There is no need to optimize \(r\) before
passing to the limit.

After compactness, each fixed \(r\) is allowed on the entire ancient
limit. Optimizing there gives STF4.2. This order of limits avoids any
claim of a uniform finite-\(n\) estimate for arbitrarily small \(r\).

## SFA3. Sharpness, tails, and the scope of the conclusion

The same-time pair chosen at near equality normalizes to a pair at
time zero. Relative boundary weights converge to one on every fixed
rescaled compact. Thus the limiting equal-time seminorm is at most
one, and the limiting pair has distance and value difference both
one. The temporal bridge is only used for compactness and growth; its
constant need not be sharp.

Local boundedness of the additive time value and STF3.2 supply the
intermediate velocity growth \(C(1+|v|^\alpha)\). The far exterior
term is \(e_n\to0\). These are precisely the integrable-tail inputs
for the fixed-order patched-test stability with \(\alpha<\sigma\).
Consequently the homogeneous ancient viscosity sandwich is justified.

With time lag zero, every modulus comparison in WCE's pair difference,
NPC's far-receiver sign estimates, and NPC's common-velocity projected
comparison is at equal times. The sharp same-time estimate is
sufficient for those uses. The separate growth estimate controls the
clipping needed for their viscosity passages.

SAC's two sharp **spacetime** anchors should not automatically be
imported into this same-time-only setting: controlling the profile's
additive range across a backward time strip requires an additional
argument. That is outside STF and is being treated separately. No
spatial receiving overlap follows merely from setting the lag to zero.
