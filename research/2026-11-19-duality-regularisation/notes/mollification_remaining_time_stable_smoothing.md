# Remaining-time kinetic stable smoothing of a focusing source envelope

Date: 2026-11-19. Author: /root/kinetic_mollification.
Status: new auxiliary analytic and actual-law construction candidate;
independent audit requested. The conclusion is a genuinely focusing
source law with finite actual square-Dini action, and hence phase-TIME
entropy in the precise EAD scope. It is not a terminal-density theorem,
a common-colour communication estimate, or a proof of the target.

The important derivative is retained: the shrinking smoothing kernel
solves a backward-in-physical-time kinetic stable equation. Its generator
is canceled by adding a small deterministic stable row to the selected
actual law. No derivative of a variable mollifier is discarded.

## 1. Frozen inputs, original receivers, and the new construction

The analytic metric is the complete inverse kinetic Gramian from
challenge_inverse_gramian_concave_metric.md, frozen blob
b4de799641688913e86d9eed0c8eb0ff447a529f, independently audited in
../audits/mollification_audit_inverse_gramian_metric.md,
e395e3d832681cd6d38b039db6c435f0b3586766. Its zero terminal inverse
velocity precision is used here, so BOTH original contact coordinates
focus onto the actual phase.

The uniform extremal Jensen method is SCM32,
../../2026-11-19-morning-continuation/notes/alternative_semiconcave_uniform_mollification_source.md,
b4c68977385d1d6a635f03053c869feba41cf9d7. The fixed-mollifier entropy
consequence SDE32, 1a0d1f018dca1e6deb955d016ff10a3530c8b92e, and
EAD, c768eb6483a15983af4500de266b21f73296f129 with matching audit
98eacc08d2872bed4f008be97ed77cd23c348f98, were read completely.
Their fixed-scale entropy claim is not relabeled as a terminal result.

Set sigma in (0,2), 0<T<=1, c=T-t, J_c w=(cw,w), and

    gamma=sigma/(2-sigma), L(c)=log(eT/c),
    p>(2-sigma)/sigma, Q0>=1,
    rho(c)=Q0^(-1)c^(2/sigma-1)L(c)^(-p),
    Sigma(c)=int_0^c rho(s)J_s J_s^T ds,
    H(t)=Sigma(c)^(-1),
    J_c^T H J_c=K(c) I_d.                               (S1)

In particular K is comparable to Q0 c^(-2/sigma)L(c)^p, with constants
depending only on sigma,p. The whole metric charge is
rho(c)K(c)P_J, where P_J=|J_c^T grad U|^2/(4K).

Let g be a nonnegative original receiving field, or a finite union of
such fields retaining its selected index. Define

    U(t,Y,V)=inf_(A,v)[g(t,A-cv,v)+xi^T H(t)xi],
    xi=(Y-A,V-v).                                      (S2)

At the fixed original classical stage, assume the standard full-tail
contact comparison on every active contact gives

    partial_t U+P^- U+R
       <= S+rho(c)K(c)P_J+B(t,z), R>=0,                (S3)

where P^- uses the fixed widened interval [ell,u_*], ell>0,
S>=1 is deterministic, and B is an explicitly declared nonnegative
source error. For the original interval [lambda,Lambda], one may take
ell=lambda/2 and u_*=Lambda+lambda/2, with the original curvature and
receiving-gap residues supplied by the existing full contact comparison.
All those residues keep their original receiving values, including the
outer marks. A law is not assumed to charge an a.e. exceptional set.
The fixed-stage semiconcavity/BV source interpretation is SCM's one.

Here (S3) is only needed where the transformed field below is not flat.
On bounded preterminal sets all such contacts must be compact and
source-valid. The native implementation of this premise, including
all source errors caused by the noncompact smoothing kernel, is given
in Section 7. The fields may have sub-sigma growth; no bounded input
cap is required.

Choose fixed parameters

    0<beta<min(1/2,sigma/2),  0<M<=1,  ST<M/2,
    F(t,z)=phi(U(t,z)+Sc),
    phi(u)=min(u^beta,M^beta).                         (S4)

The cap is applied AFTER the power. It does not change any original
receiving field g. Write u=U+Sc. The derivative phi'(u) is beta u^(beta-1)
for u<M and zero for u>M; any concave supergradient may be chosen at
u=M, a negligible differentiation issue in the source argument.

## 2. A cap-independent global modulus and the transformed source

The envelope's quadratic comparison gives, globally in phase,

    |sqrt(U(z+a))-sqrt(U(z))|<=|a|_H.

The map x -> sqrt(x^2+Sc) is 1-Lipschitz on x>=0. Since 2beta<1,
taking its 2beta power and then the scalar cap gives the GLOBAL bound

    |F(t,z+a)-F(t,z)|<=|a|_H^(2beta).                 (S5)

This constant contains neither an original cap nor a classical-field
Hessian. Concavity also gives the one-sided jump curvature

    delta_(J_c w)^2 F<=2 K_F(c)|w|^2,
    K_F(c)=beta(Sc)^(beta-1)K(c).                    (S6)

At a plateau sender the left side is nonpositive. Below the plateau,
apply the concave tangent to the two original receiver values and use
the quadratic support for U. These arguments also establish the global
matrix semiconcavity with coefficient beta(Sc)^(beta-1)H.

Define the nonnegative concavity remainder using the full U receivers,

    G_phi(t,z)=int [phi(u)+phi'(u)(U(z+J_cw)-U(z))
                              -phi(U(z+J_cw)+Sc)]nu(dw). (S7)

At a nonflat sender, the gradient-ball proof in the audited metric note
uses only LOWER receiver values, so the cap does not weaken its lower
bound. Receivers above the cap only increase the concavity remainder.
At a plateau sender, phi'=0 and the source is nonpositive directly.
Thus the inverse-Gramian payment and the decreasing offset Sc yield,
in the same local L1/distributional sense as SCM,

    partial_t F+P^- F+phi'(u)R+(ell/2)G_phi
        <= a_0(t)F+beta(Sc)^(beta-1)B(t,z),           (S8)
    a_0(t)=C M^gamma Q0^(-gamma)c^(-1)L(c)^(-p gamma).

The cap is why the reaction coefficient uses the FIXED M, even if U
and its original receiving fields are large. In particular

    A_0(T):=int_0^T a_0(t)dt
               <=C(M/Q0)^gamma/(p gamma-1).         (S9)

On the plateau, retaining ell G_phi/2 is legitimate: every increment
of F from its global maximum is nonpositive, and its negative generator
pays this remainder. The term phi'R is zero there. At the cap boundary,
semiconcavity and the Lipschitz chain rule give the distributional upper
inequality; no positive measure is introduced by a downward derivative
jump. One may also approximate phi by smooth concave caps with the same
one-sided bounds and then pass nonnegative costs by Fatou.

## 3. The shrinking stable kernel and its exact derivative

Choose r>0 so that

    delta_*:=r beta(2-sigma)-(1-beta)sigma/2>0,        (S10)

and fix 0<epsilon<=1. For 0<c<=T set

    a(c)=epsilon^sigma Q0^(-sigma/2)
                    c^(r sigma)L(c)^(-p sigma/2).    (S11)

This is increasing in c, bounded by one, and tends to zero at c=0.
Let P_c be convolution with the law of the independent additive stable
integral

    A_c=int_0^c J_s dL_s^(a),
    E exp(i<zeta,A_c>)
       =exp[-C_sigma int_0^c a(s)|J_s^T zeta|^sigma ds]. (S12)

The normalization C_sigma is the one corresponding to
nu(dw)=|w|^(-d-sigma)dw. In particular, as a convolution operator,

    partial_c P_c=a(c)L_(J_c)P_c,
    partial_t[P_(T-t)F(t)]
         =P_c(partial_t F)-a(c)L_(J_c)[P_c F].        (S13)

This exact identity follows first for smooth compact tests from the
characteristic exponent and then distributionally. The generator
L_(J_c) has coefficient ONE and the full original w measure.

The stable copy has the metric moment estimate

    E |A_c|_H^(2beta)<=C(epsilon c^r)^(2beta).        (S14)

Indeed, H is comparable to
Q0 c^(-2/sigma)L(c)^p diag(c^(-2)I,I). For s<=c the total spectral
mass of H^(1/2) A_c is bounded by

    C Q0^(sigma/2)c^(-1)L(c)^(p sigma/2)
                                      int_0^c a(s)ds
                         <=C epsilon^sigma c^(r sigma).

Splitting its jumps at a radius R, the large-jump probability and the
small-jump second moment give a tail bound
C min(1,(epsilon c^r/R)^sigma). Integrating that bound proves (S14),
since 2beta<sigma. This argument permits the possibly singular spectral
measure of a kinetic stable integral; no isotropic density comparison
is required for the moment estimate.

Set V(t,z)=P_c F(t,z) and V(T,z)=F(T,z). Equation (S5) gives

    |V-F|<=C epsilon^(2beta)c^(2r beta)               (S15)

uniformly in phase. In particular the smoothing disappears uniformly
at the focal time. It does not leave a fixed contact displacement.

## 4. Uniform full-tail Jensen payment

At fixed t,z,w put b_A=delta_(J_cw)^2F(z+A_c), and define
J(z,w)=E|b_A|-|E b_A|. It is nonnegative. By (S6) and the positive-part
identity for the absolute-value Jensen gap,

    J(z,w)<=4K_F(c)|w|^2.

By (S5), comparison with b_0 and the triangle inequality give the
second bound

    J(z,w)<=2E|b_A-b_0|
                          <=8E|A_c|_H^(2beta).

Both hold on ALL marks. Therefore the complete radial integral is

    int J(z,w)nu(dw)
       <=C K_F(c)^(sigma/2)
                   [E|A_c|_H^(2beta)]^(1-sigma/2)
       <=j(c),                                      (S16)
    j(c)=C S^(-(1-beta)sigma/2)Q0^(sigma/2)
             epsilon^(beta(2-sigma))
             c^(-1+delta_*)L(c)^(p sigma/2).

The calculation is the elementary integral of
min(C K_F r^2,C epsilon^(2beta)c^(2r beta)) against r^(-1-sigma)dr.
It includes the entire tail and works for every fixed sigma<2.
Condition (S10) makes j integrable, with

    int_0^T j(c)dc
       <=C S^(-(1-beta)sigma/2)Q0^(sigma/2)
                         epsilon^(beta(2-sigma))T^delta_*. (S17)

The constant in (S17) may depend on delta_*,sigma,p,beta,r. No uniform
sigma-to-two limit or small-r claim is made.

Averaging (S8), retaining the exact concave-extremal Jensen defect,
and using (S13), yields the global buffered source

    partial_t V+P^- V+a(c)L_(J_c)V
       +P_c[phi'(u)R+(ell/2)G_phi]
       <=a_0(t)V+C j(c)
                      +beta(Sc)^(beta-1)P_c B.       (S18)

Thus the added deterministic stable generator has the CORRECT sign:
it cancels the negative physical derivative of the shrinking copy.
It is not an unpaid change of the original equation.

## 5. A genuinely smooth selector with integrable square-Dini action

Put m=(u_*+ell)/2 and r_*=(u_*-ell)/2. Fix a positive sign parameter
0<e<=1 and sigma<kappa<2, and set psi(w)=min(|w|^kappa,1). Define

    q(t,z,w)=m+a(c)
       -r_* delta_(J_cw)^2 V(t,z)
           /sqrt[(delta_(J_cw)^2V(t,z))^2+e^2 psi(w)^2]. (S19)

This is an actual admissible widened row, between ell and u_*+1.
The exact sign-regularization source is at most

    E_e=(r_* e/2)int psi(w)nu(dw)<infinity.           (S20)

There is a smooth density for P_c when c>0, and its first and second
relative derivatives in the CURRENT physical jump direction satisfy

    |D_(J_c e_v) p_c|<=C l(c)^(-1)p_c,
    |D_(J_c e_v)^2 p_c|<=C l(c)^(-2)p_c,             (S21)
    l(c)=[(c/2)a(c/2)]^(1/sigma)
         comparable to epsilon Q0^(-1/2)
                         c^(r+1/sigma)L(c)^(-p/2).

Here e_v is any unit vector in R^d. To check (S21) without using a
conjectured time-inhomogeneous heat-kernel result, extract from the
noise on [c/2,c] its CONSTANT intensity a(c/2). The remaining intensity
is nonnegative by monotonicity, hence is an independent convolution.
In coordinates (Y-cV,V), that extracted component is a reflected
ordinary additive kinetic stable process over length c/2. Its vertical
direction is precisely J_c in the original forecast coordinates.

The primary source is Hou and Zhang, Heat kernel estimates for nonlocal
kinetic operators, arXiv:2410.18614v2,
https://arxiv.org/html/2410.18614v2, Theorem 1.1, equations (1.13)--(1.14).
The complete displayed theorem was reopened on 19 November 2026.
It gives upper derivatives of every integer order with the same profile
as the lower density, for the time-homogeneous increment kernel. Apply
orders one and two with constant isotropic intensity. Reflection and
convolution preserve the resulting relative inequalities. Remark 1.2's
suggested time-dependent extension is NOT invoked here.

Positivity gives (S21) with V in place of p_c. On |w|<=l(c), the first
bound compares V along the receiving segment and the second gives

    |delta_(J_cw)^2 V(t,z)|
                     <=C l(c)^(-2)V(t,z)|w|^2.      (S22)

Since 0<=V<=M^beta<=1, split the critical radial Dini integral at
min(l(c),1). On the smaller region use (S22); on the rest use the fixed
bound |q-m-a(c)|<=r_*. The elementary integral

    int_0^1 min(1,A^2 r^(2(2-kappa)))dr/r
                           <=C_kappa[1+log_+ A]

then proves, at EVERY sender,

    int |q-m-a(c)|^2 min(1,|w|^sigma)nu(dw)
         <=C[1+|log e|+log_+(1/l(c))].               (S23)

Consequently every actual q-law has the same uniform critical action

    E_R<=C T[1+|log e|+|log epsilon|+log Q0
                     +(r+1/sigma)log(e/T)+p].       (S24)

The constants include the fixed ell,u_*,d,sigma,p,r,beta,kappa dependencies.
For the logarithms, use integral_0^T log(1/c)dc=T[log(1/T)+1] and
integral_0^T log(log(eT/c))dc<=T. Thus the singular terminal smoothing
cost is logarithmic and integrable, whereas the source error (S16)
is paid by the chosen positive power delta_*.

## 6. Actual source law, literal terminal observation, and EAD scope

At a fixed classical stage, V is smooth in phase for t<T, locally time
regular there, bounded, and continuous through T. The inverse-Gramian
contact estimate and (S15) give the literal terminal field

    V(T,Y,V_velocity)
                     =min(g(T,Y,V_velocity)^beta,M^beta). (S25)

There is no velocity infimum or approximate original position left.
For a union, g here means the union of the original fields, with their
selected contact index retained in the earlier costs.

For each nonzero mark, q is continuous in phase and time, including
the terminal extension obtained from (S25). An actual conservative
kinetic q-law is obtained by finite-annulus Poisson thinning, uniform
stable characteristic tightness, and the continuous-annulus martingale
limit. Deleted paired cores cost C rho^(2-sigma) on smooth tests;
outer tails are controlled by the original structural bound. This is
an existence statement, not a uniqueness or common-Markov-family claim.
In physical coordinates X=Y-cV_velocity the law has X'=V_velocity and
actual velocity jumps w. The added row a(c) is part of this SAME law.

For a legitimate bounded source region and honest exit tau, apply Dynkin
first before T-delta, use (S18)--(S20), and discount by
A_0(t)=integral_0^t a_0. At almost every physical time the convolved
inequality holds at every buffered sender. As delta decreases, bounded
continuity passes the literal terminal/stopped observation, while all
nonnegative original-contact costs pass by Fatou. Thus, whenever the
explicit B-term is controlled on that actual region,

    E[e^(-A_0(theta))V(theta,Z_theta)]
      +E int_0^theta e^(-A_0(t))
                         P_c[phi'R+(ell/2)G_phi](t,Z_t)dt
       <=E V(0,Z0)+C int_0^T j(c)dc+E_e T
          +E int_0^theta beta(Sc)^(beta-1)P_cB(t,Z_t)dt, (S26)
    theta=tau wedge T.

The endpoint at an exit is its actual overshoot, not a clipped value.
Source stops may be chosen from buffered continuity levels as in the
terminal-law note; no future-survival conditioning is introduced.
At an exact own birth U(0,Z0)=0, the entrance debit is

    V(0,Z0)<=(ST)^beta+C epsilon^(2beta)T^(2r beta).   (S27)

Continue by the deterministic midpoint row m+a(c) after the honest exit.
The predictable residual then vanishes after that exit and still obeys
(S24). Given a spare positive initial moment, the actual upper stable
row propagates the required moment. EAD applies with the one-dimensional
factor m+a(c) and the residual in (S23). Conditional averaging of a
history-dependent exit flag given current phase uses the same actual
forward flux and Jensen; it does not construct a replacement process.
The result is phase-TIME absolute continuity and its LlogL bound,
uniform in original classical indices when the declared parameters
and source data are fixed. It is NOT density at the single time T.

## 7. Original-classical cutoff repair for the noncompact copy

Here is an explicit native implementation of the source-region issue.
Use the complete ZBU32 original approximation, blob
13364903477669cc33c67f721b252a011b191c57: at fixed alpha, W_j approximates
the native profile on the 2R_j box, |W_j|<=M_j<=C(1+R_j)^alpha globally,
and its ORIGINAL equation with row k_j holds on the R_j box. The new
small-floor barriers may replace the old ones exactly as in the audited
root_small_floor_barriers_and_two_colour_contact_compactness.md,
dbcd04ebd430f3ff726be9009ba895f32bc24c99.

Make ONE explicit modification of ZBU's nonnegative correction:

    E_j^in(z)=delta_j+2M_j[chi(4v/R_j)+chi(4x/R_j)],
    h_(i,j)^in=[i+(1-2i)W_j+G_i+E_j^in]/alpha,        (S28)

where chi=0 on B1 and chi=1 off B2, and 0<=chi<=1. Thus the correction
starts at R_j/4 and is fully on at R_j/2. This only increases the old
correction if chi is chosen radially nondecreasing. Global nonnegativity
also follows directly from the 2R_j approximation and, outside that box,
from 2M_j dominating the bounded W_j. It remains an original receiving
field; NO receiving values are discarded or clipped.

For j sufficiently large at the already fixed alpha, a contact with
h_(i,j)^in<M has both |x|,|v|<R_j/2. Indeed outside that box at least
one full correction contributes 2M_j, while the raw field is bounded
below by -M_j-O(1); its normalized height eventually exceeds M.
Such a contact is therefore in the ORIGINAL equation region. There,

    (T+L_kj) h_(i,j)^in
      <=S_j+C M_j/alpha * 1_{|x|>=R_j/4},            (S29)
    S_j=C0+(h_j+C M_j R_j^(-sigma))/alpha.

The full generator of the velocity/spatial correction costs at most
C M_j R_j^(-sigma)/alpha; the spatial correction's material derivative
is bounded by C M_j |v|/(alpha R_j) on its transition. Nonflat contacts
already have |v|<R_j/2, yielding exactly the last term in (S29).
Choose S>=1 as a fixed majorant of S_j for all sufficiently large j at
fixed alpha. S may be chosen uniformly in alpha after the j-first limit.

The full focusing envelope of (S28), followed by the scalar cap (S4),
is flat at height M^beta outside an expanded finite box: a nonflat
contact has height below M and hence lies in R_j/2, while its quadratic
penalty bounds its center displacement by C sqrt(M). The constant is
uniform in t because Sigma(c)<=Sigma(T). Thus no original source is
required at a far plateau sender; its transformed generator is
nonpositive. The only additional active B in (S8) is bounded by

    C M_j/alpha * 1_{|z|>=c_*R_j},                   (S30)

for large j, in either fixed forecast or physical coordinates. Every
original receiving curvature and gap in R still uses (S28) on ALL marks.

On a fixed bounded actual center region, the stable copy tail gives

    P_c B<=C (M_j/alpha)R_j^(-sigma) int_0^c a(s)ds.

Consequently the last term in (S26) is bounded by

    C (M_j/alpha)R_j^(-sigma)
       epsilon^sigma Q0^(-sigma/2)S^(beta-1)
       int_0^T c^(beta+r sigma)L(c)^(-p sigma/2)dc.  (S31)

It is finite at the focus and tends to zero as j increases at FIXED
alpha, since alpha<sigma. This is the full noncompact-copy source
charge. Uniform local L1/BV and plateau regularity justify convolution
at each preterminal classical stage. No unknown derivative of W_j
outside its equation box is used.

At fixed alpha, take the original classical limit on growing compact
regions, carrying every original contact and receiving cost first on
finite annuli. The inward correction disappears on each fixed receiver
compact, and its inherited full stable tail costs M_j R_j^(-sigma)/alpha
vanish. Positive costs then pass by Fatou/increasing annuli. The next
alpha limit keeps T,Q0,p,r,beta,M,epsilon,e fixed. The uniform small-height
contact theorem and its original-own-law witnesses can supply additional
uniform contact compacts when needed; they do not justify reversing
this order. The individual-alpha terminal identity (S25) is not an
assertion of uniform terminal convergence as alpha decreases; retaining
its expectation in an outer alpha limit requires the trace control
identified next. No such passage is included in the claim.

## 8. Exact payoff and unresolved trace/communication interface

The construction simultaneously has an integrable metric reaction,
an arbitrarily small additional smoothing source at fixed parameters,
a genuine actual full row, and finite critical square-Dini action.
Both contact coordinates and the smoothing copy focus to the original
phase. This combination is stronger than the fixed-width SDE32 claim.
It does not resolve the target's communication obligation.

The EAD conclusion remains a phase-TIME statement. At a positive age c,
the original position and velocity contact widths are of orders
Q0^(-1/2)c^(1+1/sigma)L(c)^(-p/2) and
Q0^(-1/2)c^(1/sigma)L(c)^(-p/2), respectively. For a native raw field
with only its unit alpha modulus, fixed positive c gives a fidelity
bound of the form delta_contact^alpha, which need not tend to zero as
alpha tends to zero. Achieving a fixed raw-profile error by this bound
requires an exponentially small age layer, or log Q0 of order 1/alpha.
A phase-time entropy estimate does not furnish a trace on that shrinking
layer. Randomizing the terminal focus is still a diagonal observation
and does not automatically convert it into occupation under one law.

If log Q0 is of order 1/alpha, (S24) and EAD permit an entropy constant
of order 1/alpha. Multiplying it by a raw alpha source is only order
one; no vanishing communication error follows from that bookkeeping.
Likewise separate selected rows do not have a terminal common component
merely because each enjoys finite integrated Dini action.

The remaining concrete task is a paid near-terminal trace or original
same-history communication estimate for THIS row, retaining its source
and all normalized cohort losses. No terminal spatial lower bound,
immutable-color retention gain, or fixed-time curvature trace has been
assumed in (S26).
