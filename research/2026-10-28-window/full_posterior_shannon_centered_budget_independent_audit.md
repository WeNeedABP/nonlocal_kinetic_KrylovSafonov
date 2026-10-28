# Independent audit of the full-posterior centered Shannon budget

Date: 2026-10-28. Auditor: `/root/entropy_approximation/square_dini_audit`.
Candidate: `full_posterior_shannon_centered_budget.md`, FPS1--6, frozen blob
`0d3611159d2e899b79b06a85e68f78fb5e891aec`.

Verdict: **NO_GAP_FOUND** in the exact observed identities, finite centered
small-mark estimate and resulting kinetic-scale Shannon budget, for the
stated existing bounded-jump law with compact initial phase support.
The positive macroscopic term is not proved coercive for spatial labels,
and the negative power of observation scale remains unpaid.

Provenance: the auditor did not propose the candidate or supply its Hermite
argument. All of FPS1--6 was read and reconstructed directly. No previous
audit verdict is used as a substitute for these calculations. The bounded-jump
law is a premise here; this audit does not redo the repository's construction
or original-law change of measure. The quoted logarithmic LSP rate is an
inherited limitation, not a new estimate proved by this candidate.

## 1. Actual observed equation and entropy sign

For the observed velocity density, Gaussian differentiation gives
`eta^2 grad_z p_i=E[1_i(V-z)phi_r psi_eta]`. Thus the actual first flux
is exactly `z p_i+eta^2 grad_z p_i`. At a fixed increment w the forward
gain is `A_i(y,z-w,w)`; evenness in w gives the paired form. All phase
derivatives act on the observation kernels, with the actual latent
predictable coefficient still inside A_i. No original coefficient is
differentiated or frozen after conditioning on the label.

For `S=-sum_i int p_i log(p_i/p)`, its first variation in p_i is
`-log m_i`. The ordinary `z dot grad_y` term integrates to zero. The mixed
Gaussian transport term gives

    eta^2 sum_i int log m_i div_y grad_z p_i
       =-eta^2 sum_i int grad_y log m_i dot grad_z p_i
       =-eta^2 int p sum_i grad_y m_i dot grad_z m_i/m_i.

The component containing `grad_z p` cancels because `sum_i grad_y m_i=0`.
Therefore the sign and coefficient in `S'=-eta^2 F_yz+J` are correct.
There is no sign for F_yz.

## 2. Finite-annulus mark information and actual rates

Changing variables only in the forward gain gives

    J_epsilon=int sum_i A_i(y,z,w)
                    [log m_i(y,z)-log m_i(y,z+w)] nu(dw)dy dz.

With `tilde m_i=m_i a_i/a`, the two-KL identity in FPS2.1 is immediate:
subtracting the two logarithms of tilde m leaves exactly the displayed
log ratio. The original tagged posterior rates a_i remain present.

For the subtractive term,

    a D(tilde m||m)=sum_i m_i a_i log a_i-a log a.

The function `x log x` has second derivative at most `1/lambda` on the
allowed interval. Its Jensen gap is therefore at most
`Var_m(a_i)/(2lambda)=m_0m_1(a_1-a_0)^2/(2lambda)`, as stated.
Evenness yields the paired logarithmic expression with factor one half.
These are finite-annulus identities; they do not justify integrating the
two positive KL terms separately down to zero mark size.

## 3. Risk-dependent Gaussian score and posterior-log estimates

Write h=m_1 and `g_i=E[G_x|Y,Z,I=i]`. Direct differentiation gives
`grad_y h=-h(1-h)(g_1-g_0)/r`. If
`B=E[|G_x|^q|Y,Z]`, conditional Jensen bounds
`|g_1|<=(B/h)^(1/q)` and `|g_0|<=(B/(1-h))^(1/q)`.
Consequently

    h(1-h)|g_1-g_0|^2
        <=C [h(1-h)]^(1-2/q) B^(2/q).

Holder under the probability density p pays this by
`C R^(1-2/q)(E|G_x|^q)^(2/q)`. Choosing `q=2/(1-beta)>2` proves
the y Fisher bound, and the velocity-noise argument proves the z bound.
The mixed term follows by Cauchy from `|F_yz|<=sqrt(F_y F_z)`, giving
exactly `eta^2|F_yz|<=C_beta(eta/r)R^beta`.

For the posterior logarithm, the scalar ratio

    [h|log h|^q+(1-h)|log(1-h)|^q]/[h(1-h)]^alpha

is bounded on `(0,1)` whenever alpha<1, by its endpoint asymptotics and
continuity. Integrate against p and use concavity of the alpha power.
This proves FPS3.2 for the true observed posterior and true tag, including
the small-risk power. The arguments require no pre-observation phase density.

## 4. Critical centered Hessian estimate, without shifting the kernel

Fix w, s in [-1,1], and set `b=s w/eta`. Use the original observation
variables `G_v=(z-V)/eta`, `G_x=(y-X)/r`. For a Hessian entry a,beta,
define `H_(a,beta)(u)=u_a u_beta-delta_(a,beta)`. The exact identity is

    partial_(z_a z_beta) A_i(y,z+s w,w)
      =eta^(-2) E[1_i phi_r(y-X)psi_eta(z-V) k_t(w)
          exp(-b dot G_v-|b|^2/2) H_(a,beta)(G_v+b)].

This is an identity between Gaussian factors at the same latent state.
In particular `k_t(w)` has not been evaluated at a shifted state or a
different path. Bounding its absolute value by Lambda is legitimate even
if it depends on the entire actual past and on the initial tag.

After multiplying by `|log m_i(y,z)|`, using the triangle inequality and
integrating y,z, the sum in i is bounded by

    C eta^(-2) E[ |log m_I(Y,Z)| W_b(G_v) ],

where `W_b` is the absolute Hermite polynomial times
`exp(-b dot G_v-|b|^2/2)`. If `|b|<=1`, its L^q norm under a standard
Gaussian is bounded uniformly in b for every finite q. Indeed exponential
tilting contributes at most `exp(q(q-1)/2)` to its q-th moment, and only
polynomial moments of a Gaussian with a bounded, q-dependent mean remain.

Given beta<1, choose `1<q'<1/beta` and set `alpha=beta q'<1`.
Holder with conjugates q,q', followed by FPS3.2, gives

    E[|log m_I| W_b]
       <=||W_b||_q (E|log m_I|^(q'))^(1/q')
       <=C_beta R^(alpha/q')=C_beta R^beta.

This proves FPS4.3 exactly. No independence between the posterior logarithm
and the observation noise was assumed; Holder uses their actual joint law.

Taylor's centered formula bounds `delta_w^2 A_i` by
`|w|^2 int_(-1)^1(1-|s|)|D_z^2 A_i(z+s w,w)|ds`.
For `|w|<=epsilon<=eta`, the preceding bound is uniform in s and w.
The stable radial integral is `C epsilon^(2-sigma)/(2-sigma)`. It proves
absolute integrability of the paired entropy integrand and precisely
FPS4.2, hence the small-mark limit and FPS4.1. The restriction sigma<2
and the strict exponent beta<1 are used explicitly.

## 5. Chain rule and phase cutoffs are justified at fixed positive scales

Here is a direct implementation of the candidate's alternative justification.
Both tags have positive mass. Bounded jumps and compact initial support give
uniform finite-horizon moments of every fixed order. Choose a compact phase
set carrying a fixed positive amount of each tag uniformly in time.
The Gaussian convolution then gives, for fixed r,eta,

    -C_(r,eta,T)(1+|y|^2+|z|^2) <= log p_i(y,z),
    p_i(y,z)<=C_(r,eta).

It follows that `0<=-log m_i<=C_(r,eta,T)(1+|y|^2+|z|^2)`.
The observed equation has weighted L1 time derivatives: the transport
terms are Gaussian derivatives times finite latent moments, and the paired
collision term is controlled by weighted Gaussian Hessian integrals times
the finite stable second moment of the bounded mark range. All needed
weights are polynomial; the available moment bounds pay them uniformly
on a fixed time interval.

Thus the densities have locally absolutely continuous time versions in
the corresponding weighted L1 space. Their positive posterior entropy
has the ordinary chain rule, since the first variations `-log m_i` have
the displayed common quadratic bound. The derivative is integrable.
For spatial integration by parts, logarithms times the transport flux
and Gaussian derivatives are integrable by the same polynomial moments.
The score cross terms are integrable by Gaussian score bounds and Cauchy.
Expanding phase cutoffs therefore have vanishing errors.

The full collision limit follows from the centered estimate in section 4;
finite macroscopic annuli are harmless, with receiving logarithms at a
bounded velocity shift still bounded by a quadratic phase weight.
This gives the stated distributional time identity and its integrated
form for the absolutely continuous entropy representative. It does not
need a separately integrable infinite reveal term.

## 6. Combined budget and exact limit of its use

On `eta<|w|<=R_0`, the negative KL term is at most
`C eta^(-sigma)R`. Since `R<=1/4` and beta<1, this is at most
`C eta^(-sigma)R^beta`. Keeping the positive macroscopic term and applying
the centered small-mark and mixed-Fisher bounds gives FPS5.1.
The choice `eta=r^(1/(1+sigma))` makes both coefficients equal in scale
to `r^(-sigma/(1+sigma))`, proving FPS5.2 for sufficiently small r.

Additional velocity observation reduces conditional Shannon entropy.
For the spatial-only posterior, the MAP error is at most `2R_x`, and both
are at most one half. Concavity and monotonicity of binary entropy on
that interval give `H(I|Y)<=h_binary(2R_x)`. This verifies FPS5.3.
Whole-occupation visibility supplies the usual vanishing noisy-observation
Bayes error for almost every physical time, hence an integrated vanishing
entropy by domination. It supplies no sign for the mixed Fisher term and
no equality between the two actual mark rates after positive blur.
An error decaying only as a negative power of a logarithm does not pay
the strictly negative power of r in FPS5.2, for any fixed beta<1.

## 7. The reveal-split diagnostic and Hellinger identity

At initial time in FPS6, the posterior is independent of z and the two
actual rates are distinct constants. Hence `m'=m`, the centered jump
entropy is zero, and tilde m differs from m at every finite observed y.
The strictly positive integral `int p a D(tilde m||m)` is independent of w.
Its full small-mark integral is infinite, as is the identical positive
term involving m'. Both statements hold within the actual bounded-jump
stable class at this initial time; no all-time spatial classifier is asserted.

For the affinity, changing variables in the finite-annulus gains gives

    2 A'_jump=int[a_0 f^2 g'/f'+a_1 g^2 f'/g'
                                      -fg(a_0+a_1)].

The source's U,V satisfy `UV=fg sqrt(a_0a_1)`. Expanding
`(U-V)^2-fg(sqrt(a_0)-sqrt(a_1))^2` recovers the bracket exactly.
In the same initial-time example the two nonnegative integrands are
equal and strictly positive after phase integration, so both full mark
integrals diverge. Changing this entropy does not remove the need for
centering.

## Remaining obligation

No substantive gap was found. The fragile step is FPS4.3: it succeeds
because the receiving Gaussian is rewritten relative to the ORIGINAL
observation noise, while the original latent coefficient is retained.
Shifting the coefficient or treating the tagged rates as common would
be a different and unjustified argument.

The theorem leaves an explicit power loss and proves no spatial overlap
lower bound for its positive macroscopic term. A temporal observation that
also shifts position would need a separate label-conditioning argument.
Neither that obligation nor the unrestricted Holder target is resolved here.
