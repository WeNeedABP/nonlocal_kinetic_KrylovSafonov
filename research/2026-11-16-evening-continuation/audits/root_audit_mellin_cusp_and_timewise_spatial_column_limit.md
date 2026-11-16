# Independent audit of the Mellin cusp and actual spatial column obstruction

Date: 2026-11-16 UTC. Reviewer: /root.

CANDIDATE_VERSION: MCL26 v2,
notes/fourier_mellin_cusp_and_timewise_spatial_column_limit.md,
Git blob e2b3767e4c4cfec3710b5739866cab8428ebab0c.
The complete v1 at 97df7d7767178fcf234c797b0876da45b018b0dc was
reconstructed first; the exact v1-to-v2 diff was then checked.

REVIEW_MODE: separate-worker written mathematical reconstruction. The
author reported the mechanism and the reviewer requested the explicit
even Fourier recording and two scope clarifications. This is not a
blinded review, external expert certification, or formal verification.
No numerical computation is used for the Mellin sign.

VERDICT: NO_GAP_FOUND in MCL1--7 at the stated proper-class scope.
In particular the construction is an actual full-activity law and an
actual mixed-time L2 obstruction, not only an invariant distribution
calculation. It is not a target counterexample.

## 1. Mellin identity and the sign of the small-c coefficient

The Riesz convention is consistent: the Fourier transform of
|y|^(-d+beta) is C_d(beta)|eta|^(-beta) for the declared transform.
Physical evenness places 1-cos(eta.w) at the OUTPUT eta, with the two
coefficient modes shifting the input transform. Scaling w by |eta|
therefore gives exactly |eta|^(sigma-beta)R_beta(c). The singularity
at w=-ce is locally integrable since inversion w/|w|^2 has invertible
Jacobian there and beta<d. Near zero the paired physical symbol pays
two powers of |w|; the complete large tail is integrable.

The distributional identification has enough absolute control. For
each fixed w, multiplication by the coefficient cosine is a Fourier
shift on a Schwartz test. After the shift, the integral of the
absolute Fourier test times the positive Riesz multiplier and
1-cos(eta.w) is finite by the same scaling formula. This justifies
the mark/Fourier interchange. The direct physical paired-test
integral is also absolutely finite against the locally finite Riesz
measure, including its remote senders. No delta term at zero can
be inserted into the resulting locally integrable multiplier.

For q_(0,c)=1-cos(c y.w/|w|^2), the change w=c|y|z gives full covariance
c^(2-sigma)|y|^(2-sigma)M(y/|y|). The radial integral is finite at
both ends. Its angular radial/tangential eigenvalue ratio is 3-sigma,
so half the covariance matrix is C0[I+(2-sigma)e tensor e]. This
checks the tensor, not just its trace.

Writing s=2-sigma and f(r)=r^(s-d+beta), the first divergence of
f(I+s e tensor e) is

    [(1+s)beta+s^2-d] f(r)e/r.

The second divergence multiplies this by beta-sigma and r^(-1).
This gives exactly MCL8. In d=2 put alpha=beta-sigma in (-2,0).
The locally integrable kernel |y|^alpha has Fourier transform
C_2(alpha+2)|eta|^(-alpha-2). Applying Delta proves the negative
Fourier coefficient in MCL9 directly. Since alpha is nonzero and
not an exceptional homogeneous degree, the derivative extension
has no free delta term. Combining the two signs gives the positive
coefficient in MCL10 when B_beta>0.

At sigma=1/4, beta=1/40, B_beta=181/160>0. The dominated convergence
used in the covariance limit is valid on compact sender sets by
the full second moment. Outside twice the compact test support,
only marks comparable to the sender reach the test and the cosine
defect is O(c^2), leaving c^sigma after normalization. Its Riesz
sender integral is finite. Thus the positive small-c asymptotic
is a distributionally justified limit and fixes one strict epsilon<1.

## 2. The finite subinvariant source

The Student cutoff makes chi mu a finite positive measure with the
same small-radius mass c r^beta. Its adjoint product identity is
locally absolutely integrable: on small marks a smooth first
cutoff difference pays |w|, and sigma<1; on large marks the stable
tail and the Riesz density are integrable at remote senders.

On the negative part of the cutoff difference, |y-w|>|y|, so the
Riesz density at the sender is at most the density at y. The
relative cutoff difference is at most C min(|w|,1)chi(y).
This proves the lower bound -K nu0 with every receiving mark kept.
It does not estimate an unknown positive part by a signed integral.

The positive distribution F=L*nu0+Knu0 is locally a measure.
Monotone smooth expanding cutoffs, together with the uniform
|L phi_R|<=C R^(-sigma), show that its total mass is exactly K.
Hence the positive source is finite. The family

    e^(-Kt)nu0+int_0^t e^(-Ks)P_(t-s)^*F ds

has mass one and solves the original forward equation, since
F-Knu0=L*nu0. Forward characteristic uniqueness identifies it with
P_t^*nu0, proving the actual lower domination. There is no appeal
to stationarity of an infinite probability law.

## 3. Actual law, representation, and focal clock

FMP v1, blob f61c863c3375a4b1fafcf8c65dceda872340ddc6, and its
matching audit 0b02deaf61f031ad5797c7af79dff6864a9435e5 were read
at the complete existence/uniqueness and representation interface.
The symmetric two-atom recording in MCL v2 is essential for the
literal evenness premise on FMP's Gamma. It represents one real
cosine mode at each mark and has total variation one. The same
recording works for the kinetic pair of frequencies.

For the nonkinetic row, the bounded characteristic equation has
strict contraction epsilon. The forward uniqueness argument works
for finite probability families as used in Section 2. For the
kinetic row, FMP-A permits Borel time dependence and unbounded
frequency labels; at every fixed nonzero mark and physical time
the row is continuous in phase. Its cutoff construction and
actual law therefore apply. The unbounded label near T does not
require a time-continuity assumption absent from FMP.

The coordinate Y=X+(T-t)V has no transport drift and jumps by
(T-t)w. Substitution gives exactly the autonomous nonkinetic q
and clock integral (T-t)^sigma dt. Nonkinetic uniqueness identifies
its law. Actual cadlag velocity is bounded on each finite path
interval, so Y_T=X_T. The weak endpoint passage preserves positive
measure domination. The extension by the additive row after T
places the eventual local L2 failure at an interior time.

## 4. A positive physical-time obstruction

The uniform stable upper maximal estimate, starting at V0=0,
gives a p moment of the velocity supremum for p<sigma even though
sigma<1. Integrating velocity gives
P(|X_T-X_t|>r)<=C((T-t)/r)^p. Thus the terminal cusp lower bound
persists, with half its mass, through a window of length
c r^(1+beta/p). Both its spatial radius and its time width are
retained in the Cauchy--Schwarz test.

For d=2, beta=1/40, p=1/8 the resulting squared L2 lower bound is
c r^(1+beta/p+2beta-d)=c r^(-3/4). It diverges. Every neighborhood
of the interior point (T,0) contains these one-sided cylinders.
The actual occupation measure therefore has no locally L2 density
there. Full spatial-frequency/time L2 Plancherel would imply such
a density and is excluded for this row and initial measure.

## 5. Scope and precision changes

The original velocity is atomic. The initial spatial cusp is finite
and positive but is not a bounded smooth native product birth.
The timewise frequency labels vary with time. Consequently this
example does not refute the fixed outgoing-label column conjecture
or a column theorem restricted to the genuine receiver. It also
proves no failure of absolute continuity, weaker Lp integrability,
colored overlap, or the exact classical Holder target.

The fixed activity ratio epsilon is close to one; the ellipticity
ratio lambda/Lambda is close to zero. MCL v2 makes this distinction
explicit. These restrictions are part of the reviewed conclusion.
The author's subsequent possible sigma-finite invariance or smooth
receiver extensions are not included in this audit.
