# Independent review of true kinetic background receivers

Reviewed 18 November 2026 on KBG29 v1, Git blob
**336340df57112d9f8a325ad88fac9104fffc021a**. Verdict
**NO_GAP_FOUND** for the one-slot bound (3), the whole-tuple sink
bound (4), and the moving term (5) with the stated OTR law, exogenous
mask weights and actual physical receipts. [Source](../notes/native_kinetic_background_receivers.md)

## Forward law when the triggering slot can be hidden

At fixed mask \(B\) sample each designated background path from the
fair mixture of the two *full* original one-block conditional laws.
These paths and their initial bits are independent of the original
target tuple, its one common bit and its thresholds. In the enlarged
filtration, the selected coordinates therefore have the original
deterministic physical row at their own phases. They continue to have
their original kinetic flight and separate mark axes. Original target
status and its whole-tuple stopping time \(\tau\) remain observable in
this filtration even for a hidden target coordinate.

For a bounded smooth test \(f\) of the selected tuple \(Z^B\), subtract
\(\mathbb E[f(Z^B_\tau)1_{\tau\le t}]\) from
\(\mathbb E[f(Z^B_{t\wedge\tau})]\). Stopped compensation gives the
forward equation on \(1_{s<\tau}\) with the original generator and the
true selected terminal measure as its sink. The generator integral
uses \(1_{s\le\tau}\) predictably, equal \(ds\)-almost everywhere to
\(1_{s<\tau}\). This calculation includes a simultaneous visible mark
and removal, as well as removal triggered by a different, hidden
path. Constant mixtures over masks preserve the linear equation.
PBS/TKH can then be applied to the correlated surviving submeasure
with its actual sink.

## The canceling factor is a full ordinary one-block density

At a deterministic observation time the good and failed target
subdensities obey \(g_i+b_i=p_i\). Let \(p_*=(p_0+p_1)/2\). In
a masked slot independence gives \(|g_i|p_*\) or \(|b_i|p_*\)
according to the target status. Thus every ordinary factor is at most
\(2p_*\), and the masked-good factor is at least \(g_*p_*\) on
the declared cap range. These statements include phase points reached
by long jumps. They compare all factors after the very same declared
observation.

Conditional on color \(i\), the paths and thresholds are independent
until the whole tuple is restricted. At a positive-time \(q\)-th
failure, the unique triggering coordinate \(d\) has its individual true
receipt measure \(\xi_i(ds,dy_d)\) when visible, with the auxiliary
observation at that very time. When hidden, independence of its
background path gives \(|\xi_i|(ds)p_*(s,y_d)\,dy_d\). The time marginal
is identical. All other slots have the product of their ordinary
status subdensities evaluated at \(s\), with exactly \(q-1\) earlier
failures. OTR's independent continuous thresholds remove
positive-time ties; initial losses are already in the initial
submeasure. This proves (1), including possible continuous hits and
unbounded overshoots.

For a receiving pattern \(B,S,d\), write \(D=B\cup\{d\}\). In the
complete *surviving* denominator \(P_i\) take its admissible pattern
\(D,S\), with \(d\) good. Its factor in that slot is
\(\pi_i w_D |g_i|p_*(y_d)\), multiplying exactly the same factors
in the other \(k-1\) coordinates as in the receipt. Every opposing
surviving component, with mask \(B'\), has \(d\)-th factor at most
\(2p_*(y_d)\). Thus, after dividing, the single-slot factor is at most
\(2/g_*\) for **every** receiving phase. Raise the ratio to a power
\(0<r<1\), use subadditivity of that power to expand the opposing
sum, and multiply by the actual pattern receipt of mass
\(\pi_i w_B\). Each summand is bounded by
\[
 \pi_i^{1-r}\pi_{1-i}^{r}(2/g_*)^r
 w_B(w_{B'}/w_D)^r \int |\xi_i|(ds)
 \prod_{j\ne d}\int
       (u_{i,S,j}^{B})^{1-r}(u_{1-i,S',j}^{B'})^r\,dy_j .
\]
The bound permits integration against the true triggering phase even
if its own law is singular. Zero-mass ordinary patterns contribute
zero. Positive weights on the specified promotions are essential.
Any separation estimate for the remaining factors uses only those
slots that are ordinary good and unmasked in both patterns. This
argument removes the one-slot determinant factor; all mask weights,
other statuses and the true time measure are still present.

## The whole-tuple background and its time derivative

For the alternative construction take one fresh common fair bit for
the *entire* independent background tuple. Its density is the half-sum
\(Q=(P_0^{\rm full}+P_1^{\rm full})/2\) of the unit-mass conditional
full-tuple densities. The original surviving conditional submeasure
is dominated by its own complete law, so
\(0\le P_i\le P_i^{\rm full}\le2Q\). The factor two is uniform in
\(k\) because the new bit is sampled only once. Adding unnormalized
\(\epsilon Q\) to each target color gives
\(\epsilon Q\le \widetilde P_i\le(2+\epsilon)Q\). Their two forward
equations retain their original target removals as the only sinks.

Write \(C_\epsilon=(2+\epsilon)/\epsilon\). The two affine-power
gradient components are
\((1-\theta)(\widetilde P_1/\widetilde P_0)^\theta\) and
\(\theta(\widetilde P_0/\widetilde P_1)^{1-\theta}\).
Each ratio is at most \(C_\epsilon\) globally, so integrating against
the original two conditional receiving measures gives (4), preserving
their full masses \(m_0,m_1\). At a time atom both endpoints and every
linear interpolation of the surviving subdensities are dominated by
the complete physical density at that time. The complete law is
stochastically continuous at deterministic times. The same gradient
bounds integrate along the exact secant. The initial thinning
convention is retained.

With varying \(\epsilon\), the term \(\epsilon\,\partial_t Q\) already
belongs to the common conservative generator. Differentiating the
additional mass leaves exactly (5), proportional to \(\epsilon'\).
Weighted AM–GM makes its bracket at least one. For a decreasing
background, an upper bound on this bracket is needed for a lower
bound on the signed time derivative. Since
\(\widetilde P_i\ge\epsilon Q\), the covered affinity is at least
\(\epsilon\), and an upper expansion can contain both
\(\epsilon^\theta\) and \(\epsilon^{1-\theta}\) cross terms.
A moving schedule, the actual sink masses, and the comparison with the
coarse face still require a joint estimate.

Dependencies read at their use points include OTR29 v1
28004b5d430372115f827be856dee0fe159d54aa (independent statuses and
continuous positive-time first receipts), NST29 v2
a0fbac212c45452d907074e56c23cd70ff49eb03, PBS29 v1
208b71a3c871059dfeadddb36c26dec525af736c and TKH29 v1
de834fc8372a05a0fb96099c6ce5b2cd486bbc49. Their physical hypotheses
are additional to the unrestricted classical target, which remains open.
