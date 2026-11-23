# SRD35 — Signed raw-height duality with a vanishing logarithmic tail price

20 November 2026. Author: `/root/envelope`.
**Written auxiliary theorem; independent review requested.**
The unrestricted target is not resolved.

This note keeps the ORIGINAL signed normalized deficit in the equation.
It uses a log-power barrier only to bound its negative receiving tail; it
does not add the barrier's nonzero source to the equation and then discard
that source. This distinction separates SRD35 from the nonnegative native
heights in ZBU32, RCH35 and DKN35.

## 1. Prior work checked and exact scope

The following complete sources were read at main
`0a04d2e31ea495a6d9a360483f42154d694d959e` and saved byte-for-byte
under this window's `provenance/envelope_sources/` directory:

- LPB, `research/2026-11-04-window/core_log_power_positive_native_barrier.md`,
  blob `c591ecec4c62239a4c9f26567af3cba1280250a2`, and its audit
  `05403f5d6c99830f5b9d2f98d6de5ce6f2790b99`: a genuine global
  original-tail lower bound after a paid native classical diagonal.
- NCI, `research/2026-11-04-window/root_native_classical_failure_interface.md`,
  blob `c45d18bd327ed2d39805ddb4a85b829cb6dd9aa8`: original
  classical sources, growing legal source boxes, original receiving tails.
- MAP29, `research/2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md`,
  blob `e9f02d2a93d73c5b5c2eb4af031deccbac603d63`, and its audit
  `a58028c2d0efe333b45b133ed3beffce84c4996d`: original own-anchor
  martingales, fixed-horizon path moments and sharp coefficient-one modulus.
- SLR, `research/legacy-root/notes/2026-10-25/spatial_legendre_receiver_gap_20261025.md`,
  blob `0bddb9445689d0e905ad653a3fd5798300a6ca6a`: spatial-dual
  receiver losses and their unpaid normal-image interface.
- PLD and FSL, blobs `4117388d323db5f3274ecb4916f9ffb25daebeec`
  and `fe7f2b2a60cf33e7f9cd182f0bf86a427b7c5af7`: partial
  Legendre transforms of actual-law call potentials, conditional on spatial
  occupation absolute continuity. Those are different dual objects.

The new estimate is a full-phase RAW-deficit dual with an explicit vanishing
negative-curvature price
`c^(sigma/2) (1+log(1/c))^(1-sigma/2)` on scaled normal patches.
The original receiver gap is retained. No density for the original adjoint,
no continuity of a contact gradient, and no communication theorem is used.

## 2. Auxiliary signed-field hypotheses

Fix a compact time interval I, phase dimension n=2d, and 0<sigma<2. Put

    z=(x,v),  Bz=(v,0),  Y=partial_t+Bz dot grad_z,
    nu(dw)=|w|^(-d-sigma)dw,
    L_k R(z)=(1/2) integral delta_w^2 R(z) k(z,w)nu(dw).

The actual source row satisfies k(z,w)=k(z,-w) and
lambda<=k<=Lambda. There is no source-receiver symmetry.

Let Qbar(t)>0 be C1 and solve

    Qbar'+B^T Qbar+Qbar B=0.
    qbar(t,z)=z^T Qbar(t)z/2,
    r_t(z)=[1+z^T Qbar(t)z]^(1/2).                         (S1)

On I its eigenvalues have fixed positive lower and finite upper bounds.
Constants below may depend on this declared geometry and on I.

For 0<gamma<=gamma0<min(1,sigma), set

    L_gamma(r)=(r^gamma-1)/gamma,       r>=1.

Assume a signed original field R_gamma has the GLOBAL original lower bound

    R_gamma(t,z)>=-K[1+L_gamma(r_t(z))],       K>=1,        (S2)

and original full velocity tails integrable against nu away from zero.
At every legal source near the contacts to be used, it is C1 in t and phase
and C2 in velocity, with

    |Y R_gamma-L_k R_gamma|<=epsilon.                      (S3)

The local derivative bounds may depend on the classical stage. No C2_x
regularity is required. The actual original R_gamma, not an auxiliary
extension, appears in L_k.

Finally suppose at every t in I there is at least one witness z_w(t) with

    |z_w(t)|<=R_w,       R_gamma(t,z_w(t))<=M_w,             (S4)

where R_w,M_w are uniform in small gamma and the chosen classical stages.
No measurable witness selection is needed below.

For the native application take gamma=2alpha and

    R_0,j=W_j/alpha,       R_1,j=(1-W_j)/alpha.              (S5)

Both have their literal original source bounded by
epsilon_j=||h_j||/alpha, tending to zero at fixed alpha after the classical
index is chosen. In the ECR forward convention the simultaneous
time/space reflection changes T+L into Y-L; absolute source bounds survive.
The signed identity R_0,j+R_1,j=1/alpha is exact.

LPB supplies S2 on each fixed strip after the classical stage is chosen
AFTER the required exterior radius. Its radius can be exponential in
1/alpha; no far receiving value is replaced. The LPB gauge and r_t are
equivalent on each fixed strip: use
L_gamma(Cr)=C^gamma L_gamma(r)+L_gamma(C), and absorb fixed constants into K.
The constant in S2 need not remain fixed when I or Qbar changes.

## 3. A bounded witness follows from the actual own martingale

Here is one direct way to pay S4 in the native setting. Let Z_t^i be the
actual native own-anchor law, for which

    E R_i(t,Z_t^i)=0,

and choose beta with gamma0<beta<min(1,sigma), reducing the exponent ceiling
if needed. The original full-stable moment bound on a fixed horizon gives

    sup_(t in I) E r_t(Z_t^i)^beta<=C_I.                    (S6)

For gamma<=gamma0<beta,

    1+L_gamma(r)<=C_(beta,gamma0)(1+r^beta).

Thus S2 gives E R_i^-<=C_I. The true mean-zero martingale then gives
E R_i^+=E R_i^-<=C_I. Choose a fixed phase radius R_w with
P(|Z_t^i|>R_w)<=1/4 uniformly in t, and M_w=4C_I+1. Markov's inequality
makes P(R_i(t,Z_t^i)>M_w)<1/4. There is a point in the intersection of the
remaining two events, proving S4 for the native field at each time.

Uniform classical approximation on the fixed time/phase witness compact,
with error divided by alpha tending to zero at fixed alpha, transfers S4
to the original classical R_i,j with M_w increased by one. No expectation
under a reference law or reassignment of an original budget occurs.

There is a useful refinement when the horizon grows. If the negative tails
in S6 are uniformly integrable on that horizon, then

    E[R_i 1_(|Z_t^i|<=R)]
       =-E[R_i 1_(|Z_t^i|>R)]
       <=E[R_i^- 1_(|Z_t^i|>R)].

Choose R large enough to make the right side at most one and the inside
probability at least one half. A witness of raw height at most two follows.
Its phase radius can grow with the horizon. This refinement does NOT make
its quadratic cost small unless c and Qbar are chosen to pay that radius.

## 4. A continuous minorant and a full-tail envelope lower bound

If R_gamma is already globally continuous with the necessary local time
regularity, take Rhat=R_gamma. In the Borel-exterior formulation, use a
smooth cutoff chi equal to one on a compact containing all contacts obtained
below and its neighborhood, and put

    Rhat=chi R_gamma-(1-chi)K[1+L_gamma(r_t)].

Its transition region is chosen inside the original classical region.
Then Rhat<=R_gamma, Rhat obeys S2, and it equals R_gamma near all declared
contacts and witnesses. Its definition changes no ORIGINAL receiving value.
The contact radius estimate in section 5 depends only on S2 and S4, so the
required compact can be fixed before choosing chi. Enlarge the legal
classical source region before making this construction.

Define

    g=c qbar+Rhat,       Gamma=conv(g),       Kenv=Gamma-c qbar,
    Phi(t,p)=Gamma(t,.)^*(p)=sup_z[p dot z-g(t,z)].          (S7)

Here conv denotes the greatest finite convex minorant. The quadratic minus
a subquadratic log-power is coercive, so the dual supremum is attained on
compact sets. Gamma is finite, and Kenv<=Rhat<=R_gamma globally.

A crude lower bound Gamma>=c qbar/2-C would give a nonintegrable quadratic
negative tail after subtracting c qbar. The following sharper lower bound
avoids that error.

In y=Qbar(t)^(1/2)z coordinates, define s=|y|, r=(1+s^2)^(1/2), and

    f_c(s)=c s^2/2-K[1+L_gamma((1+s^2)^(1/2))],
    r_* = max(1,(K/c)^(1/(2-gamma))),
    s_* = (r_*^2-1)^(1/2).

Then

    f_c'(s)=s[c-K(1+s^2)^((gamma-2)/2)].

It is nonpositive before s_* and nonnegative after s_*. For s>=s_*,

    f_c''(s)
      =c-K r^(gamma-2)+K(2-gamma)s^2 r^(gamma-4)>=0.

Consequently the radial function equal to f_c(s_*) for s<=s_* and to f_c(s)
for s>=s_* is convex, C1, and lies below f_c everywhere. It is a global
convex minorant of g after the linear change of coordinates. Hence

    Kenv(t,z)>=-K[1+L_gamma(max(r_t(z),r_*))].               (S8)

Indeed inside s_* the omitted term c(s_*^2-s^2)/2 is nonnegative; outside
s_* the claimed lower bound is exactly f_c(s)-c s^2/2.
This lower bound controls every genuine receiving tail of the ENVELOPE.

## 5. Scaled-normal contact localization, uniformly in small gamma

Fix |P|<=P0 and put p=cP. Let

    L_c=1+log(1/c),       0<c<=e^(-1),
    gamma L_c<=theta,                                    (S9)

for a fixed finite theta. The order alpha->0 at fixed c satisfies S9.
No arbitrary coupled limit c(alpha) is assumed.

The witness S4 gives

    Phi(t,cP)>=-C_w,                                      (S10)

where C_w=M_w+cP0 R_w+c sup qbar(z_w), and it can be enlarged to a constant
independent of c<=1. At every maximizer z,

    c(r_t(z)^2-1)/2-cP0 q_*^(-1/2)r_t(z)
                       <=C_w+K[1+L_gamma(r_t(z))].        (S11)

There is C, depending on the fixed data but not on c,gamma, such that S11
forces

    r_t(z)<=rho_c:=C sqrt(L_c/c).                          (S12)

Here is a direct uniform proof. At rho=C sqrt(L_c/c),
gamma log rho is bounded in terms of theta,gamma0 and C. Therefore
rho^gamma<=C_1 and L_gamma(rho)<=C_1 log rho<=C_2 L_c.
Choose C large enough that the positive quadratic at rho exceeds all terms
on the right of S11, the linear term, and C_w. For r>=rho, increase C further
so r>=2P0 q_*^(-1/2) and c r^(2-gamma)>=2K. The derivative of the difference
between the left and right sides of S11 is then nonnegative. Thus no r>rho
can satisfy S11. The same estimates give r_*<=C rho_c.

Completing the square gives a better upper bound for the RAW contact value:

    R_gamma(t,z)=cP dot z-c qbar(t,z)-Phi(t,cP)
        <=C_w+(c/2)P^T Qbar(t)^(-1)P<=C_R.                 (S13)

Its lower bound can be as negative as -C L_c. The structural upper bound
S13, rather than an absolute bound, is what is needed in the tail estimate.

Let Phihat(t,P)=Phi(t,cP). At almost every normal P it is differentiable,
the maximizer is unique, and

    grad_P Phihat=c z(t,cP),
    |grad_P Phihat|<=C sqrt(c L_c).                       (S14)

Thus the scaled dual becomes flat in its NORMAL variables as c decreases.
Its value need not tend to zero:

    -C_w<=Phihat(t,P)<=C L_c.                             (S15)

The upper bound follows by maximizing the S2 lower obstacle; its maximizing
radius obeys the same scalar argument. S14 does not remove this common
time-dependent level.

## 6. Exact source-free dual identity at genuine contacts

For every fixed classical stage, compact maximizers imply local time
Lipschitz regularity of Phi. Convexity implies local normal Lipschitz
regularity. At almost every (t,p), normal differentiability makes the
maximizer unique. It is a genuine original contact, because the affine
support p dot z-Phi lies below g and equals it at that maximizer.

At these points Danskin's compact-maximizer argument gives

    Phi_t=-c qbar_t(t,z)-R_gamma,t(t,z),
    grad_p Phi=z,       p=c Qbar z+grad_z R_gamma(t,z).

The contact is inside chi=1. Since Y qbar=0,

    Ydual Phi=-Y R_gamma(t,z),
    Ydual=partial_t-p_x dot grad_(p_v).                   (S16)

The same dual drift holds in the scaled normal P:

    Ydual_P=partial_t-P_x dot grad_(P_v),
    Ydual_P Phihat=-Y R_gamma(t,z(t,cP)).                  (S17)

No derivative of the contact map is taken.

At a contact the affine support to Gamma yields

    delta_w^2 Kenv(t,z)>=-c w^T Qbar_vv(t)w.               (S18)

The ORIGINAL receiver gap is

    W(t,z')=R_gamma(t,z')-Kenv(t,z')>=0.                   (S19)

At the contact W(z)=0. The same affine support and the original C2_v
Taylor expansion imply W(z+(0,w))=O(|w|^2) locally. Thus its small-mark
integral is finite without a C2_x assumption or a globally smooth envelope.
The full tails are finite by S8 and the original tail assumption.

Define on the same canonical normal contact

    P_K=(1/2) integral (delta_w^2 Kenv)_+ k(z,w)nu(dw),
    N_K=(1/2) integral (delta_w^2 Kenv)_- k(z,w)nu(dw),
    D=integral W(t,x,v+w) k(z,w)nu(dw)>=0.                 (S20)

Increment evenness, not source-receiver symmetry, gives the exact identity

    L_k R_gamma(t,z)=P_K-N_K+D.                           (S21)

Writing s=Y R_gamma-L_k R_gamma, with |s|<=epsilon, S16–S21 give

    Ydual_P Phihat+P_K+D=N_K-s.                           (S22)

The vanishing raw source has been retained explicitly. No positive-height
barrier source A0 is set to zero.

## 7. Full negative curvature costs only c^(sigma/2) log^(1-sigma/2)

There is C independent of c,gamma under S9 such that

    N_K<=omega(c):=C c^(sigma/2)L_c^(1-sigma/2).            (S23)

To prove it, split at |w|=rho_c, increasing the constant in rho_c if needed.
The inner integral is bounded by S18:

    N_K,inner<=C Lambda c ||Qbar_vv|| rho_c^(2-sigma).

For |w|>rho_c, the contact-radius bound and r_*<=C rho_c imply

    max(r_t(z+(0,w)),r_*)<=C|w|,
    max(r_t(z-(0,w)),r_*)<=C|w|.

S8 and the contact upper bound S13 therefore give

    (delta_w^2 Kenv)_-<=C[1+L_gamma(C|w|)].

For every rho>=1 and gamma<sigma, integration by parts gives the EXACT tail

    integral_rho^infinity L_gamma(Cr) r^(-1-sigma)dr
      =rho^(-sigma) [
           L_gamma(Crho)/sigma
           +(Crho)^gamma/(sigma(sigma-gamma)) ].           (S24)

There is no 1/gamma loss. Condition S9 bounds
L_gamma(Crho_c)<=C L_c and (Crho_c)^gamma<=C. Thus the outer contribution
is at most C L_c rho_c^(-sigma). Substituting S12 into both contributions
proves S23.

The original raw field itself has

    N_R<=N_K,       P_R<=P_K+D,                            (S25)

because delta²R=delta²Kenv+W(v+w)+W(v-w) at the contact.
Hence S22–S23 prove the full original-source estimate

    Ydual_P Phihat+P_K+D<=epsilon+omega(c),
    P_R<=P_K+D.                                           (S26)

Both the positive paired curvature and the ORIGINAL full receiver gap
are favorable terms, on one specified canonical normal carrier.

## 8. Integrated normal budgets and the nonvanishing common level

For eta>=0, C1 and compactly supported in an interior time/normal patch,
the divergence-free dual drift gives

    integral eta(P_K+D)
        <=(epsilon+omega(c)) integral eta
                          +integral Phihat Ydual_P eta.   (S27)

A particularly transparent choice transports the normal test. Let rho_0
be a nonnegative smooth compactly supported probability density, and set

    rho_t(P_x,P_v)=rho_0(P_x,P_v+tP_x).

Then Ydual_P rho_t=0. On a finite time interval [a,b], choose the declared
normal compact large enough to contain all these supports. Define

    m_c(t)=integral rho_t(P) Phihat(t,P)dP.

The exact integrated inequality is

    m_c(b)+integral_a^b integral rho_t(P)(P_K+D)dPdt
          <=m_c(a)+(epsilon+omega(c))(b-a).                (S28)

Consequently the full positive normal budget is at most

    C L_c+(epsilon+omega(c))(b-a).                        (S29)

The C L_c term is a real endpoint-level price. Flatness in P from S14
does NOT remove it. Dropping all positive terms gives one-sided time
variation and compactness at each fixed c, as in DKN, but not an ordinary
kinetic equation for the pushed-forward contact law.

If one changes the horizon or Qbar, every constant in S2, S4, S12 and S23
must be recomputed. A statement that S29/T tends to zero over long times
requires that complete ledger. In particular, transporting a fixed normal
patch makes its velocity-normal support grow like T times its spatial-normal
width. An anisotropic normal patch and quadratic can pay that geometry;
they also change the physical contact scale. Those factors cannot be omitted
when comparing two native contact images.

## 9. What this proves and what it leaves open

SRD35 proves a legal way to dualize the raw signed native deficits while
retaining their genuinely vanishing classical source. The negative full
receiving tail is paid explicitly, and its normalized curvature price tends
to zero with c. The proof retains exact original rows and receiving gaps.

The source-free limit is still conditional on managing the dual common
time level, the size of the legal normal/contact domains, and any long-time
or small-curvature passage. The normal gradient may have jumps. Its physical
contact image need not be continuous or have density. The complementary
identity in S5 and the sharp native pair separation have not here been
combined with S26 into a communication theorem. The target remains open.
