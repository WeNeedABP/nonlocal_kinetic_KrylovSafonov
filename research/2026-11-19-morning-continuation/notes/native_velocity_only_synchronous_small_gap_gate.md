# VSG32: synchronous winner transport and a small spatial-gap gate

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Status: auxiliary actual coupled-law theorem and conditional native gate;
independent audit requested. The unrestricted target is not claimed.

Two separate velocity-only envelopes can be run with the SAME full
constant stable center noise while transporting their ORIGINAL spatial
coordinates by their retained original minimizing velocities. At fixed
velocity penalty, their zero-birth source is O(t) at every stable order.
Their spatial separation is then O(t), up to an error with mean
O(t^(3/2)). Full original receiving curvature, integrated over ordinary
times, supplies common-velocity receivers. Native sharp separation costs
t log(1/t), contradicting the O(t) budget when the initial spatial gap
is sufficiently small. No phase-contact spatial displacement is present.

## 1. Sources, scope, and provenance

This is a combination and a different receiving-time use of already
audited source mechanisms, not a new generic communication theorem.

- LRS32, `receiving_constant_lower_row_contact_source.md`, blob
  `83d0d9c242c1f88cb2d42d2ff8632b2f689086c8`, and its complete audit
  `a65c0c3c9d87df9fcb88f97407fb570c4ab1df9a`, supply the constant-row
  scalar source algebra and uncapped Bihari estimate. Both were read.
- VSL32, `native_velocity_only_sharp_source_actual_law.md`, blob
  `51d899f1ed0c3ef13e630b2a9db9590206259829`, and its complete audit
  `765e50ceb01bad31ad4e69a5ca6b1923cc9ba130`, supply the original-x
  winner transport, full-clock source construction, and honest exits.
- CSF32, blob `7deacba38263020664c093587e68cb0196f023f1`, and its
  audit `4e926a624486eb55e02ff297cb6157466f87df66`, justify the
  fixed-cutoff source-preserving path/control selection used below.
- ZBU32, `native_zero_birth_union_source_budget.md`, blob
  `13364903477669cc33c67f721b252a011b191c57`, and audit
  `8cdb95cbcb92dc3cb72bc585b2434829d8358900`, give the exact native
  separate nonnegative fields, zero limiting own-anchor births,
  structural source, and full receiving tails.
- SRS32 and SER32 already give source-paid receiving couplings and a
  same-position/narrow-cone sharp-native gate. LRS32 extends that gate
  to every stable order. Here we use ordinary-time receiving curvature
  along ORIGINAL-x winner paths instead of endpoint records followed by
  a full-phase contact metric. No stronger general normalization claim
  is inferred from that distinction.

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, and

    nu(dw)=|w|^(-d-sigma)dw,  q0=lambda/2,
    theta=1-sigma/2 in (0,1).

At a fixed classical stage let h_0,h_1 be globally nonnegative, C1 in
(t,x), C2 in v, with locally bounded continuous derivatives and full
receiving growth of order p<beta<min(1,sigma). On their original source
regions suppose

    (partial_t+v.grad_x)h_i+L_(k_i)h_i <= a_i(t)-R_i,
    lambda<=k_i(t,x,v,w)=k_i(t,x,v,-w)<=Lambda,
    R_i>=0.                                             (VSG1)

The original costs R_i are continuous and locally bounded on the
original source regions; R_i=0 suffices for the native application.
The deterministic rates a_i are nonnegative and locally bounded. They
may be replaced by continuous majorants without changing any conclusion
below. The original rows can differ; the native instance has one common
row. No regularity of that original row is used.

For a FIXED b>0 define separate envelopes and true contact sets

    U_i(t,x,c)=inf_v {h_i(t,x,v)+b|c-v|^2},
    M_i(t,x,c)={v:h_i(t,x,v)+b|c-v|^2=U_i(t,x,c)}.       (VSG2)

All contacts are attained and locally compact. Each contact satisfies
|v-c|<=sqrt(U_i/b). Position is exactly x throughout this note.

## 2. Full constant-row source on the winner transport

At a true contact v put

    B_w=delta_w^2 h_i(t,x,v),  a_w=delta_w^2 U_i(t,x,c),
    G_w=h_i(t,x,v+w)+b|c-v|^2-U_i(t,x,c+w)>=0,
    g_w=G_w+G_-w=B_w-a_w>=0.                          (VSG3)

LRS5 gives, for EVERY original k in [lambda,Lambda],

    q0 a_w-k B_w
       <=Lambda (B_w)_--(lambda/4)(|B_w|+|a_w|+g_w).
                                                               (VSG4)

The true fixed-center minimum and global nonnegativity give, on ALL marks,

    (B_w)_-<=2 min(b|w|^2,h_i(t,x,v))
             <=2 min(b|w|^2,U_i(t,x,c)).             (VSG5)

Write

    K_b=Lambda |S^(d-1)|[1/(2-sigma)+1/sigma] b^(sigma/2).

The exact radial integral in LRS7 and the paired factor one half imply

    D_v U_i+L_(q0)U_i+R_i(t,x,v)
       +(lambda/8)[A_(h_i)(t,x,v)+A_(U_i)(t,x,c)
                                      +int g_w nu(dw)]
          <=a_i(t)+K_b U_i^theta.                    (VSG6)

Here A_f=int|delta_w^2 f|nu(dw). The directional branch inequality
D_v U_i<= (partial_t+v.grad_x)h_i is VSL8: use the SAME original v
as the endpoint competitor while moving x by v dt. It is not the
false substitution of the averaged winner into an original source.

For a finite inner cutoff |w|>r the same statement holds with all
displayed jump costs restricted to that mark set and an additional

    e_r=Lambda b |S^(d-1)| r^(2-sigma)/(2-sigma)       (VSG7)

on the right. Indeed the omitted original inner generator is bounded
above using the LOWER quadratic support (VSG5). A local Hessian bound
would also suffice, but (VSG7) is independent of the classical stage.
All outer marks and all literal original receiving values remain.

## 3. An actual synchronous pair with both source ledgers

This construction is needed: independently choosing two weak laws and
then declaring their stable noises equal would not establish a coupling.

Use one joint physical state (Theta,X_0,C_0,X_1,C_1) and one smooth
full-clock cutoff chi. Its compact support is contained in a region
where EVERY contact of either separate envelope is original-source valid;
chi=1 on a smaller experiment K. At an active state retain a probability
measure on M_0 x M_1, with marginals mu_0,mu_1. The proposed full dynamics
are

    dTheta=chi ds,
    dX_i=chi int v mu_i(dv) ds,
    (C_0,C_1) jumps by (w,w), at rate chi q0 nu(dw).  (VSG8)

At chi=0 the entire state freezes. Actions there may range over the fixed
compact action set, so the multiplied action graph is closed.

At a finite inner cutoff, the CSF Euler construction applies to the
PRODUCT contact graph. At each Euler step choose two true contacts;
the branch estimate (VSG6) applies to each coordinate BEFORE any
relaxed-control limit. Retain BOTH every-subinterval source inequalities.
The fixed-cutoff signed running terms L_(q0)^(>r)U_i are continuous and
bounded on the contact compact. Thus the compact path/control funnel is
nonempty, shift-stable and splice-stable with both inequalities. The
same discounted selection as CSF gives a measurable no-jump pair flow.
Equivalently one may retain all such pair flows through the next step.

Interlace that flow with one finite-rate PRM of common marks w and the
chi thinning. At each accepted mark update BOTH centers by w. Compensation
cancels each signed generator in its own source inequality. Both
nonnegative source processes are supermartingales in the JOINT
state/control/mark filtration.

Now send r to zero at this fixed classical stage and fixed b. The common
center increment satisfies the same symmetric stable maximal and beta
moment estimates as LRS/VSL, uniformly in r. The localized spatial drifts
are bounded. Tightness follows jointly for the physical paths and
relaxed controls. The closed contact graph identifies the two true
contact marginals. For a smooth JOINT test the deleted diagonal jump
generator is O(r^(2-sigma)); hence the limit has exactly the full
(w,w) jump operator in (VSG8), with no additional covariance or drift.

The subcritical growth p<beta gives uniform integrability of each U_i
at bounded stopping times, including literal jump receivers outside K.
At a fixed positive receiving radius the source costs pass with bounded
past tests; then increase the nonnegative costs to the full mark integral.
The continuous locally bounded debit chi[a_i+K_b U_i^theta] passes as
well. This retains BOTH conditional source supermartingales. Their class-D
and optional-sampling argument is exactly the nonnegative-cost/UI
argument in LRS11 and VSL17, applied twice in the joint filtration.

Only AFTER this passage impose the actual common exit tau from K. Before
tau physical time is ordinary time, and both source estimates hold at
every bounded stop s<=t wedge tau. Continue the common center after tau
with independent fresh constant-row stable increments, and continue each
X_i by its own center velocity. The common center increment

    C_i(t)=c_i+L_t                                      (VSG9)

is then a full q0-isotropic stable process in the enlarged joint
filtration. This follows from its full constant Levy compensator and
zero continuous characteristic; the exponential martingales identify
its conditional characteristic functions and independent increments.
No uniqueness of the winner drift is required. Before tau the actual
joint law, not a counterfactual additive kinetic law, pays the source.

For i=0,1 and every t, define the complete stopped budget

    S_i(t)=E U_i(t wedge tau,X_i(t wedge tau),C_i(t wedge tau))
       +E int_0^(t wedge tau) int [R_i
          +(lambda/8)(A_(h_i)+A_(U_i)+int g_w nu)] mu_i(dv) ds.

With beta_i=U_i(0,x_i,c_i), the actual pair gives

    S_i(t)<=beta_i+int_0^t a_i(s)ds
                   +K_b int_0^t S_i(s)^theta ds,
    sup_(s<=t) S_i(s)
       <=2[beta_i+int_0^t a_i(s)ds]+(2K_b t)^(2/sigma)
       =:B_i(t).                                      (VSG10)

The inequality E[1_(s<tau)U_i^theta]<=S_i(s)^theta uses nonnegative
literal exit values. The supremum proof is LRS14--15; it does not
assume that S_i itself is monotone. All original curvature, all full
receiving gaps and the original R_i are retained simultaneously.

## 4. Original spatial identity and a quantitative good-time event

Set the winner error to zero after the common exit. Then pathwise

    X_i(t)=x_i+t c_i+int_0^t L_s ds+E_i(t),
    E_i(t)=int_0^(t wedge tau) int(v-C_i(s))mu_i(dv)ds,
    sup_(s<=t)|E_i(s)|<=b^(-1/2)int_0^(t wedge tau)sqrt(U_i)ds.
                                                               (VSG11)

In particular, with B(t)=B_0(t)+B_1(t),

    E sup_(s<=t)(|E_0(s)|+|E_1(s)|)
                         <=t sqrt(2B(t)/b).          (VSG12)

The common integrated stable noise cancels EXACTLY in X_1-X_0.
The positions in (VSG11) are the original spatial coordinates at which
the source and its receiving tails are evaluated.

Fix a horizon t_*, thresholds H,M,r>0, and write

    D=|x_1-x_0|+t_*|c_1-c_0|+r,
    R=max_i|c_i|+M+sqrt(H/b).

For each ordinary time t<=t_* let G_t be the event that

    t<tau,  sup_(s<=t_*)|L_s|<=M,
    sup_(s<=t_*)(|E_0(s)|+|E_1(s)|)<=r,
    U_0(t,X_0,C_0)<=H,  U_1(t,X_1,C_1)<=H.

Then on G_t, |X_1(t)-X_0(t)|<=D and every retained true contact
velocity in either mu_i has norm at most R. The union bound gives

    P(G_t)>=1-P(tau<=t_*)-C q0 t_* M^(-sigma)
                  -B(t_*)/H-t_*sqrt(2B(t_*)/b)/r.     (VSG13)

This is an ordinary-time event. No source cost at a specially selected
crossing time is asserted. Future-dependent restrictions in G_t are used
only to restrict already proved nonnegative integrated estimates; they
do not define or change the source law.

## 5. Full-curvature common-velocity receiving estimate

Fix a bounded probability density eta supported in |u|<=L. If h>=0
and |v|<=R, then its full original curvature gives

    int eta(u) h(t,x,u)du
          <=2h(t,x,v)+K_(R,L) A_h(t,x,v),
    K_(R,L)=||eta||_infinity (R+L)^(d+sigma).          (VSG14)

Proof: h(t,x,u)<=2h(t,x,v)+|delta_(u-v)^2 h(t,x,v)|,
because the other receiver h(t,x,2v-u) is nonnegative. On the support
of eta, |u-v|<=R+L; multiply by the lower stable density bound there
and integrate. This uses the entire original paired curvature, not a
pointwise gradient, a truncated-energy surrogate, or a receiver under
another law. The harmless case R+L=0 is avoided by L>0.

Average (VSG14) over the retained true contact measure mu_i. Since
h_i at every true contact is <=U_i, on G_t it gives

    int eta(u)h_i(t,X_i(t),u)du
          <=2U_i(t,X_i,C_i)
                    +K_(R,L) int A_(h_i)(t,X_i,v)mu_i(dv).
                                                               (VSG15)

For an ordinary interval I subset [0,t_*], of length ell, positivity
and (VSG10) therefore give

    int_I E[1_Gt int eta(u)(h_0(t,X_0,u)+h_1(t,X_1,u))du]dt
         <=[2ell+8K_(R,L)/lambda] B(t_*).             (VSG16)

Both receiving fields use the SAME time t and the SAME actual receiver
velocity u, while retaining their own original positions X_i(t).
Tonelli applies to the nonnegative integrands. No fixed-time curvature
trace or absolute continuity of the spatial occupation is needed.

## 6. General quantitative native-gap criterion

Suppose that on G_t, at all |u|<=L, the original fields satisfy the
same-time native lower bound

    h_0(t,X_0,u)+h_1(t,X_1,u)
        >=[1-D^(alpha/(1+sigma))-2delta_j]/alpha-2c0,
    0<D<1.                                           (VSG17)

For the ZBU fields this follows directly from their exact unit sharp
same-time modulus, their approximation error delta_j, and G_i>=-c0 alpha.
The nonnegative exterior correction E_j may be retained. On a live
growing source box the fixed u receivers lie in the approximation box.

Let m_I=int_I P(G_t)dt. Equations (VSG16)--(VSG17) give the concrete
necessary inequality

    m_I { [1-D^(alpha/(1+sigma))-2delta_j]/alpha-2c0 }
              <=[2ell+8K_(R,L)/lambda] B(t_*).         (VSG18)

This is useful with a nonzero birth or a large fixed source too. Their
actual values remain in B; a vanishing birth unaccompanied by its rate
relative to the available time does not meet this criterion. After the
prescribed classical limit and alpha->0, the left factor becomes
log(1/D)/(1+sigma)-2c0. No independent endpoint overlap or minorization
is required by (VSG18).

## 7. All-order exclusion for sufficiently small spatial anchor gaps

Use EXACTLY the ZBU native inputs and their classical approximations.
After translation and a common Galilean change take x_0=0,c_0=0.
The unit sharp anchor distance implies |c_1|<=1. The normalized own
births satisfy beta_i<=2delta_j/alpha, and a_i=A_j->C0 at fixed alpha.
Use b=H=M=L=1, with eta the uniform density on the unit velocity ball.
Choose a fixed T>0 and set

    t_*=2T,  I=[T,2T],  r=T,
    |x_1-x_0|<=T.                                    (VSG19)

For j sufficiently large, the common source is at most a structural
A_* and the births tend to zero. Since 2/sigma>1, (VSG10) gives

    limsup_j B(2T)<=C_* T,       0<T<=1/4.             (VSG20)

Here and below structural constants may depend on d,sigma,lambda,Lambda
and the already fixed native barrier constants, but not on alpha,T,j.
The center increments have the actual stable bound in (VSG13). The
winner error divided by r is at most C sqrt(T) by (VSG12). Therefore

    liminf_j P(G_t)>=1-C_1(T+sqrt(T)),   t in [T,2T],  (VSG21)

once the honest growing-domain exits have been removed. These exits
vanish at fixed alpha: the stable beta moment bounds the center
supremum; (VSG12) bounds the position error and hence its beta moment.
All contacts over a center box lie within C_alpha R_j^alpha/sqrt(b)
in velocity and keep x unchanged. Thus the VSL/ZBU all-contact source
geometry applies. The true exit probability is O_alpha(R_j^(-beta));
the full overshooting endpoint height is bounded by
C_alpha[R_j^(alpha-beta)+R_j^(2alpha-beta)+R_j^(-beta)] and vanishes.
The construction imposes this actual pair exit only AFTER its full
law exists, and never substitutes a killed or bounded exit value.

For small structural T, (VSG21) gives liminf_j m_I>=T/2. On G_t,

    |X_1(t)-X_0(t)|<=4T,   every true |v_i|<=3.        (VSG22)

Thus R=3 and K_(R,1)=||eta||_infinity 4^(d+sigma), fixed independently
of T. Equations (VSG18)--(VSG22), first j->infinity at fixed alpha,
then alpha->0, force

    (T/2) { log(1/(4T))/(1+sigma)-2c0 }
             <=[2T+8K_(3,1)/lambda] C_* T.           (VSG23)

Choose T=T_* >0 structurally small enough that (VSG21) gives the
stated half mass, 4T<1, and the strict reverse of (VSG23) holds. This
is possible because log(1/T) diverges while its right side divided
by T stays bounded. Consequently no sequence of exact unit-sharp
native configurations with alpha->0 can satisfy

    |x_1-x_0|<=T_*,   beta_i->0,

with the ZBU structural source hypotheses. Equivalently, the stated
native gate is excluded for every sufficiently small alpha and this
fixed structural spatial gap. The conclusion holds for EVERY
0<sigma<2 and every dimension d.

The order is: fix b=1 and the structural source bound; choose T_*;
take the classical index j->infinity at each fixed alpha; then take
alpha small. No moving metric, native-dependent time, or hidden
uniformity in the contact map is used.

## 8. Exact unresolved normalization obligation

This gate is conditional on exact unit-sharp same-time normalization,
globally nonnegative original fields with the stated zero limiting
births, and a source small enough relative to the available time and
spatial gap in (VSG18). A joint-Hölder normalization with coefficient
C>1 can introduce a birth (C-1)/alpha; that cost has NOT been removed.
An age-dependent or anisotropic sharp-pair selection must establish
its actual original fields, source rates, entrance deficits, and
available future strip before applying the general criterion.

The next concrete action is to check a quadratic-at-zero age penalty
in the FAN selection against (VSG10), (VSG13), and (VSG18), including
the order in which anisotropy, age width, native exponent, and the
positive working time are fixed. This note does not assert that an
arbitrary failure of the unrestricted target already supplies (VSG19).
