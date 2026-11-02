# Independent audit of the marked full-row current bridge

Date: 2026-11-02. Auditor: /root/physical_response.
Verdict: NO_GAP_FOUND in the stated actual EPM-law scope.

Audited covariance_marked_source_current_bridge.md (MSC), frozen Git
blob 5e68823e63cdee49a64cba532cc6e4f088ea1341, in full. The earlier
55ff04e version was reviewed first. The final version adds the requested
marked-compensator construction and the exact observation-coordinate
check for its FFC calibration. These clarifications were independently
reconstructed; the main formulas were unchanged.

## 1. Mark retention is paid before the source budget is used

On each finite annulus the simple total reverse count has a predictable
compensator. Disintegration of its finite predictable event measure gives
a predictable probability mark kernel; multiplying by the total
compensator gives the marked predictable measure. Rectangle testing and
monotone classes prove compensation. Uniqueness on a countable generating
mark algebra makes the nested-annulus versions consistent, yielding one
locally finite marked Pi. No markwise conclusion is inferred from a
coarsened scalar-category information estimate.

Under Gamma_A, both physical postphase and reverse label prevalue are
predictable, while the actual source mark is the marked integration
variable. Predictable compensation applies to that complete integrand.
Optional projection at the event supplies Y_r, and predictable projection
at the compensator supplies Y_(r-). Thus the two marked source colors
are the conditional means of y and x under one measure, exactly as
claimed. Jensen and joint convexity give the marked quadratic/KL bounds.
Exhaustion charges each physical jump once and preserves the same Y,
so there is no radial-count loss.

## 2. Source convolution and the shift convention

Let y be the noisy incoming output and o=y+ell_t(w) the receiving output.
The actual convolved postsource density is

 p(t,o-ell)a(t,o-ell,w) dt do nu(dw),

and the event color there is b(t,o-ell)+c(t,o-ell,w)/a(t,o-ell,w).
This follows by forward compensation of the ORIGINAL row, including the
same latent coefficient in the colored flux. With delta=b_post-b_pre,
the old current is therefore beta_h[2(u_N-b_pre)delta-delta^2].
Expanding the two squares with u_C gives exactly R_A+E_A with the
stated sign. In particular the receiver is the actual postphase,
not the old phase shifted twice.

Conditional Jensen under the same convolution preserves the marked
source-color budget. Student score bounds give
|delta|<=min(1,C A_t|w|). Integrating its square against the original
stable upper row yields the finite norm B. This pays absolute
integrability of the SOURCE-COLOR ERROR on all marks, even though the
two separate squares defining R need not be integrable.

## 3. The reverse score and its atomic variance

Averaging the observation noise first makes f(t,z_post,w) deterministic
as a function of its displayed arguments. It is reverse predictable as
a mark integrand. After substituting z_post=z_pre+(0,w), the same weight
is also a legal forward predictable mark integrand for bounding its
actual squared event sum.

At a predictable reverse opportunity, the score jump is actual f minus
its compensator mean. Both terms have absolute value at most one, so
the jump cap is TWO. Weighted quadratic variation gives

 <S_A>=D_A-sum_r (int_A f Pi({r},dw))^2.

This retains the predictable-atom correction. The uniform bound by D_A
and the full-row squared norm prove the L2 score convergence on annular
exhaustion. No assertion that this is a forward physical-noise martingale
is made; it is a reverse martingale with the stated future filtration.

Optional/predictable projection of I then gives
E_A/2=E[(B_0-B_T)S_A]. The actual BT is measurable in the initial reverse
field and may safely be subtracted even if that field contains extra
terminal-germ information. Physical source endpoints have zero mass;
terminal entropy loss is still retained in L through BQC.

## 4. Weighted compensator and score exponential bounds

For a weighted increasing jump source A with 0<=Delta A<=1, write
D for its predictable compensator, a>0, b=1-exp(-a). At a predictable
atom m=Delta D=E[Delta A|F_-], convexity gives

 E exp(-a Delta A|F_-)<=1-bm,
 exp(bm)(1-bm)<=1.

At continuous compensator mass, exp(-a y)-1<=-by cancels the positive
b dD drift. Localization and positivity handle infinitely many summable
weighted jumps. Thus the weighted exponential lemma is valid with
arbitrary predictable atoms. Cauchy--Schwarz yields
E exp(D_T/4)<=sqrt(E 2^A_T).

For MSC's A_A=int f^2 J, the actual forward cumulant is bounded by B
because 2^y-1<=y on [0,1]. Hence E exp(D_A/4)<=exp(B/2), uniformly in
cutoffs. The bounded-jump exponential estimate for S uses cap two and
its predictable variance; replacement by the larger D_A is favorable.
For 0<u<=1/4,

 c(2u)=2u^2/(1-4u/3)<=3u^2<=1/4.

Holder and interpolation at the paid exponent 1/4 therefore give
E exp(u|S_A|)<=2 exp(3Bu^2), with exactly the claimed constants.
The entropy variational inequality for |I-B_T|/(2L) then proves the
single-logarithm rare-error bound. Fatou and L2 exhaustion preserve it
for the full original row. No unbounded receiving intensity appears.

## 5. Full current and the full-floor calibration

Evenness and the bounded second noisy derivative justify the original
full current through centered differences. Absolute convergence of E
then defines R=T-E under symmetric exhaustion. This does not license
integrating R's two positive squares separately.

FFC originally used a fixed observation in physical coordinates. In
free coordinates its initial posterior derivative is c0 A0, while the
moving shift ell_t contributes the additional -w b'_0 term to delta'_0.
That term is odd in w and integrates to zero on the chosen symmetric
annulus. Thus the same positive T^2 leading current persists. MSC's
error is o(T^2), so its retained R also has that positive leading term.
This verifies the countertest in the ACTUAL observation convention used
by MSC, rather than silently transferring between conventions.

## Scope and remaining obligation

MSC gives a genuine full-row replacement of the coefficient-color current
by a canonical receiving-source readout current plus a vanishing error.
The source error has an actual reverse martingale pairing and no radial-
count loss. The surviving source color is sampled by its own compensator
measure; it is not the ordinary noisy posterior at a receiver. The exact
transport, observation variance and real time faces remain. Neither this
bridge nor its rare-error bound proves a positive normalized two-anchor
communication gain or the original Holder estimate.
