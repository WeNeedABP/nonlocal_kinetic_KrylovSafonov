# Independent review of the directional entropy bound

**Verdict — NO_GAP_FOUND.** The argument gives the requested interior
Euclidean Hölder estimate if $1-s\le 1/(16dR)$, including equality,
for $R=\Lambda/\lambda$. I also find the strict sufficient condition
following (9) valid. The exponent and estimate constant may depend
on the tuple. This is an independent written mathematical check by
a Codex agent on 13 December 2026, without formal verification or
external peer review.

## Scope and versions

I used the following local Git blobs.

| File | Git blob | Scope |
|---|---|---|
| work/large_order.md | 777ff384fc4d4368b3be7ab49a45531af9143571 | Whole argument, including (1)–(11) and the final contradiction |
| checkpoint.md | 928383268f2133d7f605ad3633b8b1620af42744 | Original marked problem and classical convention |
| research/2026-12-13-characterization/proof/overlap.tex [O] | bff14ffdcaf62b8cfa62d87f78c7cace50dd566c | Theorem 1, especially failure implies zero infimal observed overlap, and its supporting arguments |

The marked target, both markers included and final newline excluded,
has 1508 bytes and SHA-256
6471c5b268738d6b7e19b5de5acaef919cb66a382863228ea0baac238ef8ce64.
The reviewed note has 25667 bytes and SHA-256
cbd167d722a8d6d27c00807301e3ff73b8650a57126c16b174205328a32b3fa0.
I verified the blob identities of [P], [U] and [U review] against the
note's table. Their arguments or earlier verdicts are unnecessary
inputs to this check. I reconstructed the projection and positivity
steps in the new note directly. This review does not address optimality,
connectedness, separate parameter ranges or unrelated assertions in [O].

## 1. Which implication is needed from [O]

The target has the full exterior in velocity and evenness in the
increment at each sender. The hypothesis on a classical solution
used here is the one in the checkpoint and [O] §1. In particular
the derivative bounds and locally uniform convergence of the
absolute paired small tails are individual and interior. The proof
needs no bounds on such moduli in terms of the fixed data.

The needed contrapositive is that failure at all positive Euclidean
exponents forces zero infimal overlap of $(U,X_U)$ for two fixed
starts at rest at $0,e_1$, under one common rule, with $U$ independent
uniform on $[1,2]$. I checked the following chain in [O].

* In the backward change of variables the signs of time and spatial
  displacement give $-r^\sigma(\partial_t+v\cdot\nabla_x)$ on the
  original function. The receiving jump scales by $r$, so the pulled
  generator has the compensating positive sign and size $r^\sigma$.
  Clipping the essential bound preserves interior values and preserves
  the receiving integrals almost everywhere by Fubini. The residual
  inequality for a compact extension costs at most $CBH^{-\sigma}$
  beyond the receiver buffer $H$ at amplitude $B$. The two endpoints
  from the signs of paired increments and the transport term are
  continuous, extending the a.e. inequality throughout the sender
  box. Truncation of just the excess and linear interpolation between
  sign choices give a single Borel annular rule there. This step
  respects arbitrary original measurable kernels and exterior data.
* Failure at Euclidean exponent $\gamma/p$ forces diverging weighted
  kinetic quotients since $d_\sigma\le C|z-z'|^{1/p}$ on the core.
  In [O] §5, for the chosen pair, $L_j=b_j/r_j\to\infty$ and
  $D_j\gtrsim S_j L_j^{-\gamma}$, where $D_j$ is the amplitude and
  $S_j\to\infty$. The weight comparison on the enlarged backward box
  gives the stated normalized growth. Since $r_j\le L_j^{-1}$ and
  $\gamma<\sigma$, both the source and far receivers cost $o(1)$.
  Removing an exit at the actual stopped value costs
  $O(L_j^{-\sigma}/D_j)$, also $o(1)$. For any coupling on a bounded
  horizon the normalized gap above one has expected positive part
  $O(\gamma)+o_j(1)$ by the marginal tail bound and the growth
  estimate. The moment needed is $2\gamma_0<\sigma$.
* The first background flag on a short subinterval after clock two
  yields a uniform positive common submeasure of stop time and
  post-velocity, with bounded positions. This follows from compensation,
  the bounded flag rate, and the uniform pre-state tail. Coupling
  that submeasure, then bounding the complement by the excess
  estimate, leaves a deterministic simultaneous pair with the same
  velocity and gap $1-O(\gamma)-o_j(1)$. Its separation $D$ is
  positive for small $\gamma$ and bounded above independently of $j$.
  A rotation, flight subtraction and scaling by $D^{1/p}$ pull back
  to the prescribed starts. Only an upper bound on $D$ is needed to
  set the original horizon. The transformed annulus is finite per
  rule even when the separation shrinks. Coupling the terminal laws
  bounds the infimal terminal overlap by $C\gamma$ after $j\to\infty$.
  Sending $\gamma\downarrow0$ gives zero.
* For a smooth rule with terminal overlap $b_0$, the two complementary
  backward tests near the minimum classification error have summed
  initial error at most $b_0+\varepsilon$. The finite annular operator
  in the sheared coordinates is bounded on each space of bounded
  uniformly continuous derivatives of order up to $m$. Iterating the
  propagator on a finite time simplex gives convergence at each order,
  so the square jump identity applies. The expected squared tests and
  their integrated jump energies cost at most $b_0+\varepsilon$ per
  run. Averaging over receiving velocities in $B_H$ uses the lower
  intensity $\lambda(2H)^{-d-\sigma}$ from $|V|\le H$ and costs
  $C H^\sigma(b_0+\varepsilon)+CH^{-\sigma}$ including the tail.
  The two averaged squares sum to at least $1/2$. Optimizing at
  $H^\sigma\asymp b_0^{-1/2}$ gives the square-root bound on observed
  overlap. The smooth approximation uses one finite pre-state and
  proposal measure summed over both runs. Common drivers control
  changes in the laws by the first differing acceptance. For binary
  reduction the independent cell choices are fresh until a repeated
  proposal time slice, whose probability vanishes at each fixed
  proposal rate. A deterministic field achieves at least the averaged
  signed test. In fact the new proof works for the larger annular
  class, so that the binary reduction can be bypassed.

This checks the direction of the test, the time coordinate and the
solution class used in the final contradiction.

## 2. The moving smoothing and the tilted law

With uniform angular probability, a common phase dilation $D$ changes
the lower polar coefficient to $\lambda |\mathbb S^{d-1}|D^\sigma$.
Equating this with $2d\Delta b^{-\Delta}$ is possible for each tuple.
The position equation persists, and the dilation maps both observations
by the same bijection. Dyadic cells need not be preserved.

The shear cancels the continuous motion and maps a jump to $L_u w$.
Undoing the shear at $u$, the Gramian is the tensor product of $I_d$
with
$$
 h^\rho\begin{pmatrix}h^3/3&-h^2/2\\-h^2/2&h\end{pmatrix}.
$$
Its determinant in $2d$ dimensions is $(h^{4+2\rho}/12)^d$.
The inverse quadratic form of $L_{u+t}$ is
$h^{-1-\rho}(4-12t/h+12(t/h)^2)I_d$. For the matrix at $12h$
the numerator is at most four for $0\le t\le h$. Integration gives
$G(h)\le 4\cdot12^{-1-\rho}G(12h)\le aG(12h)$. These computations
verify both parts of (1), also for the two angular atoms when $d=1$.

Along $u+h=T$ the two contributions to $\dot G$ are the removed left
endpoint and $-\rho G/h$. The Gaussian covariance is $2\theta G$, so
the coefficient on each matrix derivative in its heat equation is
$\theta$. The compensated shear equation uses the paired difference
of the weighted convolution since $k$ is even at the same sender.
The radial second derivative term has multiplier
$d\Delta b^{-\Delta}\int_0^{b h^{1/\sigma}} k r^{1-\sigma}dr
=d h^\rho A_h$. The endpoint term subtracts $\theta$ in each
direction because $d\int\omega\omega^\top d\omega=I$. This yields
(2) including the separate negative covariance term. For $h\ge\varepsilon$
and bounded clocks all differentiated Gaussians used here have uniform
$L^1$ and supremum bounds. The small paired increments cost $C|w|^2$
and the tail has finite mass. Integration of the jump formula and
these bounds give an absolutely continuous $L^q$ evolution, hence the
chain rule for $H$ and averaging in $\theta$. No derivative of $k$
or of a cutoff in the mark enters this calculation.

For the tilted law the conditional distribution of $y$ given $z$ is
$g_\Sigma(z-y)\mu(dy)/P(z)$. The two score identities are
$$
 \partial_e\log P=-\mathbb E(Z_1\mid z),\qquad
 \partial_e^2\log P=-1+\operatorname{Var}(Z_1\mid z).
$$
Completing the Gaussian shift gives
$M(t)=e^{t^2/2}H^{-1}\int P(z)^{q-1}P(z-te)dz\le e^{t^2/2}$.
This supplies uniform exponential moments of $|Z_1|$ of each fixed
order. In particular the conditional identities justify the weighted
integrations by parts, giving
$q\int P^q|\partial_e\log P|^2\le H$. Applying the same argument to
the tilted exponential gives
$|M'(t)-tM(t)|\le(q-1)e^{t^2}/\sqrt q$. Integrating after multiplying
by $e^{-t^2/2}$ proves convergence to the normal moment generating
function uniformly on compact $t$ intervals. Along any sequence of
laws, covariances and directions, tightness and the exponential
bounds identify all subsequential limits as standard normal.

The extension of $J_\gamma/\gamma^3$ at zero is $(3z-z^3)/24$.
Its square has uniformly integrable tails by the displayed Taylor
bound and the preceding exponential moments. A subsequence of any
varying $\gamma\in[0,2]$ converges, giving convergence of the
corresponding squared expectations. At a normal input the product of
the two weighted hyperbolic sines has expectation
$\sinh(tt'\gamma^2)$. Subtracting the linear component removes
exactly the first series term. At $\gamma=2$ the ratio from term
$m$ to the next is $16(2m+2)/((2m+3)(2m+4)^2)$, below $1/6$ from
$m=3$ on. The upper sum is
$$
 1/96+16/4320+(6/5)256/322560
 =2279/151200=1/64-167/302400 .
$$
This strict margin proves (4) uniformly for all sufficiently small
$q-1>0$.

## 3. Remainder and directional entropy

For $|w|\le b h^{1/\sigma}$ one has
$\gamma^2=2|w|^2 h^{-2/\sigma}/\theta\le12/5$.
Differentiating the proposed primitive $T_w$ gives precisely the
paired remainder. A positive translation of its Gaussian gives
$\exp(-t\gamma Z_1-t^2\gamma^2/2)$ and the negative translation
reverses the linear sign. The subtracted derivative contributes
$+\gamma Z_1/2$, giving the stated conditional expectation.
By conditional Jensen and (3)–(4),
$$
 \|T_w/P\|_{L^2(P^q)}\le R\gamma^3\sqrt H/8,\qquad
 \|D_w\log P\|_{L^2(P^q)}\le\gamma\sqrt{H/q}.
$$
The integrated derivative against $qP^{q-1}$ thus costs at most
$q(q-1)R\gamma^4 H/8$. Removing spatial cutoffs is justified by the
first bound and finite $H$. The radial integral of $\gamma^4/8$
is $d\Delta b^2/((4-\sigma)\theta^2h)$. For the remaining marks
the background contributes a nonpositive amount by translation and
Hölder. For the excess use $t=P(z\pm L_u w)/P(z)$ and the maximum
of $(t^{q-1}-1)/t$ at $t=(2-q)^{-1/(q-1)}$. Its value is
$(q-1)c_q$. Multiplication by $(P_w-P)P^{q-1}$ and integration costs
at most $(q-1)c_q(R-1)H$ before the factor $q$. The tail mass is
$2d\Delta/(\sigma b^2h)$. This verifies (5). Summing (3) in a
$\Sigma^{-1}$-orthonormal frame gives
$\int P^q|\nabla\log P|_G^2\le dH/(q\theta)$, hence exactly the
upper covariance cost in §3.

Fix $u,h,\omega$ and write $U=PB$. Under the common heat flow in
$\theta$ the negative derivative of the integrated entropy equals
the integrated Hessian form of $P^qf(U/P)$ on the spatial gradients
in the metric $G$. In coordinates $\ell=\nabla\log P$ and
$m=\nabla B$ the form divided by $P^q$ is
$$
 q(q-1)f|\ell|_G^2+2(q-1)f'\langle\ell,m\rangle_G+f''|m|_G^2.
$$
For $B<R$ its minimum over $\ell$ has coefficient
$f''-(q-1)(f')^2/(qf)\ge(2-q)/(qB)$ on $|m|_G^2$ since
$2f/B=2(e^t-1-t)\ge t^2$ at $t=\log(R/B)$. At $B=R$, both $f$
and $f'$ vanish and the original form suffices, covering $R=1$.
These formulas also prove convexity on the required convex cone.
The vector $\nabla U/P$ is a conditional Gaussian score weighted by
$A_h\le R$, and $\nabla B=\nabla U/P-B\ell$. Their weighted squares
are integrable by the same tilted moments. First variations involve
bounded multiples of $P^{q-1}$ on $1\le B\le R$, and Gaussian
derivatives are integrable uniformly on $[a,1]$. Cutoff removal and
integration in direction are therefore justified in (6).

The negative quadratic term in $D_\omega\log P$ plus the cross term
cost at most $|D_\omega B|^2/[4(1-\theta)B]$. The four cancels with
(1), and $h^\rho h^{-1-\rho}=h^{-1}$. The averaging weight cancels
$1-\theta$ before using the integral of (6), yielding
$d q^2(q-1)/((2-q)Zh)$. The point $\theta=1$ has zero weight.
Also $\int_a^1 (1-\theta)\theta^{-2}d\theta=2-\log 3$, and
$\rho=\Delta/\sigma$ gives the last summand of $C_q$ in (7).

For (8) first apply the extra Gaussian from $G(h)$ to $aG(12h)$
to the pair $(P,U)$ with $A_h$ held fixed. Jensen and translation
invariance contract the integrated convex form. The radial enlargement
then gives a new ratio at least $12^{-\rho}$ times the old one.
Only a decrease of the ratio can increase $f$, and on that interval
$|d f/d\log B|\le R/e$. The cost is bounded by
$(R/e)\rho\log(12) H_{u,h,a}$ by Gaussian contraction. The order
of the two comparisons allows arbitrary oscillations of the multiplier
in the radius.

## 4. Integrated estimate and choice of exponent

Let $m=d(2+\sigma)/\sigma$. Conditional on times and marks of the
independent proposals the free stable background remains unchanged.
On a free interval of length $l$ the Fourier exponent controls
$l(|\eta|^\sigma+|l\xi|^\sigma)$ by homogeneity and positivity on
the unit sphere. Fourier inversion gives $Cl^{-m}$. The longest
free interval before $u$ has length at least $u/(n+1)$ and subsequent
free motion contracts the supremum norm by volume preservation and
averaging. Each fixed proposal sends an accepted submeasure by
translation, so the bound at most doubles. The Poisson average of
$2^n(n+1)^m$ is finite at each fixed rate. Consequently $I$ is
finite for $m(q-1)<1$ and $\beta>0$ before absorption. No uniform
proposal cap is used.

In the endpoint integral the substitution $(T,\varepsilon)\mapsto
(T-\varepsilon,\varepsilon)$ gives $I$ with unit Jacobian. The
initial term is at most $C\int_0^{T_0}T^{\beta-m(q-1)}dT/\beta$
by the determinant and contraction against any starting probability.
Interior integrals at fixed $u,h$ gain $h^\beta/\beta$. The shifted
functional $F_u(12h)$ is defined even when $u+12h>T_0$, since it
uses the law and multiplier only at $u$. Its integral after the
change of variables has weight $12^{-\beta}$ and a longer positive
range. Discarding the added nonnegative part with its minus sign
gives the claimed upper bound. Also
$H_{u,h,a}\le\overline H_{u,h/12}$ by (1), costing $12^\beta$
on integration. All signed differences here are integrable by the
fixed-rate argument.

These steps give the stated $D_q$. With the tuple fixed,
$(q-1)/\beta=q\sigma$, $c_q\to e^{-1}$ and
$1-12^{-\beta}\to0$. Dividing by $dR\Delta$ gives exactly (9).
The last two terms there form a convex combination of $2/(eb^2)$
and one. Using $\sigma/(4-\sigma)\le1$, $M<1/Z$ and the elementary
logarithm bounds gives an upper bound
$25/6+9/5+50/27=2111/270<8$. Thus $dR\Delta\le1/8$ leaves strict
room to absorb, including the stated endpoint. The same calculation
works whenever the product in the final strict condition in §5 is
below one. There is no limit taken jointly in $q$ and $\sigma$.
One can impose (4), $m(q-1)<1$, $D_q<1$ and
$pd(1-1/q)<2$ simultaneously by taking $q>1$ close to one.

## 5. Recovering the spatial laws

Removing the shear gives diagonal scales $h^{3+\rho}$ and
$h^{1+\rho}$. Since $\sigma(3+\rho)=2p$ and
$\sigma(1+\rho)=2$, the covariance on the short interval in §6 is
dominated by that of $\phi_r$ for a fixed sufficiently small
$\delta$. Positivity bounds the off-diagonal form by the sum of
diagonal forms. For $u\in[0,2]$, $T_0=3$ includes this full interval.
Its weighted mass is a constant times $r^{\sigma\beta}$. This yields
the first part of (10). The commutator kernel uses the velocity
difference times the spatial derivative, hence scale
$r^{1-p}=r^{-\sigma}$. Gaussian derivatives through order two
at shifts of size at most $r$ are controlled by a wider Gaussian
with the indicated derivative powers. Integrating
$|w|^2r^{-2}$ for small marks gives $Cr^{-\sigma}$. For the tail
each translated convolution has norm at most $R\|m_r\|_q$
before integration in the mark. This proves the second part of (10)
distributionally, requiring no first moment of the starting law.

For either time weight the Fourier factor has size
$C/(1+h|\tau+v\cdot\xi|)$. Slicing on the support of $\psi$ gives
a squared integral $C/(h|\xi|)\le Cr$ for $a_0=r^p$, $h=r^\sigma$.
Interpolating the resulting $L^2$ estimate against the $L^1$ bound
costs a factor $r^{1-1/q}$. The average of the characteristic
identity assigns the source the weight $1-t/h$ and the factor $h$.
The time interval never crosses zero except at a null endpoint,
so extending the two inputs separately by zero creates no boundary
source. The resulting power is
$(q-1-\sigma\beta)/q=(q-1)^2/q^2>0$.

The modified multiplier in §6 is smooth on a fixed shell and cancels
the position Gaussian there. The remaining velocity test error
has size $Cr^2$ by centering and bounded second derivatives, hence
after spatial convolution costs $Cr^{2-pd(1-1/q)}$ in $L^q$ by
the unit mass at each time. Both powers sum over dyadic $a_0$.
Distributional reconstruction identifies the cutoff occupation
density with uniform $L^q$ bound for each fixed test. Arbitrary
fixed bands follow by the indicated kinetic scaling.

Counting jumps above $A$ costs $Ct A^{-\sigma}$ and the compensated
part through $A$ has second moment bounded by $Ct A^{2-\sigma}$.
Evenness kills each annular drift. This proves (11) also at a
stopping time by independent future drivers. Tight starts therefore
give pathwise supremum tightness on the fixed band for both
coordinates. The low spatial cutoff times a compact velocity test
has bounded transport and uniformly integrable paired generator
on every spatial translate. Its expectation is equicontinuous in
time and space. Compact convergence of low frequencies and uniform
high-frequency decay imply local $L^1$ precompactness for each
velocity cutoff. Spatial tightness passes this to global $L^1$,
and velocity tightness makes the omitted mass uniformly small for
increasing cutoffs. This applies to the full time-position laws.

## 6. Uniform charge of a prescribed set

For bounded pre-states the background density at post-velocity in
$B_{D/h}$ is bounded below by $c'h^{d+\sigma}$. The desired
post-velocity intensity has density $ch^\sigma/|B_{D/h}|$ there.
Choosing $c$ small permits predictable thinning, also for infinitely
many small background marks since the expected selected count is
finite. The first-selection density at $l$ equals $ch^\sigma$
times the probability of a bounded pre-state with no earlier
selection. This probability is at least $1/2-ch^\sigma\ge1/4$.
Compensation factors out the uniform post-velocity law. Future
drivers are independent at the selected time, and (11) gives
retention at least $1/2$ conditionally on that velocity and history
for $B$ fixed large. The single observation window of length $h$
gives the domination by the actual occupation with factor
$ch^{1+\sigma}$ after the stated normalization.

Conditional on the launch history and a velocity cube, the initial
velocity is mixed within that cube. Subtracting its center's flight
and scaling by $h,r,hr$ leaves a deterministic rule conditional on
the history and cube, since $hr^{-\sigma}=1$. The retained path
event can be discarded for an upper bound using a fixed nonnegative
velocity cutoff equal to one on the scaled velocity ball. Therefore
the unrestricted cutoff estimate from §6 applies even though
retention uses future increments. The spatial Jacobian costs
$(hr)^{-d(q-1)}$ in the $q$-power in $(t,x)$. At $1<t<2$ the
translated cube centers have spacing at least $hr$ and each retained
tube has radius $C hr$. Bounded overlap and
$\sum p_j^q\le(\max p_j)^{q-1}\le C(hr)^{d(q-1)}$ cancel this
cost. Integrating over histories with normalized launch density at
most one preserves the bound. At fixed $t$ the substitution
$u=l+ht$ has $du=dl$, so the final integration over $t$ costs no
power of $h$. Densities of the conditional kernels may be obtained
by taking limits of ratios on shrinking rational-scale balls,
ensuring joint measurability.

The ideal position is uniform on $X_l+B_{tD}$, with density at
least $1/|B_{2D}|$ throughout $B_{M+1}$. The launch probability
bound and conditional retention therefore give a positive lower
coefficient for continuous nonnegative tests, for instance
$1/(8|B_{2D}|)$ once the time margins are respected. The spatial
error is at most $2Bhr$ on retained paths. First approximate the
fixed indicator in $L^1$ and $L^{q/(q-1)}$, using the uniform
$L^q$ estimate on the normalized observations. Only then take
$h$ small enough for this one continuous test. The resulting
positive lower mass, though dependent on the set, is uniform in
the rules. Any positive-measure zero set of a limiting density
would contain such a bounded time-trimmed Borel subset, contradicting
$L^1$ convergence.

Finally both normalized starts are fixed, so a sequence with
overlap tending to zero admits a simultaneous pair of $L^1$ limits.
Each density is positive almost everywhere on the same observation
band. The integrated minimum is then positive and changes by at
most the sum of the two $L^1$ errors. This contradicts the failure
implication from [O] and establishes the asserted sufficient band.
