# Independent audit of the bounded-jump mesoscopic Gaussian occupation estimate

Date: 2026-11-03. Auditor: `/root/defect`.
Candidate: `comm_bounded_jump_mesoscopic_krylov.md` (BMK), frozen
`dc1a06fd59d5ed3061528a43e62c3f088cdf179f`.

Verdict: **NO_GAP_FOUND in the stated positive-copy theorem and its spatial
marginal consequence.** There is a material provenance correction: BMK1--4
reconstruct an already checked repository theorem, CGL/EGR. The general
moment-only scope is also already stated explicitly in the prior root audit.
The spatial marginal interpolation is a useful separate addendum. Neither
version supplies the original-color trace at the mesoscopic copy floor.

## ABM1. Exact sources and scope of this reconstruction

I read the entire frozen BMK candidate and independently reconstructed the
Gaussian error, entropy differentiation, two absorptions and marginal
interpolation. I also recovered and read the following exact predecessors:

* CGL, `../2026-11-03-window/alternative_coarse_gaussian_density_lindeberg.md`,
  `30ccb3719267ffb6905b01a80228fee0fa2039a1`.
* EGR, `../2026-11-03-window/root_even_jump_gaussian_information_remainder.md`,
  `4db0612314b36aa0beba4dd8837a298f26f0f699`.
* Prior root audit,
  `../2026-11-03-window/root_audit_coarse_gaussian_and_threshold_correction.md`,
  `0a824cb8feb217b6d39348caa47fd05a347fcc7a`, especially CGA2--4.
* DCG, `../2026-11-03-window/alternative_diffusion_classifier_scale_gate.md`,
  `522767e944672549fedf06a4cc3590192fb52fe3`.

Fresh primary-source check: Hao--Zhang, *Harnack estimates for nondivergence
kinetic equations*, arXiv:2609.15534v1, Section 2.1, Lemmas 2.2--2.5 and the
triangular proof of Theorem 2.7,
https://arxiv.org/html/2609.15534v1 . I checked its exact covariance convention,
leverage, fixed-matrix perspective and amplitude telescope. Its unsmoothed
local-diffusion conclusion is not imported into the jump law.

The actual row in BMK is predictable, even, supported on `|w|<=R`, and has
uniformly elliptic half-covariance A and fourth moment at most `C_4 R^2`.
The proof uses these actual moment bounds before expectation. It needs no
Markov selection, coefficient derivatives or initial phase density.

## ABM2. Fourth-order receiving error: exact geometry and constants

The free-coordinate identity is pathwise:

    Z_s=(X_s-sV_s,V_s),    dZ_s=L_s dV_s,
    L_s=(-sI,I)^T.

The symmetric row contributes one half of the two-sided increment. Its
second-order Taylor coefficient is therefore exactly
`A=(1/2) integral w tensor w n(dw)`. The centered remainder is fourth order;
odd first and third terms cancel before the row is integrated.

The shear sending `L_s` to `L_0` also sends `Sigma_(s,s+h)` to

\[
 \Sigma_h=\begin{pmatrix}h^3 I/3&-h^2 I/2\\-h^2 I/2&hI\end{pmatrix},
 \quad
 \Sigma_h^{-1}=\begin{pmatrix}12h^{-3}I&6h^{-2}I\\
                              6h^{-2}I&4h^{-1}I\end{pmatrix}.
\]

Thus `L_s^T Sigma_(s,s+h)^(-1)L_s=4I/h`, with no growing physical-time
shear constant. Under `g_(a Sigma)=N(0,2a Sigma)`, a physical mark w has
squared whitened length `4|w|^2/(a h)`.

To check the stronger pointwise remainder, write the Gaussian in whitened
coordinates. A fourth directional derivative is a polynomial of degree at
most four times that Gaussian, multiplied by the fourth power of the
whitened direction length. If `h>=R^2` and `a>=a_0>0`, the shift
`theta L_s w` has whitened length bounded by a structural constant.
Completing the square, and absorbing its polynomial into a broader
Gaussian, gives

\[
 |D_{L_s w}^4g_{a\Sigma}(z+\theta L_s w)|
       \le C_{d,a_0}|w|^4h^{-2}g_{4a\Sigma}(z).
\]

The constant can depend on `a_0`; BMK's stated structural dependence allows
this. The fourfold enlargement is ample even when the normalized shift
bound is greater than one. It does not compare a broader Gaussian from
above by a narrower one.

Apply this at the actual source phase and integrate the actual row there.
Its fourth moment is bounded before expectation, leaving exactly the
same incoming law in the convolution:

\[
 |e_{s,t}^a(z)|\le C R^2(t-s)^{-2}
                          (\mu_s*g_{4a\Sigma_{s,t}})(z).
\]

The row can depend on all prior history; no independence is used. The
error has zero total spatial mass because both the centered jump response
and its quadratic differential approximation have zero integral.

At fixed terminal t, differentiation of the lower covariance endpoint is
`partial_s Sigma_(s,t)=-L_sL_s^T`. The negative `aI` in the local observed
equation consequently has the correct sign. The state matrix measure is
`q_s=E[A_s delta_(Z_s)]`; whether one writes `Z_s` or `Z_(s-)` is immaterial
under `ds dP`, since the compensator is absolutely continuous in time.

## ABM3. Power pairing and finite-matrix entropy are legitimate

Put `f=p_(s,t)^a` and `f_4=p_(s,t)^(4a)`, where the latter superscript is
an amplitude. Holder and probability-convolution contraction give

\[
 \int f^{p-1}f_4\le\|f\|_p^{p-1}\|f_4\|_p
                    \le\|f\|_p^p.
\]

This proves the error bound `C R^2 h^{-2} H_(s,t)^a` in the actual power
balance. It is the step that avoids a false pointwise Gaussian comparison.

For fixed physical s, both `mu_s` and `q_s` stay fixed while the copy
covariance is varied. The scalar perspective `z^2 r^(p-2)` is convex for
`1<p<2`, including signed z. Hence the sum of its matrix entries decreases
under additional Gaussian convolution. Since the conditional matrix has
operator norm at most `Lambda_0`, its squared Frobenius norm is at most
`d Lambda_0^2`, giving BMK's perspective upper bound.

Differentiating one entry with `q=fb` yields the negative quadratic form

\[
 f^p\{2|\nabla b|_\Sigma^2
  +4(p-1)b\langle\nabla b,\nabla\log f\rangle_\Sigma
  +p(p-1)b^2|\nabla\log f|_\Sigma^2\}.
\]

Completing the square in `b grad log f` leaves exactly
`2(2-p)/p` times `f^p|grad b|_Sigma^2`. The sign and constant in BMK11
therefore check.

Integration by parts in the observed local equation gives a negative
elliptic square plus the divergence of the conditional matrix. The latter
has squared norm at most d times the sum of its component derivatives.
Young's inequality gives BMK12 with denominator `4(lambda_0-a)`. The
leverage identity then converts this directional derivative to the
covariance quadratic form and produces `C(p-1)/h` times the amplitude
decrement.

At a fixed positive time gap all these differentiations are justified.
Gaussian convolution has finite uniform density and integrable
derivatives. Conditional Gaussian-score Jensen bounds also show that
the density Fisher integral and conditional-matrix derivative integrals
are finite without a moment assumption on the prior. Multiplication by
`f^(p-1)` costs only its finite uniform bound. Spatial cutoffs may then be
removed using these integrable quantities. The actual time derivative is
locally integrable from the second and fourth jump moments. There is no
unproved formal chain rule at zero copy width.

## ABM4. Both triangular absorptions use the same lower face

The integration region is `epsilon<=t<=T`, `0<=s<=t-epsilon`. Its upper
s-face is exactly the claimed `F_epsilon`, after setting `s=t-epsilon`.
Its incoming face has mass one and Gaussian supremum at most `C t^(-2d)`;
it is bounded by

    C integral_0^T t^(-2d(p-1))dt,

which is finite precisely in the stated range `2d(p-1)<1`.

For the matrix decrement, congruence reduces the covariance comparison to
`2 Sigma_h <= Sigma_(8h)`. In dimension one the difference has matrix

\[
 \begin{pmatrix}170h^3&-31h^2\\-31h^2&6h\end{pmatrix},
\]

whose determinant is `59h^4>0`; in general it is tensored with the identity.
Therefore the amplitude decrement is at most the age decrement between h
and 8h for ONE fixed matrix measure. Integration in `dh/h` leaves at most
`log(8)` times its value at the lower age epsilon. The upper logarithmic
face has a favorable sign and is dropped. The amplitude comparison
`g_(a0 Sigma)<=2^d g_(a Sigma)` then bounds that same lower value by the
same lower-face amplitude integral appearing in `F_epsilon`.

For the fourth-order error, increasing h adds a positive semidefinite
covariance to the same `mu_s`. Thus `H_(s,s+h)^a<=H_(s,s+epsilon)^a`, and

\[
 R^2\int_0^{T-\epsilon}\int_\epsilon^{T-s}
   h^{-2}\int_{a_0}^{a_1}H_{s,s+h}^a\,da\,dh\,ds
          \le {R^2\over\epsilon}F_\epsilon.
\]

All lower-face integrals are finite before absorption, because epsilon is
positive. First select p close enough to one that the matrix coefficient
is at most one quarter; then select `C_0` large enough that
`epsilon>=C_0 R^2` makes the error coefficient at most one quarter. The
proof of BMK3 follows with precisely its stated parameter dependence.
No varying physical cutoff enters this telescope.

## ABM5. Spatial marginal and normalization checks

The determinant-one map `(y,v)->(y+(s+epsilon)v,v)` sends the observed
phase center to `(X_s+epsilon V_s,V_s)` and the covariance to

\[
 2a_*\begin{pmatrix}\epsilon^3I/3&\epsilon^2I/2\\
                     \epsilon^2I/2&\epsilon I\end{pmatrix}.
\]

The sign of the cross block is positive in these OUTGOING coordinates;
the reflected current-phase version in CGL instead has a negative cross
block. They are related by a determinant-one shear and have the same full
phase power norm. The spatial marginal is exactly the one asserted by BMK.

For a full density f, set `H(x)=integral f(x,v)^p dv` and
`M_2(x)=integral |v|^2 f(x,v)dv`. A split at velocity radius L gives

    integral f dv <= C L^[d(p-1)/p] H^(1/p) + L^(-2) M_2.

Optimizing yields the displayed exponents of H and M_2. Replacing M_2 by
`integral(1+|v|^2)f` only increases the right side. Raising to

    r=[2p+d(p-1)]/[2+d(p-1)]

makes the two powers sum to one, so spacetime Holder uses exactly the
phase power bound and the second-moment budget. The latter is uniform
because the velocity second-moment rate is `2 tr A<=2d Lambda_0`, and the
independent Gaussian adds only `O(epsilon)` velocity variance.

For suppressed stable rows, the factor `T_R=R^(sigma-2)` gives uniformly
elliptic covariance and fourth moment `O(R^2)` by polar integration. The
large-mark suppression cost is not part of BMK's occupation theorem and
does not vanish in this normalization. A copy age `epsilon=R^b`, `0<b<2`,
is above the theorem's floor for sufficiently small R. No zero-copy limit
at fixed R is permitted. The stated lattice example correctly shows why
the moment-only assumptions cannot permit such a limit.

## ABM6. Provenance correction and the remaining trace

CGL3--5 already contain the same widened Gaussian, power pairing,
fixed-matrix telescope and `R^2/epsilon` absorption. EGR gives the related
same-prior binary information error. The prior root audit CGA3 explicitly
observes that the proof uses only evenness, maximum jump size, elliptic
covariance and a fourth-moment bound. Thus BMK's general hypotheses do not
constitute a new extension beyond that saved statement.

The reconstruction is valid and makes the separate spatial marginal
consequence explicit. It should be preserved as such, with predecessor
links, rather than counted as a second independent new density theorem.

DCG also already isolates the exact unfinished application. After
suppression, an available receiving error `D_R alpha` is divided by the
near-extreme classifier threshold of order
`alpha log(1/physical_blur)`. The alpha cancels. At mesoscopic polynomial
copy scales, an available exponential `D_R` does not give a vanishing
trace. Merely sending alpha to zero first at fixed R does not repair this
particular ratio. The finite-state diagnostic there is only a warning
about generic suppression estimates, not an admissible target example.

Therefore a genuinely new next step must improve the suppressed-law
profile/receiving trace or replace that classifier argument. BMK/CGL alone
do not imply original-label fidelity after the Gaussian observation,
unsmoothed density, Borel-set hitting, common-color overlap, or the exact
unrestricted Holder target.
