# Averaged original receivers pay centre colour flips on the focusing union law

Date: 2026-11-19. Author: /root/kinetic_mollification.
Status: auxiliary retention theorem and explicit conditional native
contradiction criterion; independent audit requested. No parameter choice
closing the final inequality is asserted.

This addresses a specific interface left by the noncompact smoothing:
its source pays AVERAGED original contacts, while its Markov law and
common phase component concern actual centres. A good-copy event is
used inside each retained receiving integral, not subtracted as a global
rare-cohort failure probability.

## 1. Fixed inputs and order

Use the complete source notes

- mollification_remaining_time_stable_smoothing.md,
  c4d19502b439f8e5c936203ae15d5316093458c6, with matching audit
  90f82f2b13da1e0808a9772a3ac2674f6fb60d85;
- mollification_relative_sign_path_equivalence.md,
  5769a666ea8dd0ae5c56fc226b76b6c9ae0417be, a new candidate whose
  independent audit is still requested when this note is written.

The latter's common-row phase-overlap theorem is an explicit input to
Section 6; Sections 2--5 prove retention directly from its source law.

Take two inward-corrected classical native fields g_(i,j) from the
first note's S28, i=0,1, at FIXED alpha. All their original velocity
receivers are retained. Use the new small-floor barriers, with floor
constant c_delta, or any already justified exact-anchor barriers with
its declared floor. Their source is S plus the explicit distant error.
Their own births tend to zero j-first, and on every fixed original
phase compact they converge to the corresponding sharp native fields.

Use the full inverse-Gramian metric H(t), D0=0, and separate envelopes

    U_i(t,z)=inf_[contact of i](g_i+quadratic penalty),
    U=min(U_0,U_1),
    F=min((U+Sc)^beta,M^beta), V=P_c F,
    c=T-t, 0<beta<min(1/2,sigma/2).                  (C1)

Here z=(Y,V_velocity) is the actual forecast phase and X=Y-cV_velocity.
The feedback q is selected from this UNION V by the relative formula
P3 in the cited path-equivalence note. It is independent of the
immutable entrance bit. The full q-law is retained even after a source
stop; stopping does not change the feedback or its common continuation.

Fix heights and a copy gate satisfying

    0<h<H, H+ST<M,
    eta_gate>0, (sqrt(h)+eta_gate)^2<H.              (C2)

All parameters and the physical horizon T are chosen BEFORE the
native alpha limit, and the original classical j limit remains first.

## 2. Fixed-metric native separation and the full receiver margin

Let L_sep>0 be fixed. Choose Q0 so every two original competitors of
penalty at most H at the SAME output phase have kinetic distance at
most exp(-L_sep), uniformly for t in [0,T]. The same holds between a
literal shifted prejump competitor and a postjump competitor, because
both correspond to the same postjump output and J_c w preserves the
penalty displacement exactly.

A sufficient quantitative condition follows from the Gramian bounds:

    D_H(t)<=C c^(1/sigma) {
           (H/Q0)^(1/2)L(c)^(-p/2)
          +(H/Q0)^(1/[2(1+sigma)])L(c)^(-p/[2(1+sigma)])}
            <=exp(-L_sep),                         (C3)

where L(c)=log(eT/c). The limiting value at c=0 is zero. In particular
Q0 may be chosen finite in terms of H,T,L_sep and the stable tuple.
The distance in (C3) is the ORIGINAL kinetic d0 distance, including
both original coordinates, not a forecast-only distance.

On any fixed bounded output region and finite original receiver
compact, the exact sharp modulus and the barrier derivative bound give

    |g_i(z)-g_i(z')|
       <=[d0(z,z')^alpha+2delta_j]/alpha+C_B|z-z'|,
    g_0(z)+g_1(z)>=[2exp(-c_delta alpha)-1]/alpha.    (C4)

For j sufficiently large the inward cutoff is constant on these
compacts, so it cancels in differences. The second bound is global
because its correction is nonnegative. The positive time correction
has simply been dropped from its lower bound.

Define

    gamma_(alpha,j)
      =[2exp(-c_delta alpha)-1-exp(-alpha L_sep)-2delta_j]/alpha
                      -2H-C_B exp(-L_sep),
    gamma_*=L_sep-2c_delta-2H-C_B exp(-L_sep).        (C5)

Choose L_sep so gamma_*>0. Then, first at sufficiently small fixed
alpha and then for large original j, gamma_(alpha,j)>=gamma_*/2=:gamma>0.
These are exactly the native zero-birth separation limits; no profile
is divided by a contrast smaller than its global modulus.

There are two consequences.

First, at most one separate U_i can be <=H at a centre. If both were,
compare their two contacts using (C3)--(C4); their sum and differences
would force 0>=gamma_(alpha,j).

Second, consider a jump whose pre- and post-union contacts use opposite
colours and whose two union heights are <=H. Let (i,z_*,P_*) be the
pre-contact and (1-i,z_post,P_post) the post-contact, with each P the
nonnegative full quadratic penalty. The literal original receiving
gap is

    G_w=g_i(t,x_*,v_*+w)+P_*-U(t,z+J_cw)>=0.         (C6)

The shifted old contact and the new contact obey (C3). The exact sum/
difference calculation using (C4) gives

    G_w>=gamma_(alpha,j)+P_*+P_post>=gamma.          (C7)

This is a FULL original velocity receiver at the unchanged x_*. It
is not an evaluation of g_i at the centre or at a chosen common Y.
The geometry keeps both input coordinates, which is essential here.

## 3. The actual source contains this full receiving reserve

At a differentiability/Alexandrov point of U and a selected true
contact of colour i, put

    a_w=delta_(J_cw)^2 U, d_w=delta_w^2 g_i(contact).

Joint shift invariance of the quadratic penalty gives

    d_w-a_w=G_w+G_(-w)>=0.

The elementary widened-row inequality for
q_*(a)=(Lambda+lambda)/2-(Lambda/2)sign(a) is

    q_*(a)a-kd
       <=-(lambda/4)(|a|+|d|)-(3lambda/4)(d-a),
                       lambda<=k<=Lambda, d>=a.

Including the generator's half factor therefore proves that the
original source reserve may retain

    R_gap=(3lambda/8)int[G_w+G_(-w)]nu(dw)
                          =(3lambda/4)int G_w nu(dw). (C8)

The equality uses the even mark measure, not source--receiver symmetry.
Each original receiver is kept. The subcritical full tail and the
semiconcavity/BV local L1 argument make this a legal nonnegative
averaged reserve. Cusp points need not be evaluated on a new law.

After the concave metric transformation and stable convolution, the
actual source P9 retains

    Rbar>=P_c[phi'(U+Sc) R_gap].                     (C9)

The sign regularizer changes only its displayed multiplicative reaction.
It does not remove (C9).

## 4. A good copy inside the receiving integral pays centre flips

Let J(t,z) denote the unique low centre colour whenever U(t,z)<=h.
Fix a sender and a mark for which BOTH actual centre heights are <=h,
both centres are in a declared bounded source region, and their
low colours are opposite.

For the SAME copy displacement A at sender and receiver, each separate
envelope has the global square-root metric bound. On

    E_copy={|A|_(H(t))<=eta_gate},

the pre-active separate envelope at z+A and the post-active one at
z+J_cw+A are both below H by (C2). The uniqueness at height H from
Section 2 identifies their shifted active colours with the corresponding
actual centre colours. Thus (C7) applies at this sampled source and
literal sampled receiver, for every true contact selected there.

The stable-copy metric moment/tail estimate gives, uniformly in time,

    P(E_copy)>=p_copy>0,                             (C10)

for example p_copy=1/2 after choosing epsilon T^r sufficiently small
relative to eta_gate. This event is independent of the mark being
integrated: its definition uses only the SAME copy shift. On it,

    phi'(U(t,z+A)+Sc)
                     >=beta(H+ST)^(beta-1)=:c_phi>0.

Consequently the nonnegative reserve (C9) gives the pointwise rate bound

    Rbar(t,z)>= (3lambda/4)c_phi p_copy gamma
          int 1_{low-to-low opposite-centre-colour jump} nu(dw). (C11)

This is the key relative transfer. A copy-tail probability has NOT
been subtracted from a rare communication mass. The good-copy
probability multiplies the paid original receiving reserve for each
actual candidate flip. Every omitted copy/mark contribution is
nonnegative and remains in the source ledger.

## 5. Honest height, region and colour retention

Run the full common q-law from its own anchor with immutable tag i.
Let tau_h be its first exit from U<h, tau_R its first exit from a
fixed bounded phase region, and theta=tau_h wedge tau_R wedge T.
These are actual stopping times with their literal overshoots.
The current source is used only before theta. Put

    B_i=E V(0,Z0)+C int_0^T j(c)dc
                             +E int_0^theta Bbar(t,Z_t)dt,
    A_*=int_0^T[a_0(t)+a_e(t)]dt.                   (C12)

The first term is bounded by
(ST+birth_(i,j))^beta+C epsilon^(2beta)T^(2r beta), with birth tending
to zero j-first. The distant Bbar term is exactly the one already
proved to vanish at fixed alpha and bounded source region.

Let eta_err=C epsilon^(2beta)T^(2r beta), so |V-F|<=eta_err.
Choose it smaller than h^beta/2. On an actual height exit before the
region exit, V(theta)>=h^beta-eta_err. The stopped source therefore
implies

    P(tau_h<=tau_R wedge T)
                       <=exp(A_*)B_i/(h^beta-eta_err).          (C13)

Let N_flip count jumps before theta with both centre heights <=h,
both centres inside the phase region, and opposite low centre colours.
Its indicator is a predictable source-and-mark function; it does not
condition on future survival. Since the actual row is bounded by
q_max=u_*+1, compensation and (C11) give

    E N_flip<=[4q_max/(3lambda c_phi p_copy gamma)]
                                                   exp(A_*)B_i. (C14)

The original fields and envelopes are continuous at a fixed classical
stage, including their full-phase focal extensions. A continuous change
of low colour would create two simultaneous <=H envelopes. Hence,
before a height/region failure, a change of colour occurs through one
of the counted jumps. Accumulating ever smaller jumps do not create
an uncounted change: cadlag limits and continuity on the fixed compact
would again give a forbidden low tie. Initially the exact own zero
branch, or its sufficiently small classical approximation, has colour i.

At the focus U_i(T,Z_T)=g_i(T,X_T,V_T). Thus the probability that the
terminal phase fails to belong to its OWN original low set
A_i={g_i(T,.)<=h} is bounded by

    Bad_i<=exp(A_*)B_i {
             1/(h^beta-eta_err)
              +4q_max/(3lambda c_phi p_copy gamma)}
                                      +P(tau_R<=T).            (C15)

The global upper stable row gives the usual maximal tail for the last
term. Its radius may be chosen AFTER a desired fixed communication
mass, because the full feedback is not changed by this source stop.
Then choose j large enough for that region and the original source
buffers. The true exit values in (C13) have not been clipped.

## 6. Exact conditional native contradiction gate

For sufficiently small alpha, the global sum in (C4) is larger than
2h, so the terminal original low sets A_0 and A_1 are disjoint.
If the new common-row path-equivalence theorem supplies a terminal
common phase component of mass omega0, elementary measure comparison
gives

    Bad_0+Bad_1>=omega0.                             (C16)

Indeed any measure dominated by both terminal laws assigns at least
its total mass to A_0 complement plus A_1 complement. This argument
uses the original terminal fields at the fixed classical stage; it
does not require an outer-alpha trace or terminal density.

Therefore a concrete sufficient contradiction criterion is

    exp(A_*)(B_0+B_1) {
          1/(h^beta-eta_err)
           +4q_max/(3lambda c_phi p_copy gamma)}
          +P_0(tau_R<=T)+P_1(tau_R<=T)<omega0.       (C17)

All quantities in (C17) come from the SAME full union row and its
actual original receiving source. The physical T is fixed before the
original classical and alpha limits. If fixed parameters satisfy this
strict inequality after their displayed j-first errors vanish, the
native sharp-failure configuration is impossible. This note supplies
no such parameter choice.

For the candidate path-equivalence lower bound, with t0=T/2,

    omega0 >= c T^(2d+4sigma+4) exp(-C A_I),
    A_I<=C D0 e0^(-sigma/2),
    int a_e<=C D0 e0^(1-sigma/2),
    D0=Q0^(sigma/2)[epsilon T^r]^(-sigma).            (C18)

Increasing h can reduce the first source/height term in (C17), but
(C5) then asks for L_sep of order h and (C3) can force Q0 to grow
exponentially in h. Tightening the smoothing source shrinks epsilon
T^r, which also increases D0. The certified overlap can consequently
deteriorate much faster than the source/height bound. Merely choosing
h larger, T smaller, or the metric sharper does not establish (C17).

The supported new result is the SAME-copy transfer (C11) and its honest
finite-height retention estimate (C15). It removes the unproved step
from averaged original receiving work to actual centre flips. The
remaining executable task is a sharper relative source/overlap bound,
or a genuine parameter choice satisfying (C17), with every constant
and source carrier still present.
