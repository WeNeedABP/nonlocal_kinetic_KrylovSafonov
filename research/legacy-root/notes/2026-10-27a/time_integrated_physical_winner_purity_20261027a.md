# Time-integrated purity of confined physical maximizing fibres

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: complete auxiliary candidate, author checked; independent review
requested. This strengthens the single-time contact interface. It does
not prove an overlap theorem or regularity of the moving spatial winners.

Inputs: WCR in `weighted_extrema_backward_range_20261027a.md`, and BSL
in `backward_sharp_anchor_logarithmic_range_20261027a.md`, with the
same-time STF/WCE profiles. The proof below works directly for their
continuous viscosity Pucci sandwiches; it does not assume a classical
envelope derivative or a quantitative TVA approximation rate.

## TIP1. Setting and the nonnegative fibre deficits

Retain WCR's notation and put U=u/M. Thus

\[
 g_+(t,x,v)=U(t,x,v)-\alpha\psi_+(t,x,v),\qquad
 g_-(t,x,v)=U(t,x,v)+\alpha\psi_-(t,x,v),
\]
\[
 h(t)=\max g_+(t,\cdot),\qquad
 \ell(t)=\min g_-(t,\cdot).
\]

Fix a backward interval J=[a,b]=[t_hat-T,t_hat], T>0. WCR gives
continuous h and ell, each within C_T alpha of its fixed value at
t_hat. BSL supplies one compact phase ball K_T containing EVERY
maximizer and minimizer at every time in J. The sets

\[
 E_+(t)=\{(x,v):g_+(t,x,v)=h(t)\},\qquad
 E_-(t)=\{(x,v):g_-(t,x,v)=\ell(t)\}                         \tag{TIP1.1}
\]

are nonempty compact subsets of K_T, and their graphs are closed.

Write nu(dj)=|j|^(-d-sigma) dj. For integers m>=2 let
A_m={j:1/m<=|j|<=m}. At an actual winner z=(x,v), define

\[
 I_{+,m}(t,z)=\int_{A_m}
       [h(t)-g_+(t,x,v+j)]\,\nu(dj),
\]
\[
 I_{-,m}(t,z)=\int_{A_m}
       [g_-(t,x,v+j)-\ell(t)]\,\nu(dj).                    \tag{TIP1.2}
\]

These deficits are nonnegative. They are continuous on the respective
compact winner graphs, since the receiving region is bounded for each
fixed m. Put

\[
 i_{\pm,m}(t)=\min_{z\in E_\pm(t)}I_{\pm,m}(t,z),\qquad
 i_\pm(t)=\lim_{m\to\infty}i_{\pm,m}(t).                  \tag{TIP1.3}
\]

Each minimum is attained, each i_{pm,m} is lower semicontinuous,
and the sequence increases. The lower semicontinuity follows by
taking minimizing points along a sequence of times, extracting a
subsequence in K_T, and using the closed winner graph and continuity
of the finite-annulus integral.

Importantly, the increasing limit still corresponds to ONE actual
physical fibre:

\[
 i_\pm(t)=\min_{z\in E_\pm(t)} I_\pm(t,z),\qquad
 I_\pm(t,z):=\int_{\mathbb R^d}\text{the deficit in (TIP1.2)}\,\nu(dj).
                                                                  \tag{TIP1.4}
\]

To see this, choose a minimizing point z_m for I_{pm,m} and take a
convergent subsequence. For every fixed k, continuity and m>=k give
I_{pm,k}(t,z_*)<=lim_m i_{pm,m}(t). Increase k to infinity. The reverse
inequality follows from i_{pm,m}<=I_{pm,m}(t,z) for every winner z.
This also proves attainment when the limit is finite; when it is
infinite every winner has infinite deficit. No varying-annulus choice
of unrelated physical fibres is being used.

## TIP2. Scalar viscosity inequalities retain the fibre dissipation

For every m,

\[
 h'+\lambda i_{+,m}\le C_T\alpha,
 \qquad
 \ell'-\lambda i_{-,m}\ge-C_T\alpha                       \tag{TIP2.1}
\]

in the scalar viscosity sense. Here lambda is the lower stable
ellipticity constant in the physical operator convention.

For the first inequality, let zeta touch h from above at t_0 and
choose any z_0 in E_+(t_0). The function
zeta(t)+alpha psi_+(t,x,v) touches U from above at (t_0,z_0), locally
in time and globally in phase. Its kinetic derivative is zeta', since
T psi_+=0. In the nonlocal viscosity test patch, take a velocity
radius r<1/m. Inside that patch use the smooth test; outside use the
actual values. For every admissible even kernel its generator splits
as

\[
 \alpha L_K\psi_+(t_0,z_0)
   +\int_{|j|>r}[g_+(t_0,x_0,v_0+j)-h(t_0)]K(t_0,z_0,j)\,dj.
                                                                  \tag{TIP2.2}
\]

This is the centered/compensated convention; the added g increment
has zero test gradient. Every term in the exterior integral is
nonpositive. WCE's uniform characteristic-penalty bound and
K>=lambda nu therefore bound (TIP2.2) from above by
C_T alpha-lambda I_{+,m}(t_0,z_0). Taking the supremum over kernels
and using the upper viscosity inequality proves the first part of
(TIP2.1), even with the deficit of this particular winner. Replacing
it by the minimum preserves the inequality. The lower test
zeta-alpha psi_- at a minimizing point gives the second part in
exactly the opposite sign. No actual coefficient or phase derivative
of U is required.

The scalar inequalities imply, for every subinterval [s,t] of J,

\[
 \lambda\int_s^t i_{+,m}(r)\,dr
       \le C_T\alpha(t-s)+h(s)-h(t),
\]
\[
 \lambda\int_s^t i_{-,m}(r)\,dr
       \le C_T\alpha(t-s)+\ell(t)-\ell(s).                 \tag{TIP2.3}
\]

One elementary justification avoids any hidden differentiability
assumption. Approximate the nonnegative lower semicontinuous
i_{pm,m} from below by increasing continuous functions. Subtract the
integral of the resulting continuous right-hand side from h (or ell)
and apply the one-dimensional viscosity comparison for a constant
derivative bound. Monotone convergence then gives (TIP2.3). First
work strictly below an ancient terminal cap and approach it by
continuity if needed.

Increase m, use monotone convergence, and apply WCR's O(alpha)
variation of the endpoint levels. The result is

\[
                    \int_J[i_+(t)+i_-(t)]\,dt\le C_T\alpha.
                                                                  \tag{TIP2.4}
\]

In measure form the sharper statements are

\[
 \lambda i_+(t)\,dt\le C_T\alpha\,dt-Dh,
 \qquad
 \lambda i_-(t)\,dt\le C_T\alpha\,dt+D\ell.                \tag{TIP2.5}
\]

Indeed h-C_T alpha t is nonincreasing and ell+C_T alpha t is
nondecreasing by WCR. Thus h and ell are BV, with total variation
O_T(alpha) on J. Their distributional derivatives need not be
absolutely continuous. Equations (TIP2.3)--(TIP2.5) retain this
possibility instead of silently identifying a viscosity envelope with
an absolutely continuous one.

For a classical U, the envelope levels are locally Lipschitz on J:
all winners lie in a fixed compact, on which the relevant time
derivatives are bounded for that individual U. At times where h and
ell are differentiable, the elementary envelope derivative identity
holds at every winner. Evaluating the classical equation then gives
(TIP2.1) with the actual deficit of EVERY winner. This stronger
classical statement is not needed for the viscosity conclusion.

## TIP3. A measurable physical choice, if one is wanted

The pointwise conclusions below need no selection, but a Borel
selection attaining (TIP1.4) can be made on the full-measure set where
i_++i_- is finite. Here is an explicit selection argument.

For each fixed closed dyadic cube C inside a large cube containing
K_T, let m_C(t) be the minimum of I_pm(t,z) over E_pm(t) intersect C,
with value +infinity for an empty intersection. The full integral is
lower semicontinuous on the closed winner graph, being the increasing
supremum of its finite-annulus integrals. Compactness therefore makes
m_C lower semicontinuous by the same subsequence argument as above.
In particular m_C is Borel.

On the set where i_pm(t)<infinity, start with the large cube. At each
stage select the first closed dyadic child cube C for which
m_C(t)=i_pm(t), in a fixed ordering. Some child contains an actual
minimizer, so this is always possible. The decisions are Borel and
the nested cubes have diameters tending to zero. Their limiting point
is a Borel function of t and is an actual minimizing winner. Outside
that set choose any Borel winner by the same construction with the
objective zero and the explicit nonempty-intersection condition.

This yields physical points z_pm(t)=(x_pm(t),v_pm(t)) in E_pm(t) with
I_pm(t,z_pm(t))=i_pm(t) almost everywhere. It implies no BV, continuity,
or differentiability of these phase or spatial selectors.

## TIP4. Compensated stable purity and common-time spatial separation

Use WCR's normalization

\[
 f={u-M\widehat\ell\over\Gamma},\qquad
 \Gamma=M(\widehat h-\widehat\ell)\in[1,1+C\alpha].
\]

BSL gives, at the selected bounded phase winners, for every t in J,

\[
 |f(t,z_-(t))|+|f(t,z_+(t))-1|\le C_T\alpha.               \tag{TIP4.1}
\]

Let
p_+(t)=(M/\Gamma)alpha D_v psi_+(t,z_+(t)) and
p_-(t)=-(M/\Gamma)alpha D_v psi_-(t,z_-(t)). These are supporting
slopes, not an assertion that f is differentiable. Both have magnitude
at most C_T alpha. For each sign,

\[
 \begin{split}
 \int_{\mathbb R^d}
  |f(t,x_\pm,v_\pm+j)-f(t,z_\pm)
           -p_\pm(t)\cdot j\,\mathbf1_{|j|\le1}|\,\nu(dj)
                       \le C_T\alpha+C_T i_\pm(t).
 \end{split}                                                   \tag{TIP4.2}
\]

At the high winner, the compensated increment is minus its
nonnegative g_+ deficit plus alpha times the compensated psi_+
increment, with the fixed factor M/Gamma. At the low winner the
signs reverse. The absolute compensated increment of each psi is
uniformly stable-integrable: its small-jump remainder is bounded by
C_T |j|^2, while its large-jump increment is bounded by C_T |j|^q,
where q<sigma. This proves (TIP4.2). Consequently its left sides,
summed and integrated in t, are O_T(alpha).

Choose C_T>=2 large enough to contain every winning velocity, and
one fixed common receiving law

\[
 A=\{a:4C_T<|a|<8C_T\},\qquad \rho=|A|^{-1}\mathbf1_A.
\]

The compensating term in (TIP4.2) vanishes on these receivers, and
the shifted stable weights are bounded below. Thus

\[
 \int_J\!\int\rho(a)\{
   |f(t,x_+(t),a)-1|+|f(t,x_-(t),a)|\}\,da\,dt
                                                 \le C_T\alpha.         \tag{TIP4.3}
\]

For every fixed 0<eta<1/2, there is a measurable set J_eta subset J
with |J_eta|>=(1-eta)|J| such that, at each t in J_eta, one can use
these actual physical fibres and has

\[
 \int\rho(a)[f(t,x_+(t),a)-f(t,x_-(t),a)]\,da
                                  \ge1-C_T\alpha/\eta.     \tag{TIP4.4}
\]

The same-time sharp seminorm of f is at most one. The common absolute
receiving velocity therefore gives

\[
       1-C_T\alpha/\eta\le|x_+(t)-x_-(t)|^{\alpha/(1+\sigma)}.
\]

For alpha<=eta/(2C_T), logarithms yield

\[
 c_{T,\eta}\le|x_+(t)-x_-(t)|\le2C_T,
 \qquad c_{T,\eta}=\min\{1,e^{-2C_T(1+\sigma)/\eta}\}>0.   \tag{TIP4.5}
\]

Thus on arbitrarily large fixed fractions of a whole backward time
interval, there are genuinely high and low physical receiving fibres,
uniformly confined and separated. The time integration applies to
deficits on these fibres; it is not merely a statement about spatial
supremum and infimum envelopes at independent velocities.

## TIP5. Remaining geometric obligation

Nothing above controls the motion of x_+(t) or x_-(t). In particular,
a Borel selector can jump between spatial maxima, can have unbounded
variation, and need not admit a tangent. Their separation on J_eta
does not provide a space-time neighborhood of either graph. It does
not permit a jump to be scheduled at a crossing time, or supply a
uniform density for a projected actual occupation law.

A further argument must turn these time-integrated physical-fibre
budgets into an actual crossing/receiving estimate while retaining
the physical time and all small jumps. A compensated coarea or
time/space thickness statement would be such an argument; neither
is inserted here.

## TIP6. Pure initial fibres with a fixed future approximation margin

There is also a direct improvement of the BSL/CSO approximation
interface. Apply TIP on a fixed strip containing
[t_hat-2,t_hat], and restrict its integrated estimate to

\[
                    I=[\widehat t-1,\widehat t-1/2].
\]

Since I has fixed positive length, some t_alpha in I has
i_+(t_alpha)+i_-(t_alpha)<=C alpha. Choose the attaining physical
winners there. Equations (TIP4.1)--(TIP4.4) give one common fixed
annular law rho and

\[
 \int\rho(a)f(t_\alpha,x_-(t_\alpha),a)\,da\le C\alpha,
\]
\[
 \int\rho(a)[1-f(t_\alpha,x_+(t_\alpha),a)]\,da\le C\alpha,
                                                                  \tag{TIP6.1}
\]

with bounded starting positions and a structural positive separation.
As in WCR/BSL, f is still allowed its explicitly controlled small
exterior excursions from [0,1] before clipping and normalization.

The complete one-unit backward process cylinder from t_alpha and a
future approximation margin of 1/8 now lie strictly below t_hat and
inside the same fixed larger backward strip. BSL's logarithmic range
and tail-source estimates therefore apply on all required equation
and receiving times. TVA/TRC can be applied to one clipped function
on that whole fixed time neighborhood.

After translating t_alpha to zero, this supplies the same type of
CSO initial pair and PSV average initial gap, with a future time
margin independent of alpha. It replaces the profile-dependent
continuity shift used in BSL4 whenever TIP is used as an additional
input. The spatial winners at t_alpha need not be a global WCE pair
contact: only their already-proved receiving deficits are needed for
the subsequent classical/process arguments.

This does not bound TVA's spatial/velocity smoothing scale or its
realizing proposal rate. In particular it does not supply PSV2's
self-consistent rate criterion. It removes only the possible
degeneration of the future time margin in this initial-fibre
selection step.
