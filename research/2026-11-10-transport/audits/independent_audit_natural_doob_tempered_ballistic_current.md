# Independent audit of the natural Doob and tempered ballistic current

Date: 2026-11-10 UTC. Auditor: `/root/repository_recovery`.

Candidates read completely at the following frozen versions:

- DOP, `../notes/natural_doob_odd_and_tail_scalar_current_payment.md`,
  Git blob `998d6c31f1610640cf7a01d08b6c8466d52ad052`.
- TBC, `../notes/tempered_ballistic_copy_scores_and_conditional_native_ledger.md`,
  Git blob `f23d3bc7796fb18dc49b423d1a43ad40fd456cfc`.

The exact BPS source, blob `d636cb0366a843dbf1820ea8e55afec6abc6eed7`,
was also read in full for the endpoint and pathwise cancellation arguments.
This audit reconstructs the kernel and current calculations below. It does
not independently reconstruct the full native law or its original PDE
realization. TBC Section 4 states those as separate premises.

**Verdict: NO_GAP_FOUND within the candidates' stated auxiliary and
conditional scope.** The full native covariance estimate remains open.
This is mathematical scrutiny, not formal verification or target closure.

## 1. Global floor, small odd part, and the complete physical tail

For h(v)=<v>^(-m), m=d+sigma, the elementary inequality
<v+w><=sqrt(2)<v><w> gives the global lower ratio
h(v+w)/h(v)>=2^(-m/2)<w>^(-m). Thus the reference coefficient
A_0 ell(w) is genuinely below every physical tilted row when
A_0 is chosen below the displayed lower constant. A full stable
reference coefficient A_0 without ell is not justified.

The bounded logarithmic gradient of h gives a uniform O(|w|) odd
part on |w|<=1. The original q is even in w, so it does not contribute
an additional odd part. The ratio's even part is uniformly bounded on
this unit ball. The large-mark rate is uniformly finite: for large v,
split at |v+w|=|v|/2. On the outer part the ratio is bounded; on the
inner part |w| is comparable to |v| and integration of h(v+w) costs
only int h, which is finite because m>d. This proves DOP5 with the
whole tail, rather than a receiver truncation.

Under one fixed actual prior, binary covariance has the exact identity

    Cov(I,Q|O)=u(1-u)[E(Q|O,I=1)-E(Q|O,I=0)].

The uniform integrated tail bound may therefore be conditioned under
each tag and integrated in w. This gives DOP8 even though Q has no
uniform pointwise upper bound on the complete mark space.

For the symmetric pair w,-w, the covariance current is exactly
2 c^e S+2 c^o Z, and the negative pair N is at least
delta(S^2+Z^2). Young's inequality pays 2 c^o Z using at most N/2,
with residual C|w|^2[u(1-u)]^2. Its mark integral is finite for
every sigma<2 and is bounded by C times the same-prior risk.
The complete large-mark negative square is favorable and can be
discarded for the claimed upper bound. This reconstructs DOP9--15
without adding a second source square to the current.

## 2. Scaled Levy density and the uniform tail/core split

For W_tau=int_0^tau r dS_r, rescaling the jump at time r by
a_tau=tau^(1+1/sigma) gives

    n_tau(z)=A_0 |z|^(-d-sigma)
       int_0^1 t^sigma <tau^(1/sigma)z/t>^(-m)dt.

The powers cancel exactly: a_tau^(-sigma) tau^(sigma+1)=1.
Restricting t to [1/2,1] gives the uniform lower density
c |z|^(-m)<z>^(-m); removing the tempering gives the upper density
C|z|^(-m). For |z|>=1, one and two derivatives of each factor,
divided by that factor, are bounded by C|z|^(-1) and C|z|^(-2).
The t integral preserves those bounds. This verifies TBC3--5.

A small fixed g=c<z>^(-2m) is below every n_tau, including near
zero. The proposed smooth cutoff produces a nonnegative finite-rate
part f_tau which equals g near zero and n_tau outside radius two.
Its mass is bounded above and below uniformly in tau. Its normalized
density rho_tau is bounded below by c<z>^(-2m), and its first two
derivatives are bounded in absolute value by C rho_tau. The compact
transition annulus has a uniform positive lower bound, so derivatives
of the cutoff do not create a missing relative-score term.

The remainder b_tau is supported in a fixed ball, has uniformly finite
second moment, and dominates a stable density on a fixed smaller ball.
These facts are uniform as tau tends to zero; no tail asymptotic at
fixed tau has been used as a uniform bound.

## 3. The bounded-jump density and full relative scores

The bounded-jump exponent B_tau is entire. Near the mark origin,
the factor 1-cos(zeta.z) and its relevant derivatives are dominated
by C_zeta |z|^2. Bounded jump support supplies domination on every
fixed complex strip. The small stable lower floor gives

    Re B_tau(xi+i eta) >= c|xi|^sigma-C_eta.

Indeed the real-axis lower bound follows from the fixed stable ball;
the complex correction is at most
int(cosh(eta.z)-1)b_tau(z)dz, uniformly finite. Fourier inversion is
therefore smooth to every finite order. Shifting one coordinate of
the inversion contour by a fixed imaginary amount has vanishing outer
edges: polynomial multiples of exp(-c|xi|^sigma) remain integrable,
also when 0<sigma<1. Choosing the coordinate of largest |y_l| and
the appropriate shift sign gives the claimed uniform exponential
upper bound for each derivative of q_tau.

Uniform second moments put at least half of q_tau's probability mass
in one fixed ball. The one-jump compound-Poisson term then supplies
the full scaled density lower bound c<y>^(-2m). This term has a
uniformly positive coefficient because the finite rate is bounded
above and below. No pointwise positive lower bound for q_tau itself
is needed.

For every term with at least one tail jump, place derivatives on a
rho_tau factor. Its relative derivative estimate controls the result
by the same positive convolution term, uniformly in the number of
jumps. The zero-tail-jump term has exponentially decaying derivatives,
which are absorbed by the polynomial lower bound of the full density.
The Poisson series converges locally uniformly with these derivatives.
This proves TBC6 for both first and second derivatives, with the exact
kinetic scale a_tau, and proves positivity of the full density.

## 4. Positive-floor derivative and posterior calculus

The additive independent copy has instantaneous mark displacement
tau w, giving TBC13 with the coefficient A_0 ell(w). Its second
difference has L1 norm at most
C min(1,|w|^2 tau^(-2/sigma)); its full ell nu integral is finite
and at most C/tau. On every positive parameter strip this is an
integrable common majorant.

For clarity, local L1 differentiation can be justified by fixing an
earlier positive copy floor and convolving its smooth density with
the remaining independent increments. The density and its first two
spatial derivatives are L1, and the time-varying translation generator
is strongly continuous on this class. Symmetric finite-mark cutoffs
converge with the displayed majorant. This proves the density identity
in L1, rather than inferring it only from a formal characteristic
function derivative.

Convolution of a positive measure preserves the relative scores.
Differentiating log(P_1/P_0), then the logistic map, gives TBC14.
The zero-color case has zero risk and is handled separately. The
logarithmic bound for u(1-u) also permits its local comparison at
shifted points inside one copy scale. This is the comparison needed
for the small-mark second-difference bound in TBC24.

## 5. Signed physical and copy current

The pathwise identity

    d[X_c+(L-c)V_c]=(L-c)dV_c

is used before expectation. The principal-value generator in TBC15
includes the odd ratio's compensated drift; one must neither delete
that drift nor add it a second time.

Let Delta=u(o+tau w)-u(o). For a physical forward jump, the Brier
perspective derivative is

    E[Q((I-u(o+tau w))^2-(I-u(o))^2)|O=o]
                       =-2 c Delta+a Delta^2.

Physical age c=L-tau runs backwards in tau, reversing that sign.
The independent copy has zero conditional covariance with the tag
and contributes +A_0 ell(w)Delta^2. Their sum is precisely TBC21.
All conditioning is under the same actual latent prior and observation;
the projected coefficient is not declared common between labels.

On positive floors, the even small-mark density derivative is paid by
a second kernel difference, the O(|w|) odd coefficient by a first
difference, and all large physical marks by the integrated tail bound.
These are L1 estimates after averaging the latent physical states.
They do not differentiate q or a conditional coefficient in space.
The density perspective is locally absolutely continuous, so the
current identity holds almost everywhere on each positive strip.

Finally Q^e=q(1+E_h), where |E_h|<=C|w|^2. The covariance of q E_h
is at most C|w|^2 u(1-u), and its paired posterior increment is
bounded. Its entire small-mark action costs C times the risk. Together
with DOP, this gives TBC23 with its retained half-negative square.

## 6. Native faces and exact application restrictions

Under TBC Section 4's explicit native premises, reset receiving energy
and the ordinary posterior give the unweighted spatial risk bound
TBC17 by the conditional-variance identity. This uses the true receiving
posterior, not an independently fitted source posterior.

At the fine face, the observation converges in probability to the actual
physical position, retaining the birth coordinate. Bounded continuous
approximation to an optimal estimator gives the stated upper limit
of risk. It does not assert continuity of risk under weak convergence.

At the coarse face, the positive copy density at a fixed positive age
is continuous under translation in L1. Actual path continuity at birth
and local L1 continuity of the copy law thus give total-variation
convergence of both colored observations. The product birth receiver
spreads each spatial color into a density bounded below on a common
fixed ball, using the stated mass and moment inputs. This proves the
positive coarse risk; adding independent copy noise cannot reduce it.

One application detail must remain explicit. TBC presently assumes
the birth receiver equals r_*. The GSR construction from DCA initially
has the different positive product receiver r_0 kappa/a_0. The coarse
argument itself works for that fixed positive continuous receiver as
well, and no later current calculation uses equality of the two receiver
densities. Nevertheless an application should state that harmless
generalization or supply a later actual reset cohort; it should not
silently identify those receivers. This is a restriction of the stated
application interface, not a gap in the conditional TBC theorem.

The remaining original even-row covariance has only the displayed
C(1+1/tau) times risk bound. Its clock is not integrable at zero.
No estimate here controls that covariance by an integrable clock,
turns weak spatial convergence into fidelity of a changing decoder,
or establishes the exact Holder target. Both candidates correctly
retain that unresolved obligation.
