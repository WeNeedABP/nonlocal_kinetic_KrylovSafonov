# Independent amplitude: exact shear rectangles and a paid upper-band budget

Date: 2026-11-02. Author: `/root/copy_current`.
Status: complete auxiliary identities and localized upper-band theorem;
independent audit requested. The natural-amplitude lower face and the
full-phase vertical-debit transfer remain separate obligations.

Dependencies: OCP at blob `09b16b9a781399b531063b2a94ce28d4ff30ed41`;
ISR1--7 at blob `3657e4cd5157a508cff5c0d28e8197c9131e856d`, including
the entropy agent's same-band response-difference derivation; and HCT5
at blob `3ef54b65fbe7918bba6f1510718d269112249297`. HCT5 supplies the
localized outgoing risk on the ENTIRE independent-amplitude wedge.
The original process, immutable label I, and all actual small and large
velocity marks are preserved throughout.

## ASR1. Three independent variables and the exact characteristic field

Write L for the isotropic spatial stable generator with Levy density
nu(du)=|u|^(-d-sigma)du. Let N_a have density p_a=exp(a L), and observe

    O_(t,h,a)=X_t+h V_t+N_a,       t,h,a>0.

Its posterior is b_(t,h,a)=E[I|O], its uncentered quadratic information
is E(t,h,a), and its global risk is R=E I^2-E. For fixed h the hidden
shear X+hV is held unchanged as a varies, so R is increasing in a.

Choose 0<A<=lambda/2 and set

    ell(h)=A h^(1+sigma)/(1+sigma),
    D0=partial_t-partial_h,
    D_A=partial_t-partial_h-A h^sigma partial_a.

The actual focal process X_t+(s-t)V_t, s=t+h, cancels the kinetic drift
before expectation. Therefore, with the genuine projected residual row

    j_(t,h)(u)=h^(-d)[K_t(u/h)-A |u/h|^(-d-sigma)],

the exact independent-amplitude identities are

    D_A E=T(t,h,a),       D_A R=-T(t,h,a).           (ASR1.1)

Here T is the old-posterior residual response, with the original hidden
row, at this independent amplitude. Its upper envelope is
C Lambda h^sigma |u|^(-d-sigma). In particular ISR gives

    |T|<=C h^sigma a^(-1) sqrt(R e_amp),
    e_amp=R(t,h,a)-R(t,h,a/2)>=0.                   (ASR1.2)

Positive-a compact rectangles have L1 characteristic response bounded by
C h^sigma/a. The information chain rule is thus legitimate along D_A,
including when sigma<=1 and separate global first velocity moments fail.
No separate integration of V against the whole spatial law is used.

The two invariants of D_A are t+h and a-ell(h). Thus a=ell(h) is a
CHARACTERISTIC surface. A divergence argument on amplitudes above it has
zero flux through that lower surface; it cannot control its trace merely
by discarding that zero flux.

## ASR2. A narrow wedge exposes a genuine same-band debit

Fix c0 in (0,1), put R_c(t,h)=R(t,h,c ell(h)), and let T_c denote the
response of the SAME residual K-A at that amplitude. The baseline A is
not replaced by cA in this definition. Then ASR1.1 becomes

    D0 R_c+[(1+sigma)(c-1)/h] partial_c R_c=-T_c.    (ASR2.1)

Define the positive band and its logarithmic amplitude potential

    e(t,h)=R_1-R_(c0)>=0,
    P(t,h)=integral_(c0)^1 [R_1-R_c] dc/(1-c)>=0.

Subtract ASR2.1 at c=1 and integrate its difference against 1/(1-c).
The exact identity is

    D0 P+(1+sigma)e/h
       =integral_(c0)^1 [T_c-T_1]dc/(1-c).          (ASR2.2)

The entropy agent's ISR7 independently reconstructs the required SAME-band
response estimate. For clarity, its two mechanisms are as follows.

First couple the fine observation Y=S+N_(ca) and its coarsening
O=Y+N_((1-c)a), keeping S fixed. Move the hidden-row response onto the
fine independent noise. Its score is bounded by C Lambda_0/a for
c>=c0, and the exact perspective difference is

    T_c-T_1=E[s_(H,c)(N_(ca))(A_c(Y)-b_1(O))
                                    (2I-A_c(Y)-b_1(O))].

The second factor has squared norm 4R_1-3e_c, where e_c=R_1-R_c.
Second, restart the observation at c0 a with the new bounded color
A0=E[I|S+N_(c0 a)]. Its residual variance at every theta>=c0 is at
most e. The constant-generator form of ISR bounds
-partial_theta E_theta by C e/(theta-c0). Integrating away from c0,
and using e_c<=e on the remaining compact half interval, gives

    e_c<=C_(c0)(1-c)e,
    |T_c-T_1|<=C_(c0) h^(-1) sqrt((1-c)R_1 e).     (ASR2.3)

Consequently P<=C_(c0)e, and the right side of ASR2.2 is absolutely
bounded by C h^(-1)sqrt(R_1 e). There is no smaller-amplitude debit
hidden in this statement. All true time/horizon faces of P remain in
its integrated identity.

This pays the singular c integration, but does not automatically close
the dynamic debit budget. Its direct Young inequality leaves
C integral R_1 dh/h. A logarithmic bound R_1<=C[log(1/h)]^(-beta) with
beta<=1 does not pay that term. The inequality itself can accommodate
e of order R_1, with a structural coefficient on the right. Thus the
same-band estimate is not being promoted to a contraction for arbitrary
contrast.

## ASR3. Local risks have an exactly paid monotonicity error

Fix Q>=1 and a smooth 0<=chi_Q<=1 equal to one on B_Q and zero outside
B_(2Q), with its first two derivatives bounded at the corresponding Q
scales. Let

    r_chi(t,h,a)=integral chi_Q(y)p(y)b(y)(1-b(y))dy.

The actual information-response perspective and its I^2-weighted mass
response define a signed RISK RESPONSE T_chi by

    D_A r_chi=-T_chi.                              (ASR3.1)

It is useful to verify its bound directly rather than substitute a local
risk into a global current estimate. Split the independent noise into
two halves, with Y and O as in ISR, fine posterior A(Y), and hidden-row
score s on the second half. The derivative of the localized risk is
E[chi_Q(O)(I-b(O))^2 s]. Subtract the mean-zero expression
chi_Q(Y)(I-A(Y))^2 s. The posterior difference is paid by weighted
orthogonality and Cauchy--Schwarz. In the cutoff difference, FIRST
average the second noise with its signed score. The remaining operator
is L_j P_(a/2)chi_Q, whose norm is C Lambda_0 Q^(-sigma).
Therefore

    |T_chi(t,h,a)|
       <=C h^sigma a^(-1)sqrt(r_chi(t,h,a)e_chi(t,h,a))
                                  +C h^sigma Q^(-sigma), (ASR3.2)

where the actual nonnegative localized half-band debit is

    e_chi(t,h,a)=E[chi_Q(O)(A(Y)-b(O))^2]>=0.

For fixed hidden (t,h), the constant-amplitude derivative has an exact
positive dissipation and a cutoff term:

    partial_a r_chi = D_chi+B_chi,
    D_chi=integral p(y) integral chi_Q(y+u)
                         |b(y+u)-b(y)|^2 nu(du)dy>=0,
    B_chi=integral p(y)b(y)(1-b(y)) L chi_Q(y)dy,
    |B_chi|<=C Q^(-sigma).                         (ASR3.3)

To check the formula, the derivative of the localized information is
integral p b^2 L chi_Q-D_chi, while the derivative of its binary second-
moment mass is integral p b L chi_Q. Their difference is ASR3.3.
All identities hold first at positive amplitude, where the stable score
pays the derivative and energy, and then on compact positive rectangles.

In particular

    rhat_chi(a)=r_chi(a)+C Q^(-sigma)a             (ASR3.4)

is increasing in a, with one structural C. This is the precisely paid
replacement for false monotonicity of a cutoff risk. ISR15--17 also give

    |e_chi(a)-r_chi(a)+r_chi(a/2)|<=C a Q^(-sigma),
    integral_0^U e_chi(a) da/a
      <=integral_(U/2)^U r_chi(a) da/a+C U Q^(-sigma). (ASR3.5)

The lower endpoint in the last identity is obtained by dropping its
nonpositive lower-band risk, then applying monotone convergence to e_chi.

## ASR4. The full wide-wedge balance has a favorable upper-amplitude excess

Fix B>0 and choose H sufficiently small, depending on A,B,sigma, so that
for 0<h<=H,

    L(h)=ell(h),       U(h)=B h^sigma,
    L<=U/4,
    W(h)=U-L,
    W'=U'-A h^sigma>0,       c/h<=W'/W<=C/h.        (ASR4.1)

For example it suffices to require both A h/[(1+sigma)B]<=1/4 and
A h/B<=sigma/2. Define

    F_chi(t,h)=integral_(L(h))^(U(h)) r_chi(t,h,a)da,
    G_chi=F_chi/W,
    J_chi(t,h)=integral_(L(h))^(U(h)) T_chi(t,h,a)da.

Leibniz' rule along the characteristic direction and ASR3.1 give EXACTLY

    D0 F_chi+W' r_chi(t,h,U)=-J_chi,
    D0 G_chi+(W'/W)[r_chi(t,h,U)-G_chi]=-J_chi/W.   (ASR4.2)

The natural lower face cancels because L'=A h^sigma. No contribution
from that face has been silently dropped. The choice W=U-L in the
normalization removes a spurious unbalanced lower-width term.

For the increasing tilted risk ASR3.4, the uniform-amplitude average
below U obeys

    rhat_chi(U)-average_[L,U] rhat_chi
                    >=(1/3)[rhat_chi(U)-rhat_chi(U/2)].

Indeed the interval [L,U/2] has at least one third of the total width.
Undo the tilt and use ASR3.5 to obtain the ACTUAL localized inequality

    r_chi(t,h,U)-G_chi
                     >=e_chi(t,h,U)/3-C U Q^(-sigma). (ASR4.3)

Thus ASR4.2 has a nonnegative upper-amplitude debit, up to the explicit
integrable cutoff cost C h^(sigma-1)Q^(-sigma). There is no full-phase
information in this assertion: the observation remains X+hV+N_U.

## ASR5. The amplitude-averaged response is paid on the actual sharp family

Use HCT5 with the enlarged fixed ball B_(2Q), and choose any one of its
admissible exponents beta=beta_loc>1/2. In the sharp logarithmic window

    S=log(1/h)>=S0,       S<=1/alpha,

its uniform independent-amplitude conclusion gives

    sup_(0<a<=U(h)) integral_0^T r_chi(t,h,a)dt
                                    <=C_Q S^(-beta). (ASR5.1)

No joint spacetime velocity density is used here. HCT's bound follows
from the original capped receiver, the actual collapsed velocity moment,
and the explicit outgoing-window split.

Apply Cauchy--Schwarz to ASR3.2 in the joint measure dt da/a. The first
square is bounded by C_Q log(U/L) S^(-beta). By ASR3.5 the second square
is bounded by C_Q S^(-beta)+C T U Q^(-sigma). Since log(U/L)=S+O(1),

    integral_0^T |J_chi(t,h)|/W(h) dt
       <=C_Q sqrt(S) S^(-beta)
          +C_Q sqrt(S) S^(-beta/2)h^(sigma/2)
          +C_Q h^sigma.                            (ASR5.2)

Here |J_chi| can be replaced on the left by integral_[L,U]|T_chi| da.
The exponentially small middle term is retained to display the actual
amplitude-cutoff error. Enlarging constants it may be absorbed into an
exponentially decaying remainder. In particular the normalized whole
response tends to zero as h tends to zero in the legal sharp window.

## ASR6. A true tight logarithmically weighted UPPER-band budget

Fix 0<eta<beta and h0<H with log(1/h0)<=1/alpha. Multiply ASR4.2 by
S^eta and integrate over [0,T]x[h0,H]. The exact directed integration
formula is

    integral S^eta D0 G_chi
       = B_(S^eta)(G_chi)
                -eta integral S^(eta-1)G_chi dh dt/h, (ASR6.1)

where all four actual faces are

    B_w(G)=integral_(h0)^H [w(T,h)G(T,h)-w(0,h)G(0,h)]dh
          -integral_0^T [w(t,H)G(t,H)-w(t,h0)G(t,h0)]dt.

Use ASR4.3 and W'/W>=c/h. The terminal-time and lower-horizon G faces
have favorable signs in the resulting upper bound and may be retained
or discarded. The initial-time face is at most
(1/4)integral_0^H [log(1/h)]^eta dh. The positive upper-horizon face is
at most C_Q S_H^(eta-beta), where S_H=log(1/H). Finally,

    eta integral_(h0)^H S^(eta-1) integral_0^T G_chi dt dh/h
       <=C_Q integral_(S_H)^infinity S^(eta-1-beta)dS
       <=C_(Q,eta) S_H^(eta-beta).                  (ASR6.2)

This is the place where eta<beta is used. The averaged response is
integrable in dh by ASR5.2, and the cutoff error from ASR4.3 is
C_Q integral_0^H h^(sigma-1)S^eta dh. Consequently

    integral_(h0)^H integral_0^T
            S^eta e_chi(t,h,B h^sigma) dt dh/h
      <=C_(Q,eta) { S_H^(eta-beta)
             +H[1+S_H^(eta+1/2)]
             +H^sigma[1+S_H^eta] }.                 (ASR6.3)

Constants may also depend on the fixed physical T, structural row and
copy parameters, q and cap from HCT, and B. They are independent of
alpha and h0 in the stated window. The right side tends to zero as
H tends to zero. In particular h0=alpha^p, for any fixed p>0, is legal
for all sufficiently small alpha. The theorem gives a genuine actual
weighted upper-amplitude debit, not a conditional renamed telescope.

Because beta>1/2, one may in particular choose

                        1-beta<eta<beta.            (ASR6.4)

That is the weight interval required by the square-root summability
test. Its use still has to match the SAME upper-amplitude observation.

## ASR7. The corresponding projected vertical energy is also paid

There is a useful differential form of ASR6. The constant-generator
restart argument in ISR7 also has a localized version. At fixed hidden
(t,h), start at noise amplitude U/2 with new color A0, and add the remaining
noise U/2. The localized residual risk of this new color is exactly
e_chi(t,h,U). Apply ISR6 to its constant stable-generator response. Its
localized half-band debit is at most that residual by weighted
orthogonality. Since its information density is the same final p b^2,
the localized entropy formula in ASR3.3 gives

    D_chi(t,h,U)<=C U^(-1)e_chi(t,h,U)+C Q^(-sigma). (ASR7.1)

The additional integral p b^2 L chi_Q has size C Q^(-sigma), so no
uncontrolled local-mass derivative is omitted. Multiplying by U/h and
using ASR6 therefore pays

    integral_(h0)^H integral_0^T
             S^eta [h^sigma D_chi(t,h,B h^sigma)] dt dh/h (ASR7.2)

with the same vanishing upper-tail bound, up to structural constants
and the already displayed C_Q H^sigma[1+S_H^eta] cutoff cost.

The bracket is the vertical stable difference energy of the PROJECTED
posterior: a physical vertical displacement w shifts the outgoing spatial
observation by h w, contributing h^sigma D_chi. Thus ASR7 pays its
critical 1/h multiple on this particular macroscopic-noise observation.

## ASR8. Exact transfer obligations that remain

The natural lower amplitude L(h) is characteristic for D_A. ASR4 has
zero flux through it, so the paid upper-band debit at B h^sigma is not
a trace theorem at L(h). Changing h to match the two amplitudes also
changes X+hV, and cannot be treated as a common noise convolution.

The inherited SSD3 calculation is in
`research/2026-10-28-continuation/row_shear_smoother_design_probe.md`,
blob `eea7618e121d8115251d4c22efc9f1f97d2ece6d`. Its macroscopic velocity
noise improves the coefficient-covariance scale, but leaves the signed
combination (2/h)J_Gh-(c/h)J_A0 for the FULL-PHASE posterior. ASR7 pays
the analogous vertical energy only after the outgoing spatial projection.
Conditional extra phase information can carry a larger vertical energy;
data processing alone does not bound that energy by the projected one.
No such full-phase transfer is claimed here. SSD4's free-transport
spatial-tag countertest remains a valid warning against imposing an
automatic sign on its displayed combination.

Finally, the stronger volume weight 1/[h^(1+sigma)log(1/h)] sometimes
suggested for a wide-wedge current integral has a different divergence
identity. Differentiating that weight produces a term of order
F_chi/[h^(2+sigma)log(1/h)], equivalently risk of order
R/[h^2 log(1/h)] on this wedge. HCT does not pay it, and its sign cannot
be replaced by the favorable normalized excess in ASR4.2. ASR6 uses
the explicitly displayed S^eta weight and retains all of its real faces.

The new paid theorem is ASR6--7. A favorable natural-curve current
estimate or a justified full-phase SSD3 transfer remains open, together
with the unrestricted Holder target.
