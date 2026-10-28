# Planar stationary Holder estimate in arbitrary velocity dimension

Date: 2026-10-28. Author: `/root/counterexample_probe`.
Status: complete written extension; independent reconstruction requested.

The inherited `stationary_holder.md` (blob
6284deb73f74ef832b40ac7e9d3773ce692776c7) proves the one-position,
one-velocity case. Its proof was read in full. This note proves that
the same crossing mechanism works in EVERY velocity dimension when
there is only one active stationary position coordinate. The distinct
`one_coordinate_geometric_steering_20261026.md` and its audit were also
read: they concern one controlled member of an all-dimensional pair,
not this stationary dimensional extension.

## PSH1. Precise theorem

Let d>=1, 0<sigma<2 and 0<lambda<=Lambda. Use the d-dimensional
increment-even centered velocity extremals

       L_k u(v)=(1/2) integral delta_w^2 u(v)
                                  k(w)|w|^(-d-sigma)dw,
       lambda<=k(w)<=Lambda,       k(w)=k(-w).

Let f be bounded on (-1,1)_q x R^d_v, with continuous local C1
derivatives in q and C2 derivatives in v on (-1,1)xB_1, and assume

       M^-f-H<=v_1 f_q<=M^+f+H       a.e. in (-1,1)xB_1,     (PSH1.1)

where H>=0. There are beta in (0,min{1,sigma}) and C, depending only
on d,sigma,lambda,Lambda, such that

       |f(q,v)-f(p,w)|
          <=C(M+H)(|v-w|+|q-p|^(1/(1+sigma)))^beta           (PSH1.2)

for |q|,|p|<1/2 and |v|,|w|<1/2, with
M=ess sup_((-1,1)xR^d) |f|. In particular the Euclidean exponent
beta/(1+sigma) is structural.

For the original kinetic problem this applies when f is stationary
and depends on x only through q=e.dot.x, for one fixed unit vector e.
Rotate velocities and positions together to make e=e_1. The original
kernel may still depend arbitrarily on physical time and all position
and velocity coordinates. Fubini transfers its extremal inequalities
to (q,v), since f and its extremals do not depend on the discarded
variables. No factorization of the full d-dimensional increment
multiplier is required.

Clip f on the full strip to [-M,M]. Its interior values are unchanged
by continuity; Fubini preserves (PSH1.1) almost everywhere. Hence all
global bounds below can be taken pointwise.

## PSH2. Fixed crossing event with vector velocity

Set D=(-1/2,1/2)xB_(1/2) and
C_r=(-r^(1+sigma),r^(1+sigma))xB_r. There are structural rho in
(0,1/8) and p_E>0 such that, from every point of C_rho, the actual
process with generator

       A=-v_1 partial_q+L_k

has probability at least p_E of remaining in D through time one,
crossing the entire q interval of C_rho, and having |Q'|=|V_1|<=1/2.
For the comparisons below it suffices to construct k equal to lambda
on |w|<=zeta and otherwise measurable in [lambda,Lambda], extending
it by lambda outside D. This has a literal realization: additive
isotropic lambda-stable noise and finite residual Poisson proposals
on |w|>zeta, with predictable acceptances.

For an explicit skeleton, use jumps near +(1/8)e_1 at time 1/8
and -(3/8)e_1 at time 1/2. Starting from zero, at time 3/8 the
position is -1/32 and at time one it is 5/64. The entire skeleton
stays strictly in D; every transverse velocity remains zero.
Small fixed time/mark neighborhoods and sufficiently small initial
C_rho preserve all inequalities with positive margins.

Choose r>zeta small. In the upper-intensity proposal process
Lambda 1_(|w|>r)|w|^(-d-sigma)dw dt, prescribe exactly those two
proposals, each with acceptance mark at most lambda/Lambda, and no
others through time one. The probability is structural and positive.
Conditionally on this entire LARGE-proposal configuration, the
independent small-jump driving measures retain their martingale
property, even with state-dependent predictable acceptance. Their
vector compensated sum satisfies

       E sup_(t<=1)|M_t^small|^2<=C_d Lambda r^(2-sigma).

Evenness removes every finite-annulus drift. The q error is bounded
by the integral of the velocity error. Decreasing r makes the
conditional probability of respecting all margins at least 1/2.
This proves the event uniformly in zeta<r, with no conditioning on
future accepted jumps and no rough martingale-problem uniqueness.

## PSH3. Fixed-set hitting uses a scalar position and a vector fiber

For a closed A subset closure(C_rho), define

       h_A(q)=Leb_d{v:(q,v) in A},       0<=h_A<=b_rho:=|B_rho|.

On the crossing event, the scalar area formula gives

       integral_0^1 h_A(Q_t)dt >=2|A|.                     (PSH3.1)

One direct justification is to compose Q with a Lipschitz primitive
of h_A, using |Q'|<=1/2 and the full crossing. No monotonicity of Q
is needed. Let tau=tau_A wedge tau_D wedge 1 and let P_A be the
probability of hitting A before the other stops. If the start lies
in A there is nothing to prove. Otherwise, on hit paths the deleted
post-tau occupation is at most b_rho. Since the crossing event has
no domain exit,

       E integral_0^tau h_A(Q_t)dt >=2p_E|A|-b_rho P_A.      (PSH3.2)

Before tau, each receiver in A has |u-V_(t-)|<1, because the source
velocity is in B_(1/2) and the receiver in B_rho. Its jump density
is therefore at least lambda. The number of jumps landing in A up
to tau is at most one and its expectation is at most P_A. The
marked compensator, first on epsilon<|w|<epsilon^(-1) and then by
monotone convergence, gives

       P_A>=lambda E integral_0^tau h_A(Q_t)dt,
       P_A>=c_H|A|,
       c_H=2lambda p_E/(1+lambda b_rho)>0.                 (PSH3.3)

The d-dimensional velocity volume is the only changed factor here.
This is fixed-set hitting at a variable time, not a fixed-time
transition density or a moving-spacetime hitting assertion.

## PSH4. Oscillation improvement and the test-dependent cutoff

Suppose |u|<=1 globally on the receiving strip and its source in
C_1 is at most epsilon. One of the closed sets
A_-={u<=0} intersect closure(C_rho) and
A_+={u>=0} intersect closure(C_rho) has at least half of |C_rho|.
Take A_-; the other case uses 1+u. Let chi(v) be smooth, equal to
one on B_(1/2), supported in B_(3/4), with 0<=chi<=1, and put
G=chi(1-u). Then G>=0 at every receiving velocity and, at bases in D,

       L_kG<=L_k(1-u),
       v_1G_q-M^-G>=-epsilon.                              (PSH4.1)

Compact support inside the classical velocity region makes both
terms in (PSH4.1) continuous, by a local second-difference bound and
dominated convergence away from zero. The a.e. inequality therefore
holds everywhere. Select the exact minimizing even endpoint kernel,
then replace it by lambda on |w|<=zeta. The error is at most
e_zeta=C_G zeta^(2-sigma), tending to zero for this fixed G.
The actual finite-remainder process from PSH2 satisfies

       AG<=epsilon+e_zeta       before exit from D.

A harmless q cutoff outside closure(D) makes the Dynkin test global.
At tau, G>=1 on A_- and G>=0 everywhere. Optional stopping gives

       1-u(q,v)>=P_(A_-)-epsilon-e_zeta.

Let zeta decrease to zero for this fixed test. From PSH3, the chosen
set has hitting probability at least p_*=c_H|C_rho|/2. For
epsilon<=epsilon_0:=p_*/2, oscillation improves by

       osc_(C_rho)u<=2(1-delta_*),       delta_*=p_*/4>0.   (PSH4.2)

Every constant is structural. The cutoff is removed before using
this lemma in the oscillation iteration.

## PSH5. Grazing-plane envelopes, including all receiving tails

Here is the additional geometric freedom needed in d>1. If v_*1=0,
the translation v=v_*+V preserves v_1 partial_q. Thus PSH2--4 apply
at every grazing center (q_0,v_*) with v_*1=0 and |v_*|<=3/4,
using one fixed interior radius R_0>0. It is unnecessary to translate
the first velocity coordinate.

Use the scaling

       q=q_0+r^(1+sigma)Q,       v=v_*+rV.

Both operators acquire r^sigma, with unchanged kernel bounds.
Put eta=rho/2 and choose beta>0 small so that

       beta<min{1,sigma},       eta^beta>=1-delta_*,
       C_(d,sigma) Lambda
        [eta^(-beta)/(sigma-beta)-1/sigma]<=epsilon_0/2.      (PSH5.1)

The last expression tends to zero with beta. Normalize the global
bound to one and the source to at most epsilon_0/2. As in the
explicit nested-interval induction ST4, let a_k=eta^(k beta) and
choose nested intervals [m_k-a_k,m_k+a_k] containing u on C_(eta^k).
The normalized kth rescaling obeys on its WHOLE velocity strip

       |u_k(Q,V)|<=2eta^(-beta)max{1,|V|}^beta-1.           (PSH5.2)

Indeed, if eta^(j+1)<=eta^k|V|<eta^j, nesting at scale j gives
|u-m_k|<=2a_j-a_k; outside the original velocity unit ball use the
global bound and |m_k|<=1-a_k. The q coordinate lies in the same
larger box whenever it lies in the kth rescaled unit strip.

Clipping u_k to [-1,1] changes no value in C_1. At |V|<1/2 its
collision error is at most

       C_(d,sigma) Lambda integral_1^infinity
                (eta^(-beta)r^beta-1)r^(-1-sigma)dr
       =C_(d,sigma) Lambda
          [eta^(-beta)/(sigma-beta)-1/sigma]
       <=epsilon_0/2.                                     (PSH5.3)

Polar coordinates cancel the extra d-dimensional power exactly.
Rescale C_(1/2) to C_1, apply PSH4, and use eta=rho/2 to obtain the
next interval with half-width a_(k+1). The scaled source decreases
by eta^[k(sigma-beta)]. This proves

       osc_(C_r(q_0,v_*)) f<=C(M+H)r^beta,       r<=R_0,     (PSH5.4)

uniformly over the above grazing centers. It also gives the pointwise
envelope relative to f(q_0,v_*) in the corresponding box. Fixed
larger radii are controlled by the global bound.

## PSH6. Nonzero normal velocity: the genuine d-dimensional parabolic step

Fix (q_0,v_0) in the output region, let b=|v_01|>0 and r=b/16,
and use the grazing anchor v_*=(0,v_02,...,v_0d). For b small put

       q=q_0+v_01 r^sigma tau,       v=v_0+r y,
       U(tau,y)=[f(q,v)-f(q_0,v_*)]/[(M+H)b^beta].          (PSH6.1)

On |tau|<2, |y|<4, v_1 has the sign of v_01 and
4/5<=v_01/v_1<=4/3. Therefore U satisfies two ordinary parabolic
extremal inequalities with velocity ellipticity in
[lambda/2,2Lambda] and error at most C b^(sigma-beta). Indeed,
U_tau=(v_01/v_1)r^sigma(v_1 f_q)/[(M+H)b^beta]; the prefactor
v_01/v_1 is positive, and r^sigma Lf/[(M+H)b^beta] is the
rescaled velocity operator. The sign of q time is reversed when
v_01<0.

For sufficiently small structural b_0>0, PSH5 and the global bound
give the complete receiving envelope

       |U(tau,y)|<=C(1+|y|)^beta,          |tau|<2.          (PSH6.2)

For nearby receivers use (PSH5.4) at the anchor, since both the q
width to the power 1/(1+sigma) and |v_0-v_*| are O(b). If a receiver
leaves that fixed neighborhood, |y|>=c/b and the global bound
C b^(-beta) is also bounded by C(1+|y|)^beta.

Multiply U by a smooth velocity cutoff equal to one on B_3 and
supported in B_4. At bases in B_2 its collision error is bounded
by

       C integral_(|y'|>3) (1+|y'|)^beta
                                      |y'-y|^(-d-sigma)dy'<=C,

since beta<sigma. The cutoff is uniformly bounded, continuous in
the time variable with values in the weighted L1 space, and has
continuous time derivative and extremals. Thus its a.e. inequalities
pass to every base point.

Primary input checked directly on 28 October: H. Chang Lara and
G. Davila, *Regularity for solutions of non local parabolic equations*,
arXiv:1109.3247v2 (16 May 2012), https://arxiv.org/pdf/1109.3247 .
Theorem 5.1 (PDF pages 26--27) is explicitly in arbitrary dimension n;
its Section 2.3 (PDF page 5) uses all even measurable stable-comparable
increment kernels. Set n=d and sigma_0=sigma/2; enlarge its scalar
ellipticity parameter so [(2-sigma)/L,(2-sigma)L] contains
[lambda/2,2Lambda]. The required local supremum, weighted receiving
norm and source are uniformly bounded after the cutoff. No kernel
derivative or source-variable continuity is required. Its estimate
gives, on one fixed smaller interior rectangle,

       |U(tau,y)-U(tau',y')|
          <=C(|y-y'|+|tau-tau'|^(1/sigma))^alpha_0.          (PSH6.3)

Decrease beta so that beta<=alpha_0; PSH5 remains valid. For b>=b_0,
instead take one fixed radius r_1<b_0/16, small enough for the q
margin, and amplitude M+H. The same parabolic argument gives a
uniform local estimate; no small-amplitude assertion is needed.

## PSH7. Pairwise patching

For two output points let

       D_*=|v-w|+|q-p|^(1/(1+sigma)),
       b=max{|v_1|,|w_1|}.

Large D_* is covered by the global bound. If D_*>=c b and D_* is
small, center PSH5 at (q,(0,v')), where v' denotes the transverse
part of v. Both points lie in a grazing box of radius C_c D_*.
Thus (PSH1.2) follows from (PSH5.4).

If D_*<c b, choose the point whose normal velocity has magnitude b
as the center in PSH6. For sufficiently small structural c, the
other point belongs to its output rectangle. The normalized
parabolic distance is bounded by

       16|v-w|/b
        +(16^sigma |q-p|/b^(1+sigma))^(1/sigma)
       <=C[D_*/b+(D_*/b)^(1+1/sigma)]<=C D_*/b.

When b<=b_0, undoing the amplitude in (PSH6.3) yields

       C(M+H)b^beta(D_*/b)^alpha_0<=C(M+H)D_*^beta.

For b>=b_0 the fixed-radius version gives the same beta bound.
This completes the proof of PSH1.

## Scope

The conclusion is structural at every fixed parameter tuple and
every velocity dimension. It excludes planar stationary classical
counterexample sequences with uniformly bounded source, including
ones whose formal angular traces lose continuity. In that sense it
is stronger than VPI's conditional continuous-interface no-go.

It does not prove the unrestricted kinetic estimate: genuine
dependence on multiple spatial coordinates, or on physical time,
does not permit PSH3's fixed-set scalar crossing argument.
