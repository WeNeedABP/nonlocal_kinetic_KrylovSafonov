# Independent audit of the signed fractional source-age defect

Date: 2026-11-03. Auditor: /root/communication.
Verdict: NO_GAP_FOUND in SFE's conservative pure-jump, fixed-positive-copy
rectangle scope. The result compares two genuine signed currents; it
does not give a favorable absolute sign for either current.

## ASF1. Exact source and inherited interfaces

Candidate: alternative_signed_fractional_source_age_current.md,
frozen blob 6bfbe0aa1e39929c97734233957dd037f3a72a4e.

I read it completely and independently reconstructed the relative kernel
expansion, the perspective tangent and refitting terms, the heavy-source
weighted LVM extension, and the four-face asymptotic. CST's actual
PREhistory comparison and weighted signed-current construction were
checked in communication_audit_centered_source_age_transfer.md,
f55e1ba3ce07289bf98b757c2aef3d25f254d69c.

The copy derivative/profile input was independently opened in that audit:
Hou--Zhang, https://arxiv.org/html/2410.18614v2,
Theorem 1.1 (1.13)--(1.14) and Lemma 1.5 (1.17) at q=0.
It concerns the additive copy only.

## ASF2. Genuine heavy source and the exact ballistic convolution

The interval max(1,sigma)<gamma<min(2,1+sigma) is nonempty at every
0<sigma<2. The radial ratio of Gamma_gamma to the original stable
lower density tends to zero at both zero and infinity, because
gamma>sigma. A fixed sufficiently small rate lambda_0 therefore
defines a genuine finite channel inside the original row.
Its first moment is finite, its second is not, and its count has
the ordinary deterministic-rate Poisson moments.

The focal Dynkin estimate is uniform in every actual starting velocity.
It applies after an unbounded genuine source mark with exactly the
same constant. For each PREhistory, the actual postsource future and
the ordinary future convolved with the scaled source mark are each
compared with the SAME ballistic expression. This proves SFE5 by
two conditional estimates and L1 contraction. There is no coupling
claim for strong feedback solutions from distinct velocities.

The initial immutable tag remains in the shared PREhistory.
Averaging the true source lags, including the explicit seed, gives
SFE6 with total mass lambda_0 and an O(eta^(1+sigma)) remainder at
fixed spatial blur. The source convolution is kept exact, so no
unavailable second source moment is used.

## ASF3. Relative fractional kernel error

At unit copy scale, the stable density and its first two derivatives
have the stated polynomial tail bounds. Small shifts therefore obey

    |delta_z^2 g(x)|<=C |z|^2 g(x),       |z|<=1.

For large shifts, splitting at |z|=|x|/2 gives the convolution estimate
against |z|^(-d-gamma). The large-z part is bounded by
C|x|^(-d-gamma), which is at most Cg(x) because gamma>sigma.
This proves the relative generator bound SFE9.

The exact density of u times the source mark is
c_gamma u^gamma(u^2+|z|^2)^(-(d+gamma)/2). After even symmetrization,
subtracting its fractional leading kernel yields the absolute
difference bound

    C |z|^(-d-gamma) min(1,u^2/|z|^2).

Multiplying by u^gamma and the small-shift second difference gives
the radial integral

    u^gamma integral_0^1 r^(1-gamma)
                                 min(1,u^2/r^2) dr.

Splitting at r=u proves its O(u^2) bound for gamma<2.
The large-shift part is bounded by the previous convolution estimate
times u^(gamma+2), and is also O(u^2) for u<=1. Scaling gives the
pointwise relative remainder in SFE10.

For u>ell the L1 remainder is at most 2+C(u/ell)^gamma.
After the exponential lag average, its contribution is bounded by
C(eta/ell)^2 when eta<=ell: exponential decay beyond u/eta=ell/eta
absorbs this fixed power. This step does not use a hidden second
moment of Gamma_gamma.

The relative generator bound persists after convolution with either
nonnegative colored prior. Choosing eta/ell sufficiently small makes
the proposed first-order colored approximation positive, with at least
half the original colored density. Its colored masses are preserved.
This positivity is essential to the later perspective calculation.

## ASF4. Information sign, coefficient, and posterior refitting

For the unnormalized generator L_gamma, its product identity is

    L_gamma(b^2)-2b L_gamma b
        =integral |b(x+z)-b(x)|^2 |z|^(-d-gamma)dz.

Self-adjointness consequently gives SFE16 with exactly the full
increment debit in SFE15 and no extra factor two. Positive-copy
relative derivatives bound the posterior's first two derivatives,
so the small-jump integral is finite for gamma<2; boundedness of b
pays the large jumps. The relative L_gamma p bound pays the remaining
integrations and cutoff removal.

The quadratic perspective has the exact tangent remainder
int bar p(bar b-b)^2. The positive colored approximation controls
bar b-b uniformly by C eta^gamma ell^(-gamma); hence this remainder
is O(eta^(2gamma)ell^(-2gamma)).

The actual-to-approximate joint variation controls both the perspective
error and the mismatch under the ORIGINAL density p. The pointwise
inequality using bar P|B-bar b|^2, followed by bar P>=lambda_0 p/2,
gives the stated O(delta) estimate with no square-root loss.
Thus SFE18 reconstructs. At a fixed blur its errors are o(eta^gamma)
precisely because gamma<2 and gamma<1+sigma.

## ASF5. Weighted LVM survives the unbounded source mark

Take max(0,sigma-1)<beta<sigma/2. Then 2beta<sigma, so the original
upper-row maximal bound pays the exact moment used with the Poisson
count Cauchy--Schwarz estimate. The source count does not need to be
independent of the full velocity trajectory for that estimate.

The simultaneous source/age product term contains the TRUE POSTvelocity.
Its compensation requires only

    integral |z|^beta Gamma_gamma(z)dz<infinity,

which follows from beta<sigma<gamma. No second source moment appears.
The bounded spatial primitive, bounded even generator of psi_beta,
and positive transport term therefore give the weighted collapsed
local q moment exactly as in CST/LVM. The same conditional copy
profile pays the observed flux and the spatial entropy boundary.

The constants in this existence/cutoff passage may depend on eta.
They are used only at fixed eta before the spatial cutoff is removed.
They do not enter the uniform weak approximation or its signed-current
asymptotic.

## ASF6. All four faces and the precise signed limit

At the spatial level a source changes neither X nor I, so the true
reaction remains eta^-1(lambda_0 mu-n_eta). The perspective calculation
has the negative ordinary-density mismatch square. Solving the
complete directed balance for the current difference gives SFE19
with its positive reaction and mismatch terms on the right and
all four EWR faces.

The seed makes the initial discrepancy exactly zero. The three
remaining face discrepancies are O(eta^gamma) at fixed copy floor;
after the normalization eta^(1-gamma) they vanish. The bulk leading
term has the positive sign in lambda_0 W-W_eta. The normalized
coefficient A_(eta,gamma)(t)/eta^gamma converges to
Gamma_Euler(1+gamma), and its integrated initial layer costs at most
eta Gamma_Euler(2+gamma) by direct Fubini.

The normalized bulk errors have exponents
2-gamma, 1+sigma-gamma and gamma, all strictly positive.
The normalized face errors are no larger than those displayed in
SFE22 for eta<=1. This proves the exact signed limit and its stated
copy-floor dependence.

The theorem leaves both absolute currents uncontrolled. It also leaves
fine-copy integrability, nonlinear posterior-age transfer, repeated
source-age transforms, and weighted genuine death terms outside its
main conservative conclusion. Those limitations are correctly stated.

