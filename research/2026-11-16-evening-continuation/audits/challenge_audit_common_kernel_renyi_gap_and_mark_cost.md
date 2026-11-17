# Independent audit of the common-kernel Renyi gap and finite mark cost

Date: 2026-11-17 UTC. Reviewer: /root/challenge_geometry.
Candidate: ../notes/fourier_common_kernel_posterior_renyi_gap_and_mark_cost.md
Version: RGC26 v1.
Frozen candidate Git blob: **5e4bb67488e2cd36187ecfe573ed54564cb0def0**.
Verdict: **NO_GAP_FOUND in RGC1--7's stated algebraic and finite-channel scope**.

The reviewer read the complete candidate and independently reconstructed
the sharp scalar constants, conditional data-processing deficit, Shannon
version and exact collision current. The reviewer did not help derive
these calculations. This audit does not certify an infinite-activity
kinetic occupation theorem or the unresolved native source interface.

## 1. Exact statement and allowed hypotheses

The scalar comparison has \(1<\gamma\le2\), \(r\ge0\),
finite \(\gamma\)-moment and a COMMON coefficient label
\(q\in[\lambda,\Lambda]\). Its sharp constant is
\[
 \frac{(\Lambda-\lambda)^2}{2\gamma(\gamma-1)}.
\]
There is no cap on \(r\), and no bounded second moment is required
when \(\gamma<2\).

The posterior version requires \(\nu=r\mu\), the same observation
kernel for both measures, and the same latent coefficient \(q\).
It does not identify the two different coefficient posteriors.
The finite-channel current additionally requires a FINITE mark
measure, a fixed convolution commuting with each jump, and the
stated regularity/integrability of observed densities. It isolates
the collision derivative. It does not include a kinetic transport,
time-varying observation, birth or renewal term.

The candidate's gamma-general result is the posterior inequality.
Its exact displayed collision current RGC6--7 is for the RELATIVE
SQUARE, namely gamma=2. No general-power collision identity is
claimed in this version.

## 2. Sharp scalar inequality reconstructed

For \(m=Er>0\), set \(s=r/m\) and \(s_t=1+t(s-1)\).
Cauchy--Schwarz gives
\[
 (E|s-1|)^2
 \le E[(s-1)^2s_t^{\gamma-2}]\,E[s_t^{2-\gamma}]
 \le E[(s-1)^2s_t^{\gamma-2}],
\]
because \(E s_t=1\) and \(z^{2-\gamma}\) is concave for this range
of gamma. At gamma=2 its factor is exactly one.

For full rigor with only a finite gamma moment, the proof can be
read through the pointwise Taylor identity
\[
 s^\gamma-1-\gamma(s-1)
 =\gamma(\gamma-1)(s-1)^2
      \int_0^1(1-t)[1+t(s-1)]^{\gamma-2}\,dt.
\]
The integrand is nonnegative, so Tonelli is valid. When s=0 the
endpoint singularity is integrable because gamma>1. An infinite
second derivative at t=0 does not require a finite second moment
and does not invalidate the integrated identity. The first-order
term has expectation zero. This proves RGC2 with exactly
gamma(gamma-1)/2.

Subtracting the midpoint of the coefficient interval yields
\[
 |\operatorname{Cov}(r,q)|
  \le \frac{\Lambda-\lambda}{2}E|r-m|.
\]
The scaling powers of m then give RGC1 exactly.
For m=0, nonnegativity forces r=0 almost surely; the stated zero
convention is correct.

On two equal atoms with r=m(1+epsilon),m(1-epsilon), and q at the
opposite coefficient endpoints, the covariance is
m(\Lambda-\lambda)epsilon/2. The gamma-gap equals
\[
 m^\gamma\gamma(\gamma-1)\epsilon^2/2+O(\epsilon^4).
\]
The ratio tends to the displayed constant. Thus the constant is
globally sharp for each stated gamma. At gamma=2 the quadratic
comparison is exact in this example.

## 3. Conditional and Shannon versions

For each observation y,
\[
 A_\nu-A_\mu
    =\operatorname{Cov}(r,q\mid Y=y)/\bar r(y).
\]
Multiplying RGC1 on that conditional fiber by
\(\bar r^{\gamma-2}\) gives
\[
 \bar r^\gamma|A_\nu-A_\mu|^2
 \le \frac{(\Lambda-\lambda)^2}{2\gamma(\gamma-1)}
            [E(r^\gamma\mid Y)-\bar r^\gamma].
\]
Integration gives RGC4. The zero-bar-r set has r=0 conditionally,
so its zero integrand is legitimate. This argument uses no spatial
or velocity density and no normalization of a rare color.

The Shannon claim follows directly by the same Taylor argument
for s log s: the Hessian is 1/s_t and the Cauchy--Schwarz companion
factor is E s_t=1. It gives
\[
 E[s\log s]\ge\tfrac12(E|s-1|)^2.
\]
Conditional rescaling and division by the conditional mean give
exactly the RGC5 coefficient \((\Lambda-\lambda)^2/2\).
This direct proof needs only finite relative entropy; it does not
silently assume a gamma moment above one in order to take a limit.
The same two-atom perturbation proves sharpness.

For a separate label q(z,w) at each w, the same scalar deficit
bounds each covariance. There is still one copy of that deficit
FOR EACH mark. No integrability in w follows from the pointwise
conditional inequality.

## 4. Exact finite-channel collision identity

Write \(r=\bar r\) just in this paragraph, and let
\(Q_\mu=mA_\mu,\ Q_\nu=m(A_\mu r+c_w)\) be the two observed
collision fluxes at mark w. Since the same fixed convolution
commutes with the jump, these are their exact forward fluxes.

Differentiating \(H_{\rm obs}=\int n^2/m\), integrating the
forward jump differences by duality and retaining the sender
coefficient gives
\[
 2Q_\nu\Delta_wr-Q_\mu\Delta_w(r^2).
\]
The identity
\(\Delta_w(r^2)=2r\Delta_wr+(\Delta_wr)^2\)
then leaves
\[
 -mA_\mu|\Delta_wr|^2+2mc_w\Delta_wr.
\]
This proves RGC6, including its sign and coefficient. No derivative
of either posterior coefficient appears, and no receiving symmetry
has been inserted.

Subtracting the same constant collision row theta in BOTH observed
equations changes A_mu to A_mu-theta and leaves c_w unchanged.
For beta=lambda-theta>0, Young's inequality is
\[
 2c_w\Delta_wr\le(\beta/2)|\Delta_wr|^2+(2/\beta)c_w^2.
\]
At gamma=2, the scalar result is
\[
 \int m c_w^2\,dy
 \le\frac{(\Lambda-\lambda)^2}{4}
                         (H_{\rm full}-H_{\rm obs}).
\]
Therefore the remaining error at each mark is
\[
 \frac{(\Lambda-\lambda)^2}{2\beta}
                         (H_{\rm full}-H_{\rm obs}).
\]
Integration against Pi multiplies it by its TOTAL mass J.
This is exactly RGC7, with the retained negative beta/2 square.

## 5. The mark cost is real and is not hidden in a constant

For the full stable cutoff \(|w|>\epsilon\),
\[
 J=\int_{|w|>\epsilon}\nu(dw)
   =\frac{c_{d,\sigma}|\mathbb S^{d-1}|}{\sigma}
                                  \epsilon^{-\sigma}.
\]
Thus the error displayed in RGC7 genuinely diverges as the cutoff
decreases. A shared information deficit for every w does not
eliminate this factor. The candidate says so explicitly.

For an original-even q and symmetric cutoff measure,
\(c_w(y)=c_{-w}(y)\), hence the covariance integral may be paired
into a second difference of rbar before estimation.
That is an algebraic identity, not an automatic uniform bound:
the sharp covariance estimate alone still offers no second-difference
regularity or small-mark decay. The candidate does not claim otherwise.

This finite-channel argument also does not directly place the natural
row \(qg(v+w)/g(v)\) in the fixed scalar interval: its receiver factor
is unbounded in the sender/mark pair. Any natural-law application must
retain or separately handle that factor and its actual observation
weights. The candidate confines the label statement to the bounded
original row and leaves the full kinetic/natural interface open.

## 6. Normalization and provenance limits

The inverse power of gamma-1 in RGC4 is not removable.
A payment containing one factor gamma(gamma-1) removes that factor
and leaves an order-one information deficit; it does not create
another small parameter. Under Shannon normalization the finite
deficit in RGC5 remains the relevant object.

The older KSE/QPS/QPE/QOC/NFI source/reference warnings in Section 4
are background scope bindings, not premises needed to prove RGC1--7.
I did not re-audit their entire prior constructions here.
In particular this audit asserts no deterministic relative-density
cap, all-birth source-score bound, or actual X-time occupation result.

No correction is requested in the frozen candidate. The useful
established result is the sharp common-kernel conditional gap bound
and its exact finite-channel square ledger. The unrestricted
small-mark aggregation, kinetic transport, true source and native
fine-face obligations remain unproved exactly as stated.

