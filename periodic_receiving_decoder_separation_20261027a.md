# A refreshed periodic receiving decoder cannot separate the canonical populations

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: complete auxiliary theorem, author checked; independent review
requested. The theorem concerns one specified receiving decoder class.
It does not prove unrestricted projected occupation overlap.

Inputs read in full:

- `shell_response_20261026.md`,
  `83949794a42407a05b5837b323d3658507410629` (SR0/SR8), and its
  fresh and parent reviews;
- `dynamic_phase_majority_receiving_bound_20261027a.md`,
  `a4c3b5112251db5d3d15429057f1d3276bdb392a` (DPM), with the
  separate review `dynamic_phase_majority_independent_audit_20261027a.md`,
  `bb427828fa2cd466ca506d0d54b8c779360f2e40`;
- `canonical_same_clock_overlap_reduction_20261027a.md` (CSO),
  especially CSO4.3 and CSO5.1--5.2;
- `sharp_anchor_clipping_first_jump_overlap_20261027a.md` (SAC).

The new point beyond DPM is that a SINGLE bounded-variation periodic
template is enough. No majority threshold or number of code bits is
needed. Moreover, comparing BOTH canonical populations removes any
assumption that the template has a prescribed phase mean.

## PRD1. Exact Fourier input and a refreshed BV template

Let an actual stopped full-class kinetic process satisfy SR0, with
stopping time zeta<=T and bounded initial velocity. As in DPM, put

\[
 m_\xi(t)=\mathbb E[\mathbf1_{t<\zeta}e^{i\xi\cdot X_t}],
 \qquad S(t)=\mathbb P(t<\zeta).
\]

For structural eta>0,

\[
       \int_0^T|m_\xi(t)|\,dt\le C|\xi|^{-\eta},
                              \qquad \xi\ne0.               \tag{PRD1.1}
\]

The constant depends on the fixed horizon and initial-velocity bound
as well as d,sigma,lambda,Lambda. The sign of spatial transport does
not affect this assertion. In particular, CSO's actual residual laws
satisfy it, with their retained lower bound lambda/2.

Fix xi!=0. For every (t,u), let b(t,u,.) be a continuous 2pi-periodic
function taking values in [0,1], of total variation at most V. Assume
joint measurability. Its shape may depend arbitrarily on (t,u); no
derivative or modulus in those variables is assumed. Define

\[
 p(t,u)={1\over2\pi}\int_0^{2\pi}b(t,u,s)\,ds,
 \qquad g(t,x,u)=b(t,u,\xi\cdot x).                          \tag{PRD1.2}
\]

An arbitrary measurable phase theta(t,u) is included by replacing
b(t,u,s) with b(t,u,s+theta(t,u)). Thus the notation permits
unlimited phase refreshing, nonlinear receiving-velocity phases,
and arbitrary changes of template shape with a uniform variation bound.

Let H be any fixed receiving probability density, and let
0<=w(t)<=1 be any deterministic measurable time weight. Then

\[
 \left|\mathbb E\int_0^\zeta w(t)\int H(u)g(t,X_t,u)\,du\,dt
       -\int_0^T w(t)S(t)\bar p(t)\,dt\right|
       \le C V|\xi|^{-\eta},                              \tag{PRD1.3}
\]

where bar p(t)=integral H(u)p(t,u)du. In particular, the comparison
uses the true survival function S(t), not an unrelated time marginal.

### Proof

For fixed (t,u), the nonconstant Fourier coefficients obey

\[
       |\widehat b_n(t,u)|\le {V\over2\pi|n|},\qquad n\ne0.
                                                               \tag{PRD1.4}
\]

Use the Fejer sums in the periodic argument. They remain in [0,1],
converge pointwise to b for each (t,u,s), and have the same coefficient
bound. After fixing u, each coefficient is a bounded deterministic
measurable function of t. For each n!=0, (PRD1.1) gives

\[
 \left|\int_0^T w(t)\widehat b_n(t,u)m_{n\xi}(t)\,dt\right|
       \le {C V|\xi|^{-\eta}\over |n|^{1+\eta}}.             \tag{PRD1.5}
\]

The series is summable, uniformly in u and the Fejer truncation.
The constant mode is exactly p(t,u)S(t). Dominated convergence
against the original stopped occupation, followed by integration in
H, proves (PRD1.3). No spatial density and no pathwise conditioning
on the noise are used.

The same upper bound holds for a decoder g bounded above by the
indicator of a union of at most L circular intervals in the variable
xi dot x, with endpoints depending measurably on (t,u). To see this,
enlarge each interval by epsilon and use continuous trapezoidal
majorants. Their variation is at most 2L, their phase mean exceeds
the union's mean by at most C L epsilon, and they dominate the
indicator including its endpoints. Let epsilon decrease to zero.
For the indicator ITSELF, an analogous lower bound follows from
interior minorants; a decoder merely bounded above by that indicator
inherits only the upper estimate. Thus exact finite-interval templates,
including a moving sign/cosine bit, are covered without assuming that
the process avoids the moving endpoints.

## PRD2. One high population and the exact receiving error

For any measurable color 0<=F<=1, define its high receiving deficit
and its receiving approximation error by

\[
 D_+=\mathbb E\int_0^\zeta w(t)\int H(u)
                         [1-F(t,X_t,u)]\,du\,dt,
\]
\[
 A_+=\mathbb E\int_0^\zeta w(t)\int H(u)
                    |F(t,X_t,u)-g(t,X_t,u)|\,du\,dt.       \tag{PRD2.1}
\]

Put M=integral_0^T w(t)S(t)dt. If the phase means satisfy
p(t,u)<=p_0<1, then

\[
        A_+\ge(1-p_0)M-D_+-C V|\xi|^{-\eta}.              \tag{PRD2.2}
\]

Indeed A_+>=integral F-integral g, and PRD1 supplies the latter upper
bound. Hence a high population of fixed positive occupation mass and
small SAC receiving deficit cannot have small receiving error to a
balanced fine periodic bit, however rapidly that bit's phase changes.
The conclusion is about receiving error; accuracy at the current
source velocity alone does not satisfy its premise.

## PRD3. Two populations, with NO assumption on the phase mean

Consider two actual process laws, denoted + and -, with the same
observation clock t in [0,T], the same deterministic weight w, and the
same receiving density H. They need not use the same actual kernel
for this auxiliary Fourier estimate, although CSO does use one kernel.
Assume both have the uniform SR0 constants in PRD1. Let their survival
functions be S_+(t),S_-(t). Let the SAME color F and the SAME decoder g
be used under both laws, with the same xi and variation bound V.

Define D_+,A_+ by (PRD2.1) under the high law. Under the low law set

\[
 D_-=\mathbb E_-\int_0^{\zeta_-}w(t)\int H(u)
                               F(t,X_t,u)\,du\,dt,
\]
\[
 A_-=\mathbb E_-\int_0^{\zeta_-}w(t)\int H(u)
                   |F(t,X_t,u)-g(t,X_t,u)|\,du\,dt.        \tag{PRD3.1}
\]

Then the exact comparison is

\[
 \boxed{\quad
 A_++A_-\ge
       \int_0^T w(t)\min\{S_+(t),S_-(t)\}\,dt
       -D_+-D_--C V|\xi|^{-\eta}.
 \quad}                                                     \tag{PRD3.2}
\]

To prove it, A_+>=M_+-D_+-B_g^+ and
A_->=B_g^--D_-. Apply PRD1 separately to B_g^+ and B_g^-.
The main terms are

\[
 \int_0^T w(t)\{(1-\bar p(t))S_+(t)
                             +\bar p(t)S_-(t)\}\,dt.
\]

Their integrand is a convex combination of S_+ and S_-, hence is at
least their minimum. This proves PRD3.2. No phase mean is fixed or
estimated away from zero or one; arbitrary changes of that mean are
allowed. There is also no requirement that the two populations be
spatial translates or share their noise.

If squared receiving errors A_+^(2),A_-^(2) are preferred, Cauchy--Schwarz
under the sum of the two original receiving measures gives

\[
 A_+^{(2)}+A_-^{(2)}
       \ge{(A_++A_-)^2\over M_++M_-},                     \tag{PRD3.3}
\]

whenever the denominator is positive. The total mass is at most 2T.

## PRD4. Literal specialization to the sharp failure reduction

Use CSO's common classical F_alpha, residual dynamics, initial
receiving law, and stopped domain. In elapsed backward time set

\[
  T=1,\quad w(s)=e^{-q_Js},\quad
  H(a)=|A_1|^{-1}\mathbf1_{A_1}(a).
\]

The color in PRD is F_alpha(t_alpha-s,x,a). Its arbitrary deterministic
time dependence is permitted. CSO4.3 gives

\[
        S_+(s),S_-(s)\ge3/4,\qquad 0\le s<1,
\]

while SAC/CSO5 gives D_++D_-<=C alpha. Therefore every decoder of PRD1
with variation bound V obeys

\[
 A_++A_-\ge {3\over4}\int_0^1e^{-q_Js}\,ds
                          -C\alpha-C V|\xi|^{-\eta}.       \tag{PRD4.1}
\]

For a sequence with alpha->0 and V |xi|^(-eta)->0 this has a fixed
positive lower bound. Such a decoder cannot approximate the actual
sharp-failure color on BOTH original receiving occupations.

This includes a single increasingly fine sign/cosine bit, with
arbitrary measurable focal phase, receiving-velocity phase, time
refreshing, or changing duty cycle. It strengthens the specified
dynamic-code obstruction without requiring majority-code rarity.

The frozen passive-current constructions CFS/FSH remain valid. This
note does NOT show that their finite priors, or an arbitrary actual
solution, must have the periodic receiving representation above.
General spatially dependent templates, unbounded variation relative
to |xi|^eta, unrestricted correlated spatial codes, and an absent
receiving approximation bound are outside the conclusion. In
particular, this is neither general projected uniform integrability
nor a proof of positive unrestricted CSO common mass.
