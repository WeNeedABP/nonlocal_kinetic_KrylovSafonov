# A smooth finite-activity baseline realizes the simultaneous adjoint-work probe

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: **MBA**. Version 1.
Status: **CANDIDATE auxiliary theorem; independent audit requested.**
This does not prove the target Hölder estimate or a uniform overlap theorem.

## 1. Exact scope and dependencies

Work at a fixed classical index j in CPB, with sigma=2s in (0,2).
Use the convention T=partial_t+v dot grad_x and
L_q F=(1/2) int delta_w^2 F q(t,x,v,w) nu(dw), nu(dw)=|w|^(-d-sigma)dw.
The complete authoritative target remains docs/research/TARGET.md.

The inherited CPB inputs are a globally bounded classical W=W_j, C^1 in
(t,x), C^2 in v, compact in phase, with bounded fixed-j derivatives, and
an original growing exit box Omega_j. On a neighborhood of Omega_j,

    TW+L_(k*)W=g_j, |g_j|<=h_j, lambda<=k*<=Lambda,                 (MBA1)

with k* even in w. The initial tagged law is the original compact
product law, common to I=0,1. Its near-bit error, sharp range envelope,
full true-overshoot moments, and h_j/delta_j/R_j errors are precisely
CPB's assumptions, not consequences proved here. No derivative norm
of W is assumed uniform in j.

Fix 0<T0<T1<T2<H, with W available on [0,H+1]. All constants below may
depend on these fixed horizons and the structural tuple; no constant
in a native estimate depends on j or an individual derivative norm.
A construction cutoff may depend on the individual derivatives.

The exact inherited proof versions are:

- CPB, research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md,
  Git blob 9c264371414cff9e6206dfe9c9abb6c36147c00d.
- RRP v2, research/2026-11-10-transport/notes/pointwise_folded_comparison_uniform_row_perturbations.md,
  Git blob af4902ae2fb3a7182a5275638cf8fa503bb8298c;
  matching audit 2bc2ff726f8528f99720c5a74737627548100c76.
- PFA v2, research/2026-11-10-transport/notes/pointwise_filtered_reset_acceleration_and_receiver_collapse.md,
  Git blob 36da1038718b26d65ff5dad1977973196bf6fbf5, especially PFA12--13.
- PAV v2, research/2026-11-10-transport/notes/parked_adjoint_test_simultaneous_folded_work.md,
  Git blob 52b011282d61255913dd81785f63349c1400fd46;
  matching audit 1b03f7754b215e56be5cf3dafa57e8f72fc24354.

We replace the rough folded baseline by an explicitly constructed one.
We do not assert regularity of the backward value for the unchanged
rough q_W law.

## 2. Statement

Let e_W,e_U,e_theta>0 be arbitrary fixed-j tolerances. There are:

1. a baseline qhat, even in w, equal to q0=lambda/2 on |w|<rho,
   with q0<=qhat<=Lambda+lambda/2 everywhere, and smooth bounded
   phase/time derivatives for its finite-activity part;
2. a deterministic terminal time Theta in [T1,T2] and a smooth
   spatial theta:R^d->[0,1];
3. a globally bounded classical U:[0,Theta]xR^(2d)->[0,1] satisfying

       (T+L_qhat)U=0,   U(Theta,x,v)=theta(x),                       (MBA2)

   with bounded phase derivatives of every order, individually in j;
4. a common actual even row qnew=qhat+b, where |b|<=lambda/8,
   b=0 on |w|<delta<rho, and qnew>=3lambda/8;

such that, on each law's OWN original-box exit and with true receiving
values, the native W package is

    sup_t E|F_t-I| + E TV(B^F) + E[M^F]_H
      + E int_0^(H cap tau_j) (A_W+A_f+|TW|+|L_qnew W|)dt
       <= C_H [alpha+e_W]+o_j(1),                                 (MBA3)

where F=clip W stopped at the actual exit and f=clip W in phase.
The corresponding statement holds for qhat. The inherited o_j(1)
has CPB's meaning at fixed alpha; e_W is an added deterministic
small-mark error and can be chosen to tend to zero with j.

Put beta in (0,min(1,sigma)), with 4alpha<beta as in CPB, and
m=d+sigma, kappa=beta/(m+beta). The SAME baseline law has

    D_theta := E_qhat |theta(X_Theta)-I|
       <= C [alpha+e_W+o_j(1)]^kappa + e_theta.                     (MBA4)

The o_j(1) here can be replaced throughout by a nonnegative explicit
CPB error bound. Negative notation inside a power is not intended.

On the actual qnew law,

    E int_0^(Theta cap tau_j) A_U dt
       <= C [D_theta+e_U],                                        (MBA5)

    sup_(t<=Theta) E|U(t cap tau_j,Z_(t cap tau_j))-I|
       + E TV(B^U) + E[M^U]_Theta
       + E int_0^(Theta cap tau_j)(|TU|+|L_qnew U|)dt
       <= C [D_theta+e_U].                                        (MBA6)

There is no unknown residual in MBA2. U stays in [0,1] at every
velocity receiver and every true-exit state. The W future buffer
remains H+1; U can be used on [0,T0] with future buffer at least T1-T0.
No PDE extension of U past its own terminal time is claimed.

For a native limiting family, choose rho after W_j, then the phase
mollifier, then Theta and theta, then U, then delta after U's Hessian.
The constants in MBA3--6 remain structural even if those cutoffs and
individual derivative norms have no uniform limit.

## 3. The small-mark replacement has a pointwise paid error

Let H_W=min(W,1-W), s=+1 below and at W=1/2 and s=-1 above.
Write D=delta_w^2 H_W and R=s delta_w^2 W-D>=0.
The inherited folded selector q obeys

    lambda/2<=q<=Lambda+lambda/2,
    (q-k*)D-k*R <= -(lambda/2)|D|-lambda R
                         +(Lambda/2) epsilon_W(t) r(w),            (MBA7)

where r(w)=min(|w|^2,1) and epsilon_W(t)=alpha^2/(1+t)^2.

Choose 0<rho<1. On |w|>=rho, q is uniformly Lipschitz in phase/time
on the fixed strip. Indeed H_W is globally Lipschitz, its second
difference has a global phase Lipschitz constant at most four times
that of H_W, and epsilon_W(t)r(w) has a positive lower bound there.
The smooth sign in CPB is globally Lipschitz. Freeze q at the strip's
time endpoints and convolve only (t,x,v) with a nonnegative compact
smooth mollifier. Choose its scale so that the resulting qbar obeys

    |qbar-q|<=lambda/8 on |w|>=rho.                                 (MBA8)

All phase/time derivatives of qbar are bounded uniformly in those
marks. Convolution preserves evenness in w and the interval
[lambda/2,Lambda+lambda/2]. Define qhat=q0 for |w|<rho and qbar
otherwise. It is measurable in w; no mark smoothness is needed.

More generally let b be any even perturbation of size <=lambda/8.
On |w|>=rho, MBA8 and b together spend at most lambda/4 of the ONE
original folded margin, so RRP gives full native coercivity there.
On |w|<rho, use the exact identity

    (qhat+b-k*)D-k*R
       = (qhat+b-k*)s delta_w^2 W -(qhat+b)R.                       (MBA9)

The last term remains nonpositive, since qhat+b>=3lambda/8.
The first is bounded above by C_(lambda,Lambda)|delta_w^2 W|.
Because W is an actual fixed-j C^2 velocity function,

    int_(|w|<rho)|delta_w^2 W| nu(dw)
       <= C_(d,sigma) ||D_v^2 W||_infinity rho^(2-sigma).           (MBA10)

Here and below the fixed-j Hessian norm is over the entire strip and
phase; it is finite. Choose rho so that the right side, multiplied
by all structural comparison/coercivity constants and H, is <=e_W.

Pairing the finite annulus algebra first, and adding the paid raw
small-mark curvature to both sides, gives on the original interior

    (T+L_(qhat+b))H_W
       <= h_j+C epsilon_W(t)+e_W/H-c A_W,                         (MBA11)

with c>0 structural. More explicitly, before assigning the tolerance
the additional forcing is C||D_v^2 W|| rho^(2-sigma). This is a
pointwise error valid on every newly constructed law. No original
occupation measure is used to pay a coefficient commutator.

At the fold cusp MBA9 is an inequality of the finite-annulus
concave/Tanaka formula; the nonnegative concavity remainder is never
discarded with a positive sign. Raw W has bounded fixed-j generator,
and the concave jump formula plus monotone convergence justifies
the full-mark increasing loss as in CPB. One must not separately
bound |delta_w^2 H_W| by O(|w|^2) at the cusp.

The uniform structural upper row bound gives CPB's maximal
beta-moments, pointwise sharp-envelope overshoot estimate and actual
exit probability on qhat and qnew. Apply the same stopped folded
identity to obtain E K<=C(alpha+e_W)+o_j(1), where K dominates
A_W dt. The original equation MBA1 bounds |TW| by h_j+C A_W
on that same occupation, while evenness bounds |L_qnew W| by C A_W.
The CPB clock-square and two clipping-compensator identities then give
MBA3, with true exit jumps and full receiving tails retained.
This use of CPB's clipping argument requires its original
assumptions listed in Section 1. It is not a claim about arbitrary
near-bit classical fields lacking the sharp envelope.

## 4. A direct bounded classical construction for the baseline

Write

    L_qhat=L_q0+B_t,
    B_t F(z)=int_(|w|>=rho)
                 [F(x,v+w)-F(z)] [qbar(t,z,w)-q0] nu(dw).           (MBA12)

The integrand coefficient is nonnegative, uniformly bounded, has
finite total mark mass, and has bounded phase/time derivatives of
every order. Thus for each integer k>=0

    ||B_t F||_(C_b^k) <= M_k ||F||_(C_b^k)                         (MBA13)

with finite M_k depending on the individual construction. This
follows from the finite mark integral and the ordinary product rule.

There is an explicit common, nonexplosive baseline process: use
additive q0-stable velocity noise and kinetic free flight; interlace
a dominating finite Poisson proposal clock for the nonnegative
coefficient in MBA12 and accept by its state-dependent proportion.
The initial tag never enters this acceptance rule. Bounded proposal
rate gives finitely many proposals on each finite interval, and
every mark is finite almost surely. No first moment of the full
stable velocity or of a large proposal is required.

Let L_t be the additive isotropic symmetric stable noise, and
J_t=int_0^t L_r dr. The constant kinetic semigroup is

    S_t F(x,v)=E F(x+t v+J_t,v+L_t).                                (MBA14)

For spatial/velocity multiindices,

    partial_x^a partial_v^b S_t F
       = E [partial_x^a(partial_v+t partial_x)^b F]
                                      (x+t v+J_t,v+L_t).          (MBA15)

Consequently ||S_t||_(C_b^k -> C_b^k)<=C_k(1+t)^k.
S_t need not be strongly continuous on all C_b^k in the global
supremum norm. We do not make that assertion.

For smooth bounded terminal theta(x), define

    U_0(t)=S_(Theta-t) theta,
    U_(n+1)(t)=int_t^Theta S_(r-t) B_r U_n(r) dr,
    U(t)=sum_(n>=0) U_n(t).                                       (MBA16)

On [0,Theta] the C_b^k norm of term n is at most

    C_(k,H)^(n+1) M_k^n (Theta-t)^n/n! ||theta||_(C_b^k).           (MBA17)

The series and every fixed number of phase derivatives therefore
converge uniformly. Each term and its derivatives are jointly
continuous locally in (t,z), by stochastic continuity of the stable
noise, its finite-time tail tightness, and dominated convergence.
Changing t requires only compact-in-phase continuity, never a
global C0-semigroup theorem. Thus U has bounded phase derivatives
of all orders and local joint continuity of those derivatives.

### 4.1 Local generator differentiation without a first velocity moment

For completeness, this step handles the unbounded kinetic drift.
Suppose F_h have uniformly bounded C_b^3 norms and converge with
their derivatives locally to F. Then, locally uniformly in z,

    [S_h F_h(z)-F_h(z)]/h
       -> v dot grad_x F(z)+L_q0 F(z).                             (MBA18)

Indeed choose p satisfying

    sigma/(1+sigma)<p<min(1,sigma).

The isotropic stable variable J_h has scale h^(1+1/sigma), because
its characteristic exponent is that of
int_0^h (h-r)dL_r and int_0^h(h-r)^sigma dr=h^(sigma+1)/(sigma+1).
Its p-moment is finite. Hence

    E|J_h|^p = C_p h^(p(1+1/sigma)) = o(h).                       (MBA19)

Boundedness and the spatial Lipschitz bound give a uniform
|F_h(x+h v+J_h,v+L_h)-F_h(x+h v,v+L_h)|<=C|J_h|^p.
The random integrated-flight contribution is therefore o(h).

The deterministic x-shift h v contributes
v dot grad_x F(z) after division by h, locally in v, using
L_h->0 in probability and bounded spatial derivatives.
For the pure stable velocity part, its bounded C_b^2 generator
formula gives

    [P_h F_h-F_h]/h = (1/h) int_0^h P_r L_q0 F_h dr.

The L_q0 F_h are uniformly bounded and uniformly Lipschitz
by the C_b^3 bounds. They converge locally to L_q0 F by the
integrable centered-increment majorant and the finite full tail.
This proves MBA18. No expectation of |L_h| or J_h is invoked.

The mild identity following from MBA16 and the semigroup property is

    U(t)=S_h U(t+h)+int_0^h S_r B_(t+r)U(t+r) dr.                   (MBA20)

Apply MBA18 to F_h=U(t+h); MBA17 supplies the uniform derivative
bounds and local continuity. The integral term divided by h tends
to B_t U(t,z), using finite mark mass, local continuity and bounded
tails. This proves the right time derivative

    partial_t U=-v dot grad_x U-L_q0 U-B_t U.

The right side is locally continuous. The same identity across
neighboring times, or the elementary continuous-right-derivative
criterion applied on compact subintervals, gives a full C^1
time derivative in the interior. Thus MBA2 holds pointwise.
At the terminal time the backward derivative is interpreted
one-sided; theta is smooth.

### 4.2 The range and true-exit values

To identify the constructed function with the baseline Markov value,
apply the local jump formula to U(t,Z_t) for the explicit baseline
process, stopped before phase exits. Its drift is zero by MBA2.
The process is nonexplosive, its paths are bounded on each fixed
finite time interval, and U is globally bounded by MBA17 with k=0.
A bounded local martingale is a true martingale, so the localization
can be removed and

    U(t,z)=E_(qhat;t,z) theta(X_Theta).                             (MBA21)

It follows that 0<=U<=1 globally. This reasoning uses no global
integrability of v dot grad_x U. Localization cancels the complete
drift before passing to the bounded martingale limit.

In particular the postjump velocity in MBA21 is never replaced by
a boundary projection. Every true-exit state used later has U in
[0,1]. No exterior adjoint boundary value or killed heat-kernel
regularity theorem is required.

## 5. Actual spatial initialization and deterministic terminal time

Here is a direct derivation of MBA4, included to prevent an implicit
transfer of linear fidelity from a different Doob law.

Let r(y)=c_m(1+|y|^2)^(-m/2), m=d+sigma, normalized to mass one.
Take g0(v)=c0(1+|v|^2)^(-m/2), with c0 sufficiently small and
structural. The elementary inequality
|y-v|<=C <v><y> implies

    g0(v)[r(y)+r(2v-y)]dy <= qhat(t,x,v,y-v)|y-v|^(-d-sigma)dy.     (MBA22)

The same choice works under every qnew in this note. It is an
even-in-increment subkernel; its first summand is a product receiver.

For the actual baseline field f=clip W and immutable bit I, binary
affinity and even pairing imply, after integration over [0,H] before
the true exit,

    E_qhat int g0(V_t)
       int r(y)|f(t,X_t,y)-I|dy dt
       <= C [alpha+e_W]+o_j(1).                                  (MBA23)

To check this directly, add the receiver y=V_t+w and its reflection.
Their error sum equals
2|f(t,X_t,V_t)-I|+(1-2I)delta_w^2 f.
Its upper bound is 2|f_v-I|+|delta_w^2 f|. Integrate the even
subkernel and use MBA3's phase fidelity and A_f. The true postexit
extension costs at most its exit probability because f is bounded.

Define theta_0(t,x)=int r(y)f(t,x,y)dy. For a bit I,
|theta_0(t,x)-I|=int r(y)|f(t,x,y)-I|dy exactly.
For any L>=1, MBA23 and the structural maximal beta-moment give

    E_qhat int_0^H |theta_0(t,X_t)-I|dt
       <= C [L^m D+L^(-beta)],                                   (MBA24)

where D is a NONNEGATIVE bound for alpha+e_W plus the inherited
classical/exit errors. Optimizing at L=D^(-1/(m+beta)), for D<=1,
gives C D^kappa. This is the original unweighted sublinear rate;
no O(alpha) claim is made.

Restrict the integral to [T1,T2]. A deterministic
Theta in that interval has error at most C D^kappa/(T2-T1).
This time may depend on the baseline construction and j.
At fixed j, theta_0(Theta,x) is globally Lipschitz in x since
clip is Lipschitz and W has bounded spatial gradient.
Convolve in x with a nonnegative smooth mollifier at a sufficiently
small scale. The resulting theta is C_b^infinity, takes values in
[0,1], and differs uniformly from theta_0(Theta,.) by at most e_theta.
This proves MBA4 and supplies the terminal datum in Section 4.

By the common Markov law and conditional Jensen,

    E|U(0,Z_0)-I| <= E_qhat|theta(X_Theta)-I|=D_theta,
    E min(U(0,Z_0),1-U(0,Z_0)) <=D_theta.                          (MBA25)

The initial distribution is unchanged in the next step. MBA25 is
an initialization identity, not an occupation comparison.

## 6. A second cutoff constructs the actual U-paying law

Fix eta=lambda/8 and psi(a)=a/sqrt(1+a^2).
Let H_U=min(U,1-U), D_U=delta_w^2 H_U, and r(w)=min(|w|^2,1).
For a scalar epsilon_U>0 and 0<delta<rho, put

    b(t,z,w)=-eta 1_(|w|>=delta)
                 psi(D_U/(epsilon_U r(w))).                       (MBA26)

It is even in w, continuous in phase at every nonzero mark except
the harmless fixed mark cutoff, and |b|<=lambda/8.
The new row lies in [3lambda/8,Lambda+5lambda/8].
For |w|<delta it is the constant q0. For larger marks, its
coefficient is bounded and its mark mass finite. Consequently
a common actual process is constructed by small-jump additive
q0-stable noise restricted to |w|<delta, together with a dominating
finite proposal clock for ALL |w|>=delta and state-dependent
acceptance of qnew. This is a direct construction, even if b is not
smooth. It is independent of I and is nonexplosive at each fixed
delta. Extend qnew by qhat after Theta if a continuation to H+1
is needed; this finite time switch preserves the same W inequality.

The W pointwise calculation of Section 3 is uniform over this b:
on marks >=rho its total deviation from the ORIGINAL q is <=lambda/4;
on smaller marks MBA9--10 still apply. Thus MBA3 holds on this
law itself, including its own true exit.

For U, write p for a supporting slope of min(u,1-u) and
R_U=p delta_w^2 U-D_U>=0.
Away from the cusp |delta_w^2 U|<=|D_U|+R_U; at U=1/2
take p=0, when R_U is the sum of the absolute two receiving
displacements and the same inequality holds.
Since U solves MBA2,

    (T+L_qnew)H_U
       <= -(1/2)int qhat R_U nu
                  +(1/2)int_(|w|>=delta) b D_U nu.                 (MBA27)

The sign function satisfies a psi(a)>=|a|-1. Hence

    b D_U <= -eta|D_U|+eta epsilon_U r(w).

Using qhat>=lambda/2 and |delta_w^2 U|<=|D_U|+R_U gives

    (T+L_qnew)H_U
       <= -c A_U+C epsilon_U
                 +C ||D_v^2 U||_infinity delta^(2-sigma).         (MBA28)

The small-mark error here is the RAW centered curvature of the
classical U. The folded cusp was not assigned a quadratic bound.
Its concavity loss remains nonnegative in the localized formula.

Choose epsilon_U and then delta after U so that the two integrated
errors in MBA28 over [0,H] sum to at most e_U. Stopped Dynkin and
MBA25 apply on the NEW law. Since H_U>=0 at the actual terminal
and true-exit values, they prove MBA5.

Finally, by MBA2,

    (T+L_qnew)U=L_b U,
    |L_b U|<=eta A_U/2,
    |TU|<=C A_U,  |L_qnew U|<=C A_U.                              (MBA29)

Thus its stopped drift variation is paid by MBA5. Binary affinity
gives its near-bit bound from MBA25 and that drift variation.
For its bounded martingale bracket, apply the square identity and
0<=U<=1:

    E[M^U]_t
       <= E[U(0)(1-U(0))]+3 E TV(B^U)
       <= D_theta+3 E TV(B^U).

This proves MBA6. All jump brackets include the true exit jump.
There is no hidden baseline-to-new-law residual transfer.

## 7. What has advanced and what is still missing

MBA executes the checkpoint's previously unverified modified-baseline
construction: a constant small-jump core, phase-smoothed finite
activity remainder, legitimate bounded classical backward value,
actual original-law spatial initialization, and a later finite
U-based control coexist with the full native W package.
The construction is entirely at classical prelimits. Taking j
to infinity does not create a classical limit U.

It supplies simultaneous paid transport and full centered curvature
for W and U on one new actual law. Its U budget is the legitimate
sublinear error D_theta, not the natural-Doob-law linear error.
It does not identify qhat or qnew with a common homogeneous row,
give a uniform derivative bound for U, give a uniform heat-kernel
lower bound, prove spatial uniform integrability, or estimate
GAC8/LFB22. Positive density at each fixed smoothing/cutoff scale
would not give a uniform native-limit overlap.

Next executable question: exploit U's exact backward equation and
spatial terminal datum together with MBA5--6 to obtain a same-law
two-time receiving estimate. Any such estimate must be uniform in
the individually tiny rho and delta and in the phase mollifier;
a minorization constant deteriorating with those parameters does
not close the target.

