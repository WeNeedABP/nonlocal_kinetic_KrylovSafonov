# Independent review of the four-level entropy comparison

**Verdict — NO_GAP_FOUND.** The proof establishes the requested Euclidean
estimate for every fixed tuple satisfying
\[
 d(1-s)\log(\max(32,2d+1))\le 1/4000,\qquad 0<\lambda\le\Lambda<\infty .
\]
The exponent and norm constant may depend on the tuple. The proof gives
no conclusion outside this interval and no ratio-independent exponent.

## Provenance and scope

I reviewed the candidate independently from the audit packet and the
indicated proof texts on 13 December 2026. I checked these Git blob
identifiers against the local bytes and compared the delimited target
with the launch copy verbatim. The targets match. I used no other audit
or candidate argument. This was a mathematical review, including
independent arithmetic checks, with no formal proof assistant.

| File | Git blob |
| --- | --- |
| research/2026-12-13-order2/audit_packet.md | 1d7e3f2125be24a1679afc3693b8a008ac48a04e |
| work/gates/launch_message.txt | 524f80602f92cc3a7529e4dff5a6d3a849de0c50 |
| research/2026-12-13-order2/proof/entropy2.md | e22520e341eeae4d2e98e94aa870fe95f457b4d8 |
| research/2026-12-13-entropy/proof/entropy.tex (E) | fa03b0f9115f0c6a63604576085725bd1b5ca2c6 |
| research/2026-12-13-explicit/proof/directional.tex (directional) | 7cd2df06801c74e9c5bf5323f1379fde931e310d |
| research/2026-12-13-characterization/proof/overlap.tex (O) | bff14ffdcaf62b8cfa62d87f78c7cace50dd566c |

I checked the full candidate, the inherited parts of E, the projection
and positivity deductions in directional §§6–7, and the implication from
the observation test to the estimate in O, Theorem 1. The converse and
optimal exponent assertions in O are unnecessary for this result.

## Hypotheses and possible issues

No blocking issue surfaced. I use the local classical convention specified
in E §1 and O lines 79–83. Local continuous first derivatives in time
and position and two continuous velocity derivatives suffice. The proof
uses individual local first derivative bounds, continuity of the transport
derivative and locally uniform decay of the absolute paired small-mark
tails. It gives no extension here to a weaker interpretation based solely
on pointwise existence of principal values. No uniform derivative bound
enters. The change of integrand is exactly
\(k(t,x,v,w)=|w|^{d+2s}K(t,x,v,v+w)\). It only uses evenness in the
increment at the sender. The exterior velocity data enter through their
essential bound. Neither continuity of the multiplier nor a bound on the
proposal rate common to all rules enters the proof.

## Matrix estimate, geometry and constants

* E §2 follows by the compensated jump formula, Taylor integration on
  each small segment with weight \(1-a\), and cancellation on symmetric
  annuli. The trace integral is at most
  \(\Lambda|\mathbb S^{d-1}|/(2\Delta)\). Restricting marks to the
  velocity buffer gives the stated lower matrix bound by spherical
  integration. The two time endpoints and the two large-mark terms
  have bounded total variation. All bounds hold for any starting law.
* For fixed shifts, positive descendants omit only positive matrix mass
  on null cells. Thus \(\mathbb E_j A_{j+k}\preceq A_j\). Iterating
  the clipping upper bound four times gives
  \(\mathbb E_j\operatorname{tr}P/d\le c/(1-C_0^{-1})+C_0^{-4}
  \le1.001^2 n^{-6}\). The missing trace in \(G_j\) cancels the
  quadratic trace exactly. Applying the nuclear norm triangle inequality
  to the two padded blocks requires no commutativity. The conditional
  mean of the determinant ratio is consequently at most
  \(1-G_j/(2d)+1.001n^{-3}\). Multiplication by the inverse exponential
  and iteration on each of four residue classes costs one terminal
  determinant floor per class. The slack \(0.30-0.28=0.02\) gives
  exponential decay at each fixed \(\Delta>0\). The numerical bound
  per level is
  \(8(0.30\cdot0.024+1.01/(2\cdot32^2))=0.0615453125<0.062\).
* The prediction count uses \(d/C_0<\epsilon/4\). The new margin
  condition holds since \(80D^2\kappa/\epsilon\le20480/n^3\le0.625\).
  Conditional on earlier shifts at a fixed point, time and velocity
  bins are uniform and the remaining spatial shift is independent.
  This validates the geometric tail count in E §4. The separate
  fixed-partition martingale estimates can be averaged over shifts
  before intersecting the good events. In the common margin argument
  the displacement exponent is \(-0.55+1/2+1/24=-1/120<-\epsilon\).
  The mass-half argument gives the matrix floor simultaneously, whence
  \(W_j\gtrsim b^{-0.275\Delta N}\) suffices for the stated threshold.
  Iterating the inverse clipping bound gives the required \(U_j\) floor.

## Most fragile step reconstructed

The enlarged terminal covariance must compare the density at *every*
pair of points of a contributing child, including points arbitrarily far
out in the Gaussian metric. A local bound on the gradient of the
ordinary density alone would not give this comparison.

For a fixed start in the stated unit box, durations differ by at most
\(n^{-48}\). The child shear, its spatial block and the motion of the
free-flight center give displacement changes bounded by
\(3\sqrt d\,n^{-48}\) in position and \(\sqrt d\,n^{-22}\) in
velocity. With the original \(H\), splitting these two components in
the inverse covariance norm at \(l'\ge n^{-26}/2\) costs at most
\[
 n^3\sqrt d\left(3\sqrt6\,2^{3/2}n^{39-48}
                      +2n^{13-22}\right)\le50n^{-11/2}.
\]
The largest eigenvalue of
\(\Sigma_a^{-1/2}\Sigma'_a\Sigma_a^{-1/2}\) is \(4/a\), by the
velocity block of \(R_a\). Integration on the short duration interval
therefore compares the inverse covariances by \(e^{8n^{-22}}\).
Writing \(Q=\xi^\top\Sigma_l^{-1}\xi\), the new quadratic form with
the enlarged covariance is at most
\[
 \frac{(1+1/(4D))e^{8n^{-22}}Q+(1+4D)2500n^{-11}}{1+1/D}
 \le Q+0.01 .
\]
The normalizer ratio is at most \(\exp(2dn^{-22}+1/2)\). The extra
factor \(e^{0.005}\) keeps the product below two uniformly. This
proves (7) without bounding \(Q\). Integrating first against \(e^F-1\)
on the portion of the child in the original slab and then averaging
the comparison point over the entire child costs at most four times
its enlarged Gaussian mass by (5). The extended slab has relative
length \(5/2\). Summation and Jensen yield \(\log 11\).

## Other local comparisons

* With penalty \(\eta=3/5\), the minimization Hessian is bounded below
  by \((2\eta-1)R_l\). The Schur complement gives the lower Hessian
  \(-6R_l\). Differentiating the precision cancels transport and leaves
  \(1-1/(2\eta)=1/6\) times the nonnegative gradient square.
  The joint competitor costs \(4\eta/l\) times the squared matrix
  discrepancy. Integration costs at most \(5.01L\), below \(5.1L\).
  The integrated velocity Hessian has norm at most \(n^9\), and the
  velocity shift times the integrated spatial gradient is at most
  \(10/n\). These bounds give (3) with the indicated sign.
* The grandchild inverse chart applied to the doubled enlargement gives
  position error at most \(2\sqrt d(n^{-18}+n^{-6})\), velocity error
  \(2\sqrt d\,n^{-4}\), and time error \(2n^{-14}\). All are below
  \(n^{-3}\). Shrinkage preserves both margins. The volume factor is
  at most \(e^{2D/n^3}<2\), and the exponential reward cancels the
  full grandchild volume. At duration \(l_0\) the minimizing shift
  plus the Gaussian has whitened norm at most \(2n^3\) off probability
  \(2d/n^6\). The resulting position error after shear is at most
  \(2n^{-168}+n^{-195}+4n^{-184}\), and velocity error at most
  \(n^{-69}+4n^{-58}\). These fit the half-radii and the lost reward
  is below one.
* The positive-cell matrix substitution costs at most the product
  oscillation times trace. The displayed bound is at most
  \(6(n^{-10}+n^{-5})<1/4\). On null cells restoring the full
  negative matrix integral adds back a term controlled by the
  **upper** Hessian bound. Its normalized trace is exactly
  \(\operatorname{tr}(I-\mathbb E_j M)-c\operatorname{tr}H^{-1}\).
  Thus the error uses only the trace already budgeted in \(G_j\).
  Matrix Cauchy–Schwarz bounds the cutoff cross term by \(16/n\),
  and \(2\tau M_0(b^{-30}+n^9+n^{20})<1/2\).
  The total additive constant is below six.

## Summation and transfer

The centered increments are known at level \(j+2\), giving two
martingales with threshold \(0.0025LN\) each. The normalized entropy
cost is at most \(6/(48\log32)+5.1(0.062)+0.005<0.357268\).
The source condition fails with exponentially small probability by the
mass of \(B\). Discarding at most \(5\epsilon N\) transitions, applying
the determinant ratio floor on them and using the endpoint trace bound
gives loss at most \(0.358+5/256+5/(512\cdot12)+0.001<0.379346\).
The ball fits since \(\Delta<\epsilon/2\), and
\((1+4\epsilon)(D+(d\Delta-0.90)/\sigma)<D-0.434\).
The shift-free ball assertion follows by averaging. The fixed scale
ratio gives the stated power tail between consecutive levels.

E §7 recovers slices by a conditional velocity maximal estimate over
\(c_1r^\sigma\) future time inside the occupation horizon. Choose
\(q\in(1,10/9)\) close enough that \((q-1)Q_0<a\) and
\(pd(1-1/q)<2\). The exceptional mass then fits the slice moment.
Factoring one copy of the box convolution and summing Gaussian tails
gives the claimed \(q\)-power bound. In directional (10) one has
\(\sigma\beta=(q-1)/q>0.90(q-1)\). The paired small-mark estimate,
transport commutator and large-mark translations give its second bound
with arbitrary finite contrast. Characteristic averaging gives a positive
shell gain, and undoing velocity smoothing costs a decaying power by
the choice of \(q\). Tightness and low-frequency equicontinuity then give
strong \(L^1\) subsequential compactness.

In directional §7 the first marked jump is a predictable thinning of
the additive background. Its uniform absolute post-velocity is available
without changing the original law. On each piece of velocity side
\(r=h^{1/\sigma}\), scaling preserves the rule class. The restricted
observation is dominated by the unrestricted cutoff projection. Bounded
overlap and \(\sum p_j^q\le C(hr)^{d(q-1)}\) cancel the spatial
Jacobian cost. Integrating launch time gives a clock translation for
fixed scaled observation time. This preserves the normalized uniform
\(L^q\) bound. Approximation of a positive-measure test set before
choosing \(h\) proves positivity of every limit. Thus simultaneous
strong limits preclude vanishing common mass.

Finally O §4 bounds this observed common mass by \(C\sqrt{b_0}\)
using the squared backward test, the lower jump density into \(B_H\)
and the tail outside \(B_H\). Smooth excesses suffice by O §2's
finite-annulus approximation along the two original laws. In O §5
the backward zoom reverses transport, and clipping plus the continuous
extremal endpoints transfers the a.e. source bound to an everywhere
annular residual. At a normalized violating pair, both the residual
and the stopped exit error tend to zero since
\(L_j^{-\sigma}/D_j\lesssim L_j^{\gamma-\sigma}/S_j\).
Matching a fixed positive flagged mass in time and velocity extracts
a simultaneous spatial gap \(1-O(\gamma)-o(1)\). The terminal
rescaling has a bounded horizon independent of \(\gamma\). Coupling
the two terminal states and using the marginal moment bound on excess
gives \(P\le C\gamma\) for failure at exponent \(\gamma/p\).
Positive observed overlap therefore gives a positive Euclidean
exponent. This transfer requires no process construction for the
original unrestricted measurable kernel.
