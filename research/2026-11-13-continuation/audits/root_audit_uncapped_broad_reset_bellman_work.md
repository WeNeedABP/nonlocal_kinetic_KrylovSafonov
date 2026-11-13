# Root audit: uncapped broad-reset Bellman transfer and actual jump bracket

Date: 2026-11-13 UTC. Auditor: /root.
Candidate: UBR v1, `notes/uncapped_broad_reset_bellman_work_and_actual_jump_bracket.md`,
immutable blob `4eb56152a329ef4909724bda8c24642ce5ac19d4`.
Verdict: **NO_GAP_FOUND within the stated product-initial-law scope.**
This is a written mathematical audit, not formal verification, and not a resolution of the target.

## Sources and exact scope

Read UBR in full against BPF v1 (`8e762cf83639c06a399b61a1e9e24fbe2ea8870d`)
and its root audit (`229b7839342fb999dec1801cc9a063be715a6069`),
FCD (`f6bc228d23bce4e0fa99d8f04cefd983bed4ee21`) and its root audit
(`54db9418f005626bd46e9f07f3b27fa17269260d`), and HST
(`4f6bd2a92baa18b9baa033985f7d40865440438a`).
The original baseline is the constructed GSM law. The same classical
Bellman field, reward, immutable bit and full continuation are used.
The initial factorization by one common velocity probability r0 is a real
premise. It does not follow from an arbitrary tagged original start.

The ground-state density constant can depend on the fixed positive number
a0(1)=integral r0(v)g_*(v)dv. For the proposed fixed natural receiver r0=r
this is a fixed structural number. Uniformity over all possible initial
velocity probabilities is not asserted.

## Optional jump squares and moment growth

Every actual jump of V has squared size at most one. Its conditional
expected remaining optional sum is at most two from every starting
state/time, by compensation and BPF's global energy potential.
The baseline construction is strong Markov. Consequently that bound
holds at the successive level stopping times used in UBR4.

The first crossing of level one overshoots by at most one. Conditional
Markov inequality then bounds the chance of adding L=2C0+1 more mass
by C0/L<1/2; a crossing overshoots by at most one again. This proves
a geometric tail times P(Q>=1), and P(Q>=1)<=EQ. On (0,1) the
bound P(Q>u)<=min(1,EQ/u) gives an integrable contribution for p>=2.
The tail integral proves E Q^p<=(Cp)^p EQ. Accumulation of infinitely
many small jumps does not create an overshoot larger than one.
Finite truncation followed by monotone convergence is legitimate.
There is no substitution of the compensator inside a nonlinear moment.

BPF's ordered-integral argument gives the same Cp growth for integrated
J, absolute centered curvature at its Bellman cutoff, and old jump energy.
All conditional-potential constants are independent of field derivatives.

## Composed density and the slow diagonal

The exact FCD initial tilt cancels the ground-state denominator in the
full endpoint density. Its upper bound is uniform in R, while no inverse
density bound is used. After this transform the designated marked source
has deterministic rate a_R=a_*R^(-sigma), full receiver eta_R, and
multiplier c_R=R^(2+sigma). Thus the Poisson moment identity in UBR9 is
on the correct intermediate law.

For ell=1+log c and q=ell/(ell-1), c^q=e c exactly. The q-density norm
therefore grows at most exp(C R^2). Holder with the proved ell-th work
moment gives C ell exp(C R^2)d0^(1/ell), and applying the same reasoning
to K^k gives UBR12. The diagonal
R^2 log R=o(log(1/d0)) makes its logarithm tend to minus infinity faster
than any fixed multiple of log R. This conclusion also pays fixed
polynomial factors from later ages or counts. No arbitrarily chosen
individual derivative-dependent scale is included in that assertion.

## Actual changed bracket and the full drift correction

The optional jump-square sum is one path functional under both equivalent
laws. Compensation under the accelerated law therefore yields the full
new bracket directly. This includes the accelerated receiving marks and
the non-even ground-state row. The old bracket under the new law is paid
separately by the transferred BPF functional.

The entropy bound uses E_Q N_H=lambda_R H and log L_h<=log C_H.
For clarity, the compensator entropy inequality can be obtained without
assuming a finite total mark rate. On a finite annulus, apply relative
entropy's variational inequality to the stopped counting exponential
with a bounded predictable logarithmic multiplier. Its Q-expectation is
the expected integral of rho times that logarithmic multiplier, minus
the old exponential compensator. Optimize by bounded truncations of
log rho, localize, and enlarge the annuli. Nonnegative compensator
entropy then increases to the full integral. The initial relative
entropy and any remaining information are nonnegative, so discarding
them gives the inequality in UBR16 in the required direction.

The scalar bound (sqrt rho-1)^2<=rho log rho-rho+1 and
(sqrt rho+1)^2<=2(rho+1) imply UBR17 by Cauchy--Schwarz on the actual
Q path/time/mark measure. Both terms in its energy factor were already
paid. In particular the Girsanov correction is absolutely integrable.
For the classical field its finite-variation correction is precisely
integral (rho-1) Delta V dm, with the canonical small-jump compensation
included. No unproved evenness or missing large-jump drift is used.
The old drift of V-AI is -J+a(I-theta), so UBR18 follows.

## Literal receiver and the descendant weight

Since 0<=V<=A and I is a bit, |V-AI| is affine in V separately on each
color. Hence Campbell identifies the literal eta_R receiving error with
the actual sum of its post-reset errors exactly. Cauchy--Schwarz with
E N_H^2=lambda_R H+(lambda_R H)^2 and the transferred supremum error
proves UBR20 after division by lambda_R.

The seeded weight is the actual constant-rate exponential shot sum.
Its variance is exactly HST's compensated-count isometry. The pathwise
bound by 1+N_H/(h lambda_R), followed by Cauchy--Schwarz and UBR12 at
k=2, pays unbounded weighted work for polynomial h on the slow diagonal.
This adds a premise absent from HST's original bounded-risk comparison.
It still compares ordinary paths to their actual descendants, not to
instantaneous product births.

## Limits, restrictions and remaining task

For each fixed R the changed law is selected independently of the
Bellman cutoff. Local-uniform convergence of V on bounded phase sets,
the boundedness of each cadlag path on a finite interval, and Fatou
pass the full curvature and optional jump-square estimates. Bounded
convergence passes supremum fidelity and the literal receiving identity.
The limiting field is not declared classically differentiable, and the
classical drift assertion is not silently promoted to a limiting
semimartingale decomposition.

A true-exit event transfers as a bounded path observable; every receiver
and tail remains present. FCD's Brownian result is only weak convergence.
Actual spatial occupation uniform integrability, a uniform noisy trace,
and the common-profile signed-current closing estimate remain unproved.
The product-start premise requires its own actual-source adapter before
this result can be applied to the original tagged family.
