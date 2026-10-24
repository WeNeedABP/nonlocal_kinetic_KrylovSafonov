# Independent audit of the Gaussian potential entropy rectangle

## CANDIDATE_VERSION

Complete GP1–GP4 in `gaussian_potential_entropy.md`, frozen Git blob
`1250a73807037f7152c27bba472effe6ada60165`.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate spawned LLM reviewer, not the root author of this candidate.
The reviewer read the complete frozen text, the new BPC5–BPC6 statements,
the separate BPC5–BPC6 audit, and the load-bearing Bessel-potential and
finite-source interfaces. The reviewer had previously audited PP1–PP5
and BPC1–BPC4; that prior involvement is disclosed and does not constitute
authorship of GP1–GP4. A separate child reviewer independently reconstructed
GP1 and GP3 after reading the current candidate. The child inherited this
task context, so a blinded review is not claimed.

The principal reviewer reconstructed GP2 and GP4 and also checked the
Gaussian matrices and entropy endpoint directly. Author labels and prior
verdicts were visible but were not used in place of calculations. No
mathematical source was edited. This is written LLM scrutiny, not formal
verification or expert certification.

## SCOPE_CHECKED_AND_NOT_CHECKED

The complete conditional rectangle is checked for the actual killed CB7
cutoff laws in one space and one velocity dimension, `1<sigma<2`,
`beta=2-sigma`, every fixed `m>0` and `c>0`, and the positive collision
coefficient bounds and finite signed source supplied by BP2. The fixed-time
posterior and Fisher inequalities also hold for the arbitrary finite
nonnegative priors stated in the proof.

The estimate is uniform over microscopic cutoffs, radial complexity,
deterministic interior starts, and `0<epsilon<1`, at fixed displayed
parameters. No uniform Bessel entropy-drop bound as m or beta tends to
zero is certified. The signed mixed integral remains unpaid. No entropy
absorption, unconditional projected occupation, or full-target Holder
theorem is established.

## VERDICT

**NO_GAP_FOUND** in complete frozen GP1–GP4.

## ISSUES

No material mathematical gap located. In particular, the negative vertical
Gaussian diffusion is retained and paid by a finite entropy drop, rather
than by an unavailable positive lower bound on the posterior ratio. The
coefficient-gradient estimate uses generalized relative entropy for unequal
masses. The unbounded-ratio argument supplies the required integrated
inequality; the positive-h identity and the finiteness of its local terms
can additionally be justified by the Gaussian score estimates reconstructed
below.

## GP1: potential equation, Gaussian covariance, and signs

The BP2 identity is
`T mu = beta^(-1) partial_vv(a J_beta mu) + R`, including the separately
specified initial trace and horizon-killing measure. Applying `J_m` commutes
with `partial_vv`. Its logarithmic multiplier derivative is
`-m eta/(1+eta^2)`, so the transport commutator is exactly
`-m partial_x partial_v R_v(J_m mu)`. This gives GP1.1 with the stated sign
and coefficient m, without commuting the variable a through a convolution.

Direct integration of the quadratic Gaussian exponent gives

\[
\Phi_h=c\left(\frac h2\eta^2-\frac{h^2}3\eta\xi
                     +\frac{h^3}{12}\xi^2\right).
\]

Differentiating in h gives the symbol of `-B_h`. Its diffusion matrix in
the order `(x,v)` is

\[
D_h=c\begin{pmatrix}h^2/4&-h/3\\-h/3&1/2\end{pmatrix}.
\]

The matrix of `M_h-B_h` is
`c [[h^2/12,-h/6],[-h/6,1/2]]`, which is positive definite for `h>0`.
Equivalently it is the positive weighted integral of the rank-one matrices
of `A_r`. The covariance of `S_h` has determinant proportional to `h^4`,
so its two-dimensional density supremum is `C_c h^(-2)`.

For Fourier transport `partial_t-xi partial_eta`, the smoothing
commutator has symbol
`xi partial_eta Phi_h = c h xi eta-c h^2 xi^2/3`. This is precisely
the symbol of `M_h-c partial_vv`. Thus the negative vertical diffusion
in GP1.4 is real and has the stated magnitude. All the convolutions
commute with the remaining constant-coefficient derivatives and with
`R_v`, yielding the exact displayed smoothed equation.

## GP2: generalized relative entropy and unbounded labels

BPC5 with `r=2` compares gamma shapes `m/2` and `(m+beta)/2` and gives

\[
\int (dQ/dP)^2dP
\le(\Lambda')^2
\frac{\Gamma(m/2)\Gamma(m/2+\beta)}
     {\Gamma((m+\beta)/2)^2}M.
\]

Positivity gives `Q<=Lambda' J_(m+beta) mu`, so this comparison applies
to the actual Q, despite the coefficient being inside the outer convolution.
For `phi(u)=u log u-u+1`,
`(u-1)^2-phi(u)=u(u-1-log u)>=0`. Therefore
`K(Q|P)<=M+integral (dQ/dP)^2 dP`, with no equality-of-masses requirement.
Common probability convolution contracts this convex label functional.

For two positive smooth densities solving the same auxiliary diffusion,
differentiate the perspective `p phi(q/p)`. Its partial derivatives are
`1-b` and `log b`, where `b=q/p`. Integration by parts cancels the mixed
terms and gives

\[
\frac d{dh}\mathcal K(q_h\mid p_h)
=-\int\frac{p_h}{b_h}
          (\nabla b_h)^T D_h\nabla b_h.
\]

The vertical Schur complement is

\[
c/2-\frac{(ch/3)^2}{ch^2/4}=c/18.
\]

Hence the full quadratic form bounds `(c/18)|b_v|^2`, independently
of h. This is the correct coefficient in GP2.3.

For the integrated estimate with an unbounded initial label, set
`r=dQ/dP` and clip it into `[1/L,L]`. These labels converge in `L1(P)`
and their initial generalized entropies converge by dominated convergence,
using an integrable multiple of `1+r^2`. Each clipped pair obeys the
bounded positive-label identity. At positive h, the smoothed numerators
and derivatives converge locally uniformly, because the Gaussian kernels
and derivatives are bounded and the initial measures converge in total
variation. The denominator is fixed and strictly positive when M is
nonzero. Fatou passes the nonnegative gradient energy. Discarding the
nonnegative terminal relative entropy gives

\[
\int_\varepsilon^1\!\int p_h\frac{|(b_h)_v|^2}{b_h}
\le18K_*M/c.
\]

Changing the numerator mass through the lower clipping is harmless:
each flow preserves its own mass, and the generalized entropy identity
does not require the two masses to coincide.

### Positive-h finiteness and the exact identity

These local calculations are not hiding an unproved integrability of an
unbounded logarithm. For a fixed nondegenerate Gaussian kernel G and any
finite prior P, the score of `G*P` is the conditional expectation of the
Gaussian score. Thus every finite score moment under its own density is
bounded by the corresponding Gaussian moment times the prior mass.
The same statement holds for the logarithmic h-derivative of `S_h`,
whose kernel quotient is a quadratic Gaussian polynomial.

Write `p=S_hP`, `q=S_hQ`, and `b=q/p`. The second-moment comparison gives
`integral p b^2<infinity`. Moreover

\[
\int q|\nabla\log p|^2
\le\left(\int p b^2\right)^{1/2}
     \left(\int p|\nabla\log p|^4\right)^{1/2}<\infty,
\]

and `integral q|grad log q|^2` is finite by the Gaussian score bound.
Their sum controls the relative Fisher energy. Also
`b(log b)^2<=C(1+b^2)`, so `integral q(log b)^2` is finite.
These estimates are uniform on compact positive h intervals. They
justify the integrated chain derivative
`(1-b)partial_h p + (log b)partial_h q` by Cauchy–Schwarz and Fubini.
They also make the spatial cutoff errors in its integration by parts
vanish. Thus the exact identity is valid almost everywhere in positive
auxiliary time, in addition to the direct truncation proof of the
integrated bound.

Finally, expanding `partial_v(bp) partial_v log(1+p)` gives the main
positive square plus `p b_v p_v/(1+p)`. Young's inequality gives
GP2.4 because `p^2/(1+p)<=p`. Its error coefficient is exactly one
half, so multiplication by `1/beta` and the preceding budget gives
`9K_*M/(beta c)`. No lower bound on b itself has been inserted.

## MOST_FRAGILE_STEP_RECONSTRUCTED: paying the negative Gaussian term

Subtracting a vertical Gaussian exponent from the smoothing exponent
gives the exact identity

\[
\Phi_h-\frac{ch}{6}\eta^2
=\frac{ch}{3}(\eta-h\xi/2)^2.
\]

Thus `S_h` factors as independent vertical heat noise of parameter
`ch/6` and a positive rank-one Gaussian convolution. Write the latter
convolved with the original prior as a new finite prior of mass M.
Its spatial projection has a density for every positive h, since the
rank-one Gaussian has a nonzero x component. Conditional on the spatial
coordinate, the remaining velocity density is a mixture of translations
of `j_m*G_(ch/6)`. The vertical score is a conditional average of that
reference score, so Jensen gives exactly

\[
I_v(p_h)\le M I(j_m*G_{ch/6}).
\]

The mixing prior may depend on h; this does not affect the pointwise
inequality, since it is not differentiated. This reasoning is valid for
singular original spatial or velocity measures.

The gamma-Gaussian representation of `j_m` is

\[
j_m(v)=\frac1{\sqrt{4\pi}\Gamma(m/2)}
 \int_0^\infty s^{(m-3)/2}e^{-s-v^2/(4s)}\,ds.
\]

Scaling `s=v^2r` near zero gives the stated power singularity when
`m<1`; at `m=1` the singularity is logarithmic; for `m>1` the value
at zero is finite. These have integrable `j_m |log j_m|`. Splitting
the exponential in half and using the arithmetic-geometric mean
inequality gives an exponential upper tail bound for `|v|>=1`,
which also controls the negative entropy part. Hence the differential
entropy is finite for every fixed `m>0`. The conditional Gaussian
variance gives the second moment `2 E S=m`.

For positive heat times, differentiation and integration by parts in
`partial_t f=partial_vv f` give
`partial_t Ent(f_t)=-I(f_t)`. The Gaussian in this proof has variance
`2t`, so there is no additional factor of one half. Integrating from
a positive lower endpoint is legitimate. To remove that endpoint,
convolution Jensen gives `Ent(j_m*G_t)<=Ent(j_m)`. Lower
semicontinuity relative to a fixed Gaussian reference, together with
the exact second-moment convergence `m+2t -> m`, gives the reverse
liminf. Therefore

\[
\int_0^{c/6} I(j_m*G_t)\,dt
=\operatorname{Ent}(j_m)-\operatorname{Ent}(j_m*G_{c/6})<\infty.
\]

Changing variables `t=ch/6` proves GP3.4 with its factor `6M/c`.
This does not assume finite Fisher information of the unsmoothed
Bessel density. Since
`integral |p_v|^2/(1+p)<=I_v(p)`, multiplication by c pays the
entire entropy contribution of the negative vertical diffusion.
This is a finite budget for each fixed m and c, not a claimed
uniform small budget as m tends to zero.

## GP4: source, signed flux, and rectangle

At every fixed positive h, `p_h` and `q_h` have integrable derivatives
of all required orders. The coefficient square terms are finite by
the score bounds above. The physical right-side terms are in `L1`
apart from the finite signed time measure source. Pulling back along
kinetic characteristics therefore gives the same `L1` BV structure
used in PP5. On the actual density range
`0<=p_h<=C_c h^(-2)`, the entropy derivative has supremum at most
`C_c(1+|log h|)`. Convolution contracts source total variation.
This controls its absolutely continuous, singular continuous, and
atomic contributions after integration in h. At an atom, it bounds
the actual entropy difference across the density jump, not an
undefined evaluation of a density representative. It includes
the prescribed horizon-killing atom.

The local collision contribution is GP2.4 with factor `1/beta`.
The positive matrix diffusion contributes `-E_(M_h)`, and the
negative vertical diffusion contributes at most `c I_v(p_h)`.
Integration by parts of the mixed term gives

\[
\int\Psi'(p_h)(-m\partial_x\partial_vR_vp_h)
=m\int\partial_vR_vp_h\,
                 \partial_x\log(1+p_h),
\]

which is exactly the sign in GP4.1 and GP4.3. For fixed epsilon,
this signed integral is finite by the integrable derivative of
the resolvent kernel and bounded derivatives of the Gaussian
smoothing. No absolute-value estimate uniform at h equal to zero
is assumed.

The auxiliary flow preserves each physical-time mass and satisfies
`-partial_h H(p_h)=E_(B_h)(p_h)`. Since `B_h<=M_h`, its integral
gives `H(p_epsilon)-H(p_1)` with the sign written in GP4.2.
Integrating the physical inequality in h and time consequently gives

\[
\begin{aligned}
\int_0^T H(p_\varepsilon)\,dt
\le{}&\int_\varepsilon^1H(p_h(0))\,dh
 +\int_0^T H(p_1)\,dt
 -\int_\varepsilon^1H(p_h(T))\,dh\\
 &+C_{m,\beta,c,\Lambda'}T
 +C_c\|\mathcal R\|_{\rm TV}
 +\mathcal I_{m,\varepsilon}.
\end{aligned}
\]

For a density of mass at most one and supremum at most B,
`H(p)<=M[1+log(1+B)]`. This bounds the initial term by an
integrable logarithm even for a point start, and bounds `H(p_1)`
by a structural multiple of M. The terminal entropy is nonnegative
and can be discarded. The coefficient and negative-Gaussian budgets
were verified above. This proves exactly GP4.3, with the signed
mixed integral still appearing with coefficient one.

If the stated absorption inequality is subsequently supplied with
the required uniformity, Gaussian approximate-identity convergence
and convex entropy lower semicontinuity give joint spacetime entropy
of `J_m mu`. A fixed positive fraction of the Bessel noise lies in
any chosen positive-radius interval, so the BP3.4 strip comparison
then yields the original projected occupation modulus. This verifies
the conditional consequence within the existing classical-domain
bridge, without asserting its missing absorption hypothesis.

## SOURCE_AND_HYPOTHESIS_CHECKS

The exact load-bearing files were checked at these versions:

- `bessel_potential_bridge.md`:
  `ec1a7315d199f68aac831d57d81caf6d6eebdcc7`, for BP2's positive
  collision potential, actual killed-law convention, and finite source.
- `bessel_posterior_comparison.md`:
  `bf58b3f7d7e95126cbc4276bf6eedbc17e458a66`, for BPC5's arbitrary
  prior second moment; its r equal to two formula was reconstructed
  directly here. BPC6 is contextual and is not needed to prove GP4.3.
- `projected_potential_bridge.md`:
  `97f18f53ff0425574eb01974ecea36dc177a4be7`, for the source BV
  argument, rechecked here with the Gaussian density bound.

The Gaussian auxiliary formulas were derived directly; no unsupported
substitution of order two into a fractional theorem is required.
Generalized relative entropy accommodates unequal masses, all posterior
comparisons accommodate singular priors, and the actual killed-law
source includes the terminal atom. Constants in the rectangle are
finite at fixed m, beta, c, and coefficient bounds.

The only unbounded auxiliary-time contribution not estimated is the
displayed signed mixed transport integral. The parameter choice
`m=kappa beta` changes its prefactor and supplies BPC5–BPC6 moments,
but does not prove absorption. The full target remains unresolved.
